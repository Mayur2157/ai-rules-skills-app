<!-- freshness: tracked · register entry `tech-defaults` in .agents/config/freshness.json -->

# Flutter Apps — Reference

Detail behind the skill. Load the section you need. The Dart code was analysed and its tests run with Flutter 3.50 and Riverpod 3 on 2026-12-24.

## 1. Project layout

```
lib/
├── main.dart               # start-up, error handlers, ProviderScope
├── app.dart                # MaterialApp.router, theme, localisation
├── core/                   # failures, HTTP, storage, platform interfaces
├── l10n/                   # .arb files
└── features/
    └── orders/
        ├── data/           # repository, API and database access
        ├── domain/         # models; rules shared by several screens
        └── ui/             # view model, pages, widgets
test/                       # mirrors lib/
integration_test/           # one or two critical journeys
```

Dependencies point one way: `ui → domain ← data`. One feature does not import another feature's `ui`.

## 2. Model, failures, repository

```dart
// file: lib/features/orders/domain/order.dart
final class Order {
  const Order({required this.id, required this.title});

  factory Order.fromJson(Map<String, Object?> json) => switch (json) {
    {'id': final String id, 'title': final String title} => Order(
      id: id,
      title: title,
    ),
    _ => throw const FormatException('Order: unexpected shape'),
  };

  final String id;
  final String title;
}
```

```dart
// file: lib/core/app_failure.dart
sealed class AppFailure implements Exception {
  const AppFailure();
}

final class OfflineFailure extends AppFailure {
  const OfflineFailure();
}

final class SignedOutFailure extends AppFailure {
  const SignedOutFailure();
}

final class ServerFailure extends AppFailure {
  const ServerFailure(this.statusCode);
  final int statusCode;
}

final class BadDataFailure extends AppFailure {
  const BadDataFailure();
}
```

```dart
// file: lib/features/orders/data/order_repository.dart
import 'dart:async';
import 'dart:convert';

import 'package:http/http.dart' as http;

import '../../../core/app_failure.dart';
import '../domain/order.dart';

abstract interface class OrderRepository {
  Future<List<Order>> fetchOrders();
}

final class HttpOrderRepository implements OrderRepository {
  HttpOrderRepository(this._client, this._baseUrl);

  final http.Client _client;
  final Uri _baseUrl;

  @override
  Future<List<Order>> fetchOrders() async {
    final http.Response response;
    try {
      response = await _client
          .get(_baseUrl.resolve('orders'))
          .timeout(const Duration(seconds: 15));
    } on TimeoutException {
      throw const OfflineFailure();
    } on http.ClientException {
      throw const OfflineFailure();
    }

    switch (response.statusCode) {
      case 200:
        break;
      case 401:
        throw const SignedOutFailure();
      default:
        throw ServerFailure(response.statusCode);
    }

    try {
      final body = jsonDecode(response.body) as List<Object?>;
      return [
        for (final item in body) Order.fromJson(item! as Map<String, Object?>),
      ];
    } on FormatException {
      throw const BadDataFailure();
    } on TypeError {
      throw const BadDataFailure();
    }
  }
}
```

`package:http` turns socket errors into `ClientException` on every platform, so there is no need to import `dart:io` for them. For a large response, do the parsing in `Isolate.run`.

## 3. View model

```dart
// file: lib/features/orders/ui/orders_view_model.dart
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:http/http.dart' as http;

import '../data/order_repository.dart';
import '../domain/order.dart';

final httpClientProvider = Provider<http.Client>((ref) {
  final client = http.Client();
  ref.onDispose(client.close);
  return client;
});

final orderRepositoryProvider = Provider<OrderRepository>(
  (ref) => HttpOrderRepository(
    ref.watch(httpClientProvider),
    Uri.parse('https://api.example.com/v1/'),
  ),
);

final ordersProvider = AsyncNotifierProvider<OrdersViewModel, List<Order>>(
  OrdersViewModel.new,
  // Riverpod 3 retries failed providers by default. Here the user retries.
  retry: (retryCount, error) => null,
);

class OrdersViewModel extends AsyncNotifier<List<Order>> {
  @override
  Future<List<Order>> build() =>
      ref.watch(orderRepositoryProvider).fetchOrders();

  /// Reloads. Data already loaded stays visible while this runs or if it fails.
  Future<void> refresh() async {
    ref.invalidateSelf();
    try {
      await future;
    } on Exception {
      // The error is in `state`; the page shows it.
    }
  }
}
```

