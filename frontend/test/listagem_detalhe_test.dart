import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:provider/provider.dart';
import 'package:frontend/main.dart';
import 'package:frontend/repositories/equipamento_repository.dart';
import 'package:frontend/screens/equipamento_screen.dart';
import 'package:frontend/screens/produtos_screen.dart';

import 'equipamentos_test.dart' show equipamento, sessao, EstoqueSimulado;

Future<void> abrirLista(WidgetTester tester, http.Client cliente) async {
  await tester.pumpWidget(
    ChangeNotifierProvider.value(
      value: await sessao(),
      child: MeuAppEstoque(
        equipamentoRepository: EquipamentoRepository(cliente: cliente),
      ),
    ),
  );
  await tester.tap(find.text('Ver os produtos'));
  await tester.pump();
  await tester.pump(const Duration(milliseconds: 400));
}

void main() {
  testWidgets(
    'lista mostra carregamento e nova tentativa esconde o erro anterior',
    (tester) async {
      final respostas = [
        Completer<http.Response>(),
        Completer<http.Response>(),
      ];
      var pedidos = 0;
      await abrirLista(
        tester,
        MockClient((pedido) {
          expect(pedido.headers['Authorization'], 'Bearer token-teste');
          expect(pedido.url.path, '/equipamentos/');
          return respostas[pedidos++].future;
        }),
      );
      expect(find.byType(CircularProgressIndicator), findsOneWidget);
      expect(find.text('Nenhum equipamento cadastrado.'), findsNothing);
      respostas[0].completeError(http.ClientException('offline'));
      await tester.pumpAndSettle();
      expect(
        find.text('Não consegui carregar os equipamentos'),
        findsOneWidget,
      );
      expect(
        find.text(
          'Não consegui conectar ao servidor. Tente novamente em instantes.',
        ),
        findsOneWidget,
      );

      await tester.tap(find.text('Tentar de novo'));
      await tester.pump();
      expect(find.byType(CircularProgressIndicator), findsOneWidget);
      expect(find.text('Não consegui carregar os equipamentos'), findsNothing);
      expect(pedidos, 2);
      respostas[1].complete(EstoqueSimulado.resposta([equipamento()], 200));
      await tester.pumpAndSettle();
      expect(find.text('Notebook Dell'), findsOneWidget);
      expect(find.byType(CircularProgressIndicator), findsNothing);
      expect(find.text('Tentar de novo'), findsNothing);
    },
  );

  testWidgets(
    'detalhe trata 404 repetido, tenta de novo e volta sem refazer a lista',
    (tester) async {
      var listas = 0;
      var detalhes = 0;
      final respostaAtual = Completer<http.Response>();
      await abrirLista(
        tester,
        MockClient((pedido) async {
          expect(pedido.headers['Authorization'], 'Bearer token-teste');
          if (pedido.url.path == '/equipamentos/') {
            listas++;
            return EstoqueSimulado.resposta([equipamento()], 200);
          }
          expect(pedido.url.path, '/equipamentos/1');
          detalhes++;
          if (detalhes <= 2) {
            return EstoqueSimulado.resposta({
              'detail': 'Equipamento não encontrado',
            }, 404);
          }
          return respostaAtual.future;
        }),
      );
      await tester.pumpAndSettle();
      await tester.tap(find.text('Notebook Dell'));
      await tester.pumpAndSettle();
      expect(find.byType(EquipamentoScreen), findsOneWidget);
      expect(find.text('Não consegui carregar o equipamento'), findsOneWidget);
      expect(find.text('Equipamento não encontrado'), findsOneWidget);
      expect(find.text('Tentar de novo'), findsOneWidget);

      await tester.tap(find.text('Tentar de novo'));
      await tester.pumpAndSettle();
      expect(find.text('Equipamento não encontrado'), findsOneWidget);
      expect(detalhes, 2);

      await tester.tap(find.text('Tentar de novo'));
      await tester.pump();
      expect(find.byType(CircularProgressIndicator), findsOneWidget);
      expect(find.text('Equipamento não encontrado'), findsNothing);
      respostaAtual.complete(
        EstoqueSimulado.resposta(
          equipamento(modelo: 'Modelo atual da API'),
          200,
        ),
      );
      await tester.pumpAndSettle();
      expect(find.text('Modelo atual da API'), findsOneWidget);
      await tester.pageBack();
      await tester.pumpAndSettle();
      expect(find.byType(ProdutosScreen), findsOneWidget);
      expect(find.text('Notebook Dell'), findsOneWidget);
      expect(listas, 1);
      expect(detalhes, 3);
    },
  );
}
