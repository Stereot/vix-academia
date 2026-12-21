# Vix Academia: protótipo do app do aluno

Protótipo independente feito para apresentar à Vix Academia. Não é o app oficial da academia.

- Abre no navegador do celular e pode ser instalado na tela inicial.
- Os dados (fichas, histórico) ficam só no aparelho.
- Dados de exercícios: [MoveKit](https://movekit.com), licença CC BY 4.0. O app usa só o `catalogo.js`, gerado por `gerar-catalogo.py` a partir dos arquivos JSON do MoveKit (não incluídos aqui; licença e créditos em `dados/`).
- As animações vêm de `previews.movekit.com`, com marca d'água, e servem só para demonstração. O uso real exige o pacote pago do MoveKit.
- Alimentação: registro de refeição por foto em **modo simulado** (desenhos de pratos e respostas prontas, sem IA nem servidor). Valores nutricionais aproximados, só para demonstração; não é orientação nutricional.

## Comunidade e check-in pós-treino (simulados)

A aba Comunidade (feed, avaliações, "Usar este treino", rankings, desafio do mês e avisos) usa pessoas, posts e números de exemplo, guardados só no aparelho. O check-in pós-treino (esforço, dor, energia) também fica só no aparelho.

Uma versão real precisa de: servidor e login, moderação pela academia, botão de denunciar, consentimento para fotos e tratamento de dados de saúde (dor, esforço, sono) conforme a LGPD.