## 4. A page with every state

The order of the cases matters: data first, so a failed refresh does not hide it.

```dart
// file: lib/features/orders/ui/orders_page.dart
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:material_ui/material_ui.dart';

import '../../../core/app_failure.dart';
import '../domain/order.dart';
import 'orders_view_model.dart';

// Literal text keeps the example short. In an app it comes from l10n
// (app-ui-standards H12).
class OrdersPage extends ConsumerWidget {
  const OrdersPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final orders = ref.watch(ordersProvider);
    final refresh = ref.read(ordersProvider.notifier).refresh;

    return Scaffold(
      appBar: AppBar(
        title: const Text('Orders'),
        actions: [
          IconButton(
            tooltip: 'Refresh',
            onPressed: orders.isLoading ? null : refresh,
            icon: const Icon(Icons.refresh),
          ),
        ],
      ),
      body: SafeArea(
        child: switch (orders) {
          AsyncValue(:final value?, :final hasError) => Column(
            children: [
              if (hasError) const _OutOfDateBanner(),
              Expanded(
                child: value.isEmpty
                    ? const Center(child: Text('No orders yet'))
                    : _OrderList(orders: value),
              ),
            ],
          ),
          AsyncValue(:final error?) => _LoadError(
            message: messageFor(error),
            onRetry: orders.isLoading ? null : refresh,
          ),
          _ => const Center(
            child: CircularProgressIndicator(semanticsLabel: 'Loading orders'),
          ),
        },
      ),
    );
  }
}

String messageFor(Object error) => switch (error) {
  OfflineFailure() => 'You appear to be offline. Check the connection.',
  SignedOutFailure() => 'Please sign in again.',
  _ => 'Orders could not be loaded. Please try again.',
};

class _OrderList extends StatelessWidget {
  const _OrderList({required this.orders});

  final List<Order> orders;

  @override
  Widget build(BuildContext context) => ListView.builder(
    itemCount: orders.length,
    itemBuilder: (context, index) => ListTile(title: Text(orders[index].title)),
  );
}

class _OutOfDateBanner extends StatelessWidget {
  const _OutOfDateBanner();

  @override
  Widget build(BuildContext context) => Semantics(
    liveRegion: true,
    child: const ListTile(
      leading: Icon(Icons.cloud_off),
      title: Text('Could not refresh. This may be out of date.'),
    ),
  );
}

class _LoadError extends StatelessWidget {
  const _LoadError({required this.message, required this.onRetry});

  final String message;
  final VoidCallback? onRetry;

  @override
  Widget build(BuildContext context) => Center(
    child: SingleChildScrollView(
      padding: const EdgeInsets.all(24),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Text(message, textAlign: TextAlign.center),
          const SizedBox(height: 16),
          FilledButton(onPressed: onRetry, child: const Text('Try again')),
        ],
      ),
    ),
  );
}
```

## 5. Saving a draft, submitting once

```dart
// file: lib/features/orders/ui/note_editor.dart
import 'dart:async';

import 'package:material_ui/material_ui.dart';

class NoteEditor extends StatefulWidget {
  const NoteEditor({
    required this.initialText,
    required this.onSaveDraft,
    required this.onSubmit,
    super.key,
  });

  final String initialText;
  final Future<void> Function(String text) onSaveDraft;
  final Future<void> Function(String text) onSubmit;

  @override
  State<NoteEditor> createState() => _NoteEditorState();
}

class _NoteEditorState extends State<NoteEditor> {
  late final TextEditingController _text;
  late final AppLifecycleListener _lifecycle;
  bool _submitting = false;

  @override
  void initState() {
    super.initState();
    _text = TextEditingController(text: widget.initialText);
    // The system may end a hidden app without another callback, so save here.
    _lifecycle = AppLifecycleListener(
      onHide: () => unawaited(widget.onSaveDraft(_text.text)),
    );
  }

  @override
  void dispose() {
    _lifecycle.dispose();
    _text.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    if (_submitting) return;
    setState(() => _submitting = true);
    try {
      await widget.onSubmit(_text.text);
      if (!mounted) return;
      await Navigator.of(context).maybePop();
    } on Exception {
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Not sent. Your text is still here.')),
      );
    } finally {
      if (mounted) setState(() => _submitting = false);
    }
  }

  @override
  Widget build(BuildContext context) => Column(
    children: [
      TextField(
        controller: _text,
        maxLines: null,
        decoration: const InputDecoration(labelText: 'Note'),
      ),
      const SizedBox(height: 16),
      FilledButton(
        onPressed: _submitting ? null : _submit,
        child: Text(_submitting ? 'Sending…' : 'Send'),
      ),
    ],
  );
}
```

