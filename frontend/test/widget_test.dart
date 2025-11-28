// Test básico para la aplicación Fitness App
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:fitness_app/main.dart';

void main() {
  testWidgets('App se inicializa correctamente', (WidgetTester tester) async {
    // Build our app and trigger a frame.
    await tester.pumpWidget(const MyApp());

    // Verificar que la app se construye sin errores
    expect(find.byType(MaterialApp), findsOneWidget);
  });
}
