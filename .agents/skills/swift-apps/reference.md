<!-- freshness: tracked · register entry `tech-defaults` in .agents/config/freshness.json -->

# Swift Apps — Reference

Detail behind the skill. **The Swift code here has not been compiled**: this pack was written on Windows, where Xcode does not run. It follows Apple's documentation as of 2026-12-24. Build it on a Mac before relying on it.

## 1. A model with explicit states

Needs iOS 17 or macOS 14 for `@Observable`.

```swift
import Foundation
import Observation

struct Order: Identifiable, Decodable, Sendable {
    let id: String
    let title: String
}

enum OrdersFailure: Error {
    case offline
    case signedOut
    case unexpected
}

protocol OrdersRepository: Sendable {
    func orders() async throws -> [Order]
}

@MainActor
@Observable
final class OrdersModel {
    private(set) var orders: [Order]?
    private(set) var failure: OrdersFailure?

    private let repository: any OrdersRepository

    init(repository: any OrdersRepository) {
        self.repository = repository
    }

    func load() async {
        do {
            orders = try await repository.orders()
            failure = nil
        } catch is CancellationError {
            return  // The user left the screen. Not an error.
        } catch let error as OrdersFailure {
            failure = error  // Orders already loaded stay visible.
        } catch {
            failure = .unexpected
        }
    }
}
```

## 2. A repository

`URLSession` reports a cancelled request as `URLError.cancelled`, not as `CancellationError`, so translate it.

```swift
struct HTTPOrdersRepository: OrdersRepository {
    let baseURL: URL
    let session: URLSession

    func orders() async throws -> [Order] {
        var request = URLRequest(url: baseURL.appending(path: "orders"))
        request.timeoutInterval = 15

        let data: Data
        let response: URLResponse
        do {
            (data, response) = try await session.data(for: request)
        } catch let error as URLError where error.code == .cancelled {
            throw CancellationError()
        } catch is URLError {
            throw OrdersFailure.offline
        }

        guard let http = response as? HTTPURLResponse else {
            throw OrdersFailure.unexpected
        }
        switch http.statusCode {
        case 200: break
        case 401: throw OrdersFailure.signedOut
        default: throw OrdersFailure.unexpected
        }
        return try JSONDecoder().decode([Order].self, from: data)
    }
}
```

## 3. A view with every state

`.task` starts the load when the view appears and cancels it when the view goes away.

```swift
import SwiftUI

struct OrdersView: View {
    @State private var model: OrdersModel

    init(repository: any OrdersRepository) {
        _model = State(initialValue: OrdersModel(repository: repository))
    }

    var body: some View {
        content
            .navigationTitle("Orders")
            .task { await model.load() }
    }

    @ViewBuilder
    private var content: some View {
        if let orders = model.orders {
            List {
                if model.failure != nil {
                    Label("Could not refresh. This may be out of date.",
                          systemImage: "icloud.slash")
                }
                ForEach(orders) { order in
                    Text(order.title)
                }
            }
            .overlay {
                if orders.isEmpty {
                    ContentUnavailableView("No orders yet", systemImage: "tray")
                }
            }
            .refreshable { await model.load() }
        } else if model.failure != nil {
            ContentUnavailableView {
                Label("Orders could not be loaded", systemImage: "wifi.slash")
            } actions: {
                Button("Try Again") {
                    Task { await model.load() }
                }
            }
        } else {
            ProgressView("Loading orders")
        }
    }
}
```

## 4. Which property wrapper

| Situation | iOS 17 / macOS 14 and later | Earlier systems |
|---|---|---|
| Model type | `@Observable class` | `class: ObservableObject` with `@Published` |
| The view creates and owns it | `@State` | `@StateObject` |
| The view receives it and reads it | plain property | `@ObservedObject` |
| The view receives it and edits it | `@Bindable` | `@ObservedObject` |
| Shared across many views | `.environment(model)` and `@Environment(Model.self)` | `.environmentObject` and `@EnvironmentObject` |

Reading a missing non-optional `@Environment(Model.self)` stops the app. Previews and new windows need the model as well.

## 5. Keychain

```swift
import Foundation
import Security

struct KeychainError: Error {
    let status: OSStatus
}

struct Keychain {
    let service: String

    private func query(_ account: String) -> [String: Any] {
        [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrService as String: service,
            kSecAttrAccount as String: account,
            kSecUseDataProtectionKeychain as String: true,
        ]
    }

    func save(_ data: Data, account: String) throws {
        let changes = [kSecValueData as String: data]
        var status = SecItemUpdate(query(account) as CFDictionary, changes as CFDictionary)
        if status == errSecItemNotFound {
            var item = query(account)
            item[kSecValueData as String] = data
            item[kSecAttrAccessible as String] = kSecAttrAccessibleAfterFirstUnlockThisDeviceOnly
            status = SecItemAdd(item as CFDictionary, nil)
        }
        guard status == errSecSuccess else { throw KeychainError(status: status) }
    }

    func read(account: String) throws -> Data? {
        var search = query(account)
        search[kSecReturnData as String] = true
        search[kSecMatchLimit as String] = kSecMatchLimitOne
        var result: CFTypeRef?
        let status = SecItemCopyMatching(search as CFDictionary, &result)
        if status == errSecItemNotFound { return nil }
        guard status == errSecSuccess else { throw KeychainError(status: status) }
        return result as? Data
    }

    func delete(account: String) throws {
        let status = SecItemDelete(query(account) as CFDictionary)
        guard status == errSecSuccess || status == errSecItemNotFound else {
            throw KeychainError(status: status)
        }
    }
}
```

Keychain items can survive deleting the app. On first launch after an install, clear old items if finding them would surprise the user.

## 6. Extensions and widgets

- An extension is its own process with a tight memory limit. Do not start Flutter in a widget.
- The app writes a small snapshot to the App Group container, then asks WidgetKit to reload. The widget only reads.
- The App Group identifier must be in the entitlements of the app **and** the extension, for debug and release.
- The extension has its own bundle ID, version, and signing profile. Its version must match the app's.

## 7. Concurrency settings

For app targets, main-actor isolation by default (Swift 6.2 and later) means ordinary code runs on the main actor, and work is moved off it deliberately with `@concurrent`. Libraries usually keep the `nonisolated` default. In an older project, turn on complete concurrency checking as warnings, fix one module at a time, then switch the language mode.

## 8. A test

```swift
import Testing

struct FailingRepository: OrdersRepository {
    func orders() async throws -> [Order] { throw OrdersFailure.offline }
}

@MainActor
@Test func showsFailureWhenOffline() async {
    let model = OrdersModel(repository: FailingRepository())
    await model.load()
    #expect(model.orders == nil)
    #expect(model.failure == .offline)
}
```