`onSaveDraft` handles its own errors, because nothing awaits it. On desktop, `AppLifecycleListener.onExitRequested` can hold back quitting until the draft is saved.

## 6. Layout by window size

```dart
// file: lib/core/adaptive_scaffold.dart
import 'package:material_ui/material_ui.dart';

typedef Destination = ({IconData icon, String label});

class AdaptiveScaffold extends StatelessWidget {
  const AdaptiveScaffold({
    required this.destinations,
    required this.selectedIndex,
    required this.onSelected,
    required this.body,
    super.key,
  });

  final List<Destination> destinations;
  final int selectedIndex;
  final ValueChanged<int> onSelected;
  final Widget body;

  @override
  Widget build(BuildContext context) {
    final width = MediaQuery.sizeOf(context).width;
    if (width < 600) {
      return Scaffold(
        body: SafeArea(child: body),
        bottomNavigationBar: NavigationBar(
          selectedIndex: selectedIndex,
          onDestinationSelected: onSelected,
          destinations: [
            for (final d in destinations)
              NavigationDestination(icon: Icon(d.icon), label: d.label),
          ],
        ),
      );
    }
    return Scaffold(
      body: SafeArea(
        child: Row(
          children: [
            NavigationRail(
              extended: width >= 1200,
              selectedIndex: selectedIndex,
              onDestinationSelected: onSelected,
              destinations: [
                for (final d in destinations)
                  NavigationRailDestination(
                    icon: Icon(d.icon),
                    label: Text(d.label),
                  ),
              ],
            ),
            const VerticalDivider(width: 1),
            Expanded(child: body),
          ],
        ),
      ),
    );
  }
}
```

## 7. Tests

A fake repository beats a mocking package for most tests: it is plain Dart, and it still compiles after a refactor.

```dart
// file: test/features/orders/orders_page_test.dart
import 'package:app_reference/core/app_failure.dart';
import 'package:app_reference/features/orders/data/order_repository.dart';
import 'package:app_reference/features/orders/domain/order.dart';
import 'package:app_reference/features/orders/ui/orders_page.dart';
import 'package:app_reference/features/orders/ui/orders_view_model.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

class FakeOrderRepository implements OrderRepository {
  FakeOrderRepository(this.respond);

  List<Order> Function() respond;

  @override
  Future<List<Order>> fetchOrders() async => respond();
}

Widget app(OrderRepository repository, {double textScale = 1}) => ProviderScope(
  overrides: [orderRepositoryProvider.overrideWithValue(repository)],
  child: MaterialApp(
    builder: (context, child) => MediaQuery(
      data: MediaQuery.of(context)
          .copyWith(textScaler: TextScaler.linear(textScale)),
      child: child!,
    ),
    home: const OrdersPage(),
  ),
);

void main() {
  const tea = Order(id: '1', title: 'Tea');

  testWidgets('offers a retry that recovers', (tester) async {
    final repository = FakeOrderRepository(() => throw const OfflineFailure());
    await tester.pumpWidget(app(repository));
    await tester.pumpAndSettle();
    expect(find.textContaining('offline'), findsOneWidget);

    repository.respond = () => [tea];
    await tester.tap(find.text('Try again'));
    await tester.pumpAndSettle();
    expect(find.text('Tea'), findsOneWidget);
  });

  testWidgets('a failed refresh keeps the data', (tester) async {
    final repository = FakeOrderRepository(() => [tea]);
    await tester.pumpWidget(app(repository));
    await tester.pumpAndSettle();

    repository.respond = () => throw const OfflineFailure();
    await tester.tap(find.byTooltip('Refresh'));
    await tester.pumpAndSettle();
    expect(find.text('Tea'), findsOneWidget);
    expect(find.textContaining('out of date'), findsOneWidget);
  });

  testWidgets('meets the accessibility guidelines', (tester) async {
    final handle = tester.ensureSemantics();
    await tester.pumpWidget(app(FakeOrderRepository(() => [tea])));
    await tester.pumpAndSettle();
    await expectLater(tester, meetsGuideline(androidTapTargetGuideline));
    await expectLater(tester, meetsGuideline(iOSTapTargetGuideline));
    await expectLater(tester, meetsGuideline(labeledTapTargetGuideline));
    await expectLater(tester, meetsGuideline(textContrastGuideline));
    handle.dispose();
  });

  testWidgets('fits a small window with large text', (tester) async {
    tester.view.devicePixelRatio = 1;
    tester.view.physicalSize = const Size(360, 480);
    addTearDown(tester.view.reset);
    final repository = FakeOrderRepository(() => throw const OfflineFailure());
    await tester.pumpWidget(app(repository, textScale: 2));
    await tester.pumpAndSettle();
    expect(tester.takeException(), isNull);
  });
}
```

