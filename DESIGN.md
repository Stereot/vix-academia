# Vix Academia · protótipo do app do aluno

Tokens (use só estes):
- Espaço: 4, 8, 12, 16, 24, 32, 48
- Raio: 10 (cartão), 999 (chip e botão redondo)
- Texto: 13 / 15 / 17 / 22 / 30; peso 400, 600, 700; números com tabular-nums
- Cor: fundo #0D0D0D, cartão #171717, linha #2A2A2A, texto #F2F4F7, apagado #9AA3AF, destaque amarelo #FACC33 da marca (só ação e progresso; texto escuro #141414 sobre ele), ok #3DDC97
- Toque mínimo: 44 px. Largura máxima do conteúdo: 560 px.

Regras: uma ação principal por tela, em amarelo. O verde só aparece em série feita. Sem sombra decorativa e sem gradiente.
Crédito obrigatório: "Dados de exercícios: MoveKit, CC BY 4.0" em Exercícios e em Perfil.
Animações com marca d'água de previews.movekit.com: só no protótipo. Uso real exige o pacote pago.
Marca: cores tiradas do logo público da Vix Academia (Wellhub, 20/12/2026): preto #0D0D0D, amarelo #FACC33, branco. icone.svg é um redesenho aproximado do "V", não o arquivo oficial.
Ícones do app: icone.svg (redondo), icone-192/512.png, icone-mascara-512.png (maskable) e apple-touch-icon.png (iPhone), todos gerados do mesmo "V". Logo oficial: só existe a pública de 160 px no Wellhub (baixa qualidade); pedir o arquivo à academia.

## Tema claro (21/12/2026)
O escuro continua sendo o padrão da marca. O claro usa as variáveis de `:root[data-tema=claro]`; a escolha fica no Perfil (Automático, Claro, Escuro) e o Automático segue o celular.
- Fundo #F6F5F1, cartão #FFFFFF, linha #E3E1DA, texto #141414, texto secundário #5C636C.
- Botões continuam amarelos #FACC33 com texto #141414.
- Amarelo como **texto** vira `--acc-txt` #7A5A00 no claro (o #FACC33 sobre branco não passa no contraste AA). Estrelas `--estrela` #E0A400, gráfico `--graf` #C99700, erro `--erro` #B5391C.
- Nunca usar cor fixa na interface: sempre as variáveis. Cores fixas só nos desenhos de comida.
