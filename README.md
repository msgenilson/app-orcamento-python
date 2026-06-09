# Meu Orçamento

Aplicativo desktop simples para criação e gerenciamento de orçamentos. Permite cadastrar orçamentos, adicionar itens com valores e gerar impressão em PDF.

## Tecnologias

| Tecnologia | Uso |
|---|---|
| Python 3 | Linguagem principal |
| Tkinter | Interface gráfica (GUI) |
| SQLite | Banco de dados local |
| ReportLab | Geração de PDF |
| PyInstaller | Empacotamento do executável |

## Estrutura

```
app/
├── app.py              # Ponto de entrada
├── gui/                # Telas e componentes visuais
├── model/              # Modelos de dados (Orçamento, Item)
├── config/             # Configuração do banco de dados
├── util/               # Utilitários de data e número
├── assets/             # Ícones da aplicação
└── schema.sql          # Esquema do banco de dados
```

## Como executar

```bash
python app.py
```

## Como gerar o executável

```bash
pyinstaller --onefile --noconsole --icon=.\assets\icon.png .\app.py
```

O executável será gerado em `dist/app.exe`.