Flutter's default test font is not the real one, so overflow tests catch layout mistakes but do not replace looking at the screen.

## 8. Analysis options

```yaml
include: package:flutter_lints/flutter.yaml

analyzer:
  exclude:
    - build/**
    - android/**
    - ios/**
    - windows/**
    - macos/**
    - linux/**
  language:
    strict-casts: true
    strict-inference: true

linter:
  rules:
    - cancel_subscriptions
    - close_sinks
    - unawaited_futures
```

## 9. Native calls with Pigeon

```dart
// pigeons/battery.dart — generate with: dart run pigeon --input pigeons/battery.dart
import 'package:pigeon/pigeon.dart';

@ConfigurePigeon(
  PigeonOptions(
    dartOut: 'lib/core/battery.g.dart',
    kotlinOut: 'android/app/src/main/kotlin/com/example/app/Battery.g.kt',
    swiftOut: 'ios/Runner/Battery.g.swift',
  ),
)
class BatteryReading {
  BatteryReading({required this.percent, required this.isCharging});
  int percent;
  bool isCharging;
}

@HostApi()
abstract class BatteryApi {
  @async
  BatteryReading read();
}
```

Generated files are committed and never edited. Put a Dart interface in front of the generated class, so tests and unsupported platforms can use another implementation.

## 10. Secure storage setup

`flutter_secure_storage` compiles without this setup and then fails while running:

| Platform | Needed |
|---|---|
| iOS, macOS | Keychain Sharing capability (`keychain-access-groups`) in the debug **and** release entitlements |
| Android | Exclude its data from backup, or set `android:allowBackup="false"`. A restored key cannot be decrypted. |
| Windows | The C++ ATL component of Visual Studio, to build |
| Linux | `libsecret-1-dev` to build; `libsecret` and a running keyring service on the user's computer |

Handle a failed read as "signed out", not as a crash. On Linux the keyring may be missing altogether.

## 11. Finding performance problems

1. Measure in **profile** mode on a real, slow device: `flutter run --profile`. Debug numbers mean nothing.
2. In DevTools, see whether the UI thread or the raster thread is late.
3. UI thread late: too much rebuilding, or work that belongs in an isolate. Raster thread late: large images, `saveLayer`, opacity, clips.
4. Change one thing and measure again.

## 12. Moving to `material_ui`

For an app that still imports `package:flutter/material.dart`. Do it as one change, with nothing else in it. [Official guide](https://docs.flutter.dev/release/breaking-changes/material-ui-and-cupertino-ui).

```sh
flutter pub add material_ui cupertino_ui   # only those the app uses
dart fix --apply --code=migrate_design_widgets
dart fix --apply
```

- Localisation delegates moved. Use `GlobalMaterialLocalizations.delegates` from `material_ui`, and remove the `flutter_localizations` import where it becomes ambiguous.
- `flutter gen-l10n` handles this correctly from Flutter 3.50.2. In 3.50.0 and 3.50.1 languages other than English fail at runtime.
- A plugin that still draws old widgets: update it. Until an update exists, `MaterialUiCompatibilityBridge` in `MaterialApp.builder` passes theme and texts to it, but not `Material`, `Scaffold`, or `ScaffoldMessenger`.
- Open every screen that uses a third-party widget **in debug mode**. The missing-ancestor checks do not run in release, where the same fault appears as a crash on tap.
