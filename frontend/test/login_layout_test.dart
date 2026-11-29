import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:frontend/screens/cadastro_screen.dart';
import 'package:frontend/screens/home_screen.dart';

import 'screens_test.dart' show appDeMentira, authDeMentira;

void configurarJanela(WidgetTester tester, Size tamanho) {
  tester.view.physicalSize = tamanho;
  tester.view.devicePixelRatio = 1;
  addTearDown(tester.view.resetPhysicalSize);
  addTearDown(tester.view.resetDevicePixelRatio);
}

void main() {
  testWidgets('login em janela baixa permite rolar os campos e entrar', (
    tester,
  ) async {
    configurarJanela(tester, const Size(360, 320));
    await tester.pumpWidget(appDeMentira(authDeMentira()));
    expect(tester.takeException(), isNull);

    final email = find.byType(TextField).at(0);
    final senha = find.byType(TextField).at(1);
    await tester.ensureVisible(email);
    await tester.enterText(email, 'ana@estoque.com');
    await tester.ensureVisible(senha);
    await tester.enterText(senha, 'segredo123');
    tester.testTextInput.hide();
    await tester.pumpAndSettle();
    final entrar = find.widgetWithText(ElevatedButton, 'Entrar no Sistema');
    await tester.ensureVisible(entrar);
    await tester.pumpAndSettle();
    await tester.tap(entrar);
    await tester.pumpAndSettle();

    expect(find.byType(HomeScreen), findsOneWidget);
    expect(find.text('Olá, Ana!'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets(
    'login limita os campos em tela ampla e mantém acesso ao cadastro',
    (tester) async {
      configurarJanela(tester, const Size(1280, 800));
      await tester.pumpWidget(appDeMentira(authDeMentira()));

      final email = find.byType(TextField).first;
      expect(tester.getSize(email).width, lessThanOrEqualTo(400));
      expect(tester.getCenter(email).dx, closeTo(640, 1));
      expect(
        tester.widget<TextField>(email).keyboardType,
        TextInputType.emailAddress,
      );
      await tester.tap(find.text('Não tem uma conta? Cadastre-se'));
      await tester.pumpAndSettle();

      expect(find.byType(CadastroScreen), findsOneWidget);
      expect(tester.takeException(), isNull);
    },
  );
}
