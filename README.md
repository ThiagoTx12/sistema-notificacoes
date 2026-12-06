# Sistema de Notificações Multicanal

Projeto acadêmico de Engenharia de Software para demonstrar modelagem UML e aplicação de padrões de projeto em Python.

## Objetivo

Simular o envio de notificações por três canais:

- E-mail
- SMS
- Push

O projeto é uma prova de conceito executada no terminal. Os envios são simulados e não utilizam provedores externos.

## Padrões de Projeto

### Factory Method — Criacional

`NotificationFactory` define o método `create_sender()`. As fábricas `EmailFactory`, `SMSFactory` e `PushFactory` criam os respectivos canais. Assim, o serviço principal não precisa instanciar diretamente cada classe concreta de envio.

### Strategy — Comportamental

`RetryPolicy` define o contrato `execute()`. `NoRetryPolicy` executa uma tentativa, enquanto `FixedRetryPolicy` repete a operação até o limite configurado. A política pode ser substituída sem modificar `NotificationService`.

## Requisitos

- Python 3.9 ou superior
- Nenhuma biblioteca externa é necessária

## Como executar

1. Baixe ou clone este repositório.
2. Abra um terminal na pasta do projeto.
3. Execute:

```bash
python main.py
```

Em alguns sistemas, utilize:

```bash
python3 main.py
```

4. Informe destinatário e mensagem.
5. Escolha o canal e a política de tentativas.

## Estrutura

```text
sistema_notificacoes/
├── main.py
├── README.md
└── .gitignore
```

## Limitações

Os canais retornam sucesso de forma simulada. Não há envio real de e-mail, SMS ou Push. Uma evolução futura pode integrar serviços externos, tratar falhas de rede, registrar logs e implementar uma política de espera progressiva.

## Autor

Thiago de Sousa Silva

Matrícula: 2024020168

## Licença

Projeto desenvolvido para fins acadêmicos.
