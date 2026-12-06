from abc import ABC, abstractmethod


class Notification:
    """Armazena os dados básicos de uma notificação."""

    def __init__(self, recipient: str, message: str):
        self.recipient = recipient
        self.message = message


class NotificationSender(ABC):
    """Contrato comum para todos os canais de envio."""

    @abstractmethod
    def send(self, notification: Notification) -> bool:
        pass


class EmailSender(NotificationSender):
    def send(self, notification: Notification) -> bool:
        print(f"[E-MAIL] Para: {notification.recipient}")
        print(f"Mensagem: {notification.message}")
        return True


class SMSSender(NotificationSender):
    def send(self, notification: Notification) -> bool:
        print(f"[SMS] Para: {notification.recipient}")
        print(f"Mensagem: {notification.message}")
        return True


class PushSender(NotificationSender):
    def send(self, notification: Notification) -> bool:
        print(f"[PUSH] Para: {notification.recipient}")
        print(f"Mensagem: {notification.message}")
        return True


# FACTORY METHOD: abstração que define o método de criação.
class NotificationFactory(ABC):
    @abstractmethod
    def create_sender(self) -> NotificationSender:
        pass


class EmailFactory(NotificationFactory):
    def create_sender(self) -> NotificationSender:
        return EmailSender()


class SMSFactory(NotificationFactory):
    def create_sender(self) -> NotificationSender:
        return SMSSender()


class PushFactory(NotificationFactory):
    def create_sender(self) -> NotificationSender:
        return PushSender()


# STRATEGY: contrato para políticas de tentativa.
class RetryPolicy(ABC):
    @abstractmethod
    def execute(
        self, sender: NotificationSender, notification: Notification
    ) -> bool:
        pass


class NoRetryPolicy(RetryPolicy):
    def execute(self, sender, notification) -> bool:
        return sender.send(notification)


class FixedRetryPolicy(RetryPolicy):
    def __init__(self, max_attempts: int):
        self.max_attempts = max(1, max_attempts)

    def execute(self, sender, notification) -> bool:
        for attempt in range(1, self.max_attempts + 1):
            print(f"Tentativa {attempt} de {self.max_attempts}")
            if sender.send(notification):
                return True
        return False


class NotificationService:
    """Coordena o envio sem instanciar diretamente os canais concretos."""

    def send(self, notification, factory, policy) -> bool:
        sender = factory.create_sender()
        success = policy.execute(sender, notification)

        if success:
            print("Resultado: notificação enviada.")
        else:
            print("Resultado: falha no envio.")

        return success


def main():
    print("=== SISTEMA DE NOTIFICAÇÕES MULTICANAL ===")
    recipient = input("Destinatário: ").strip()
    message = input("Mensagem: ").strip()

    if not recipient or not message:
        print("Destinatário e mensagem são obrigatórios.")
        return

    print("\nCanal: 1 - E-mail | 2 - SMS | 3 - Push")
    option = input("Escolha: ").strip()

    factories = {
        "1": EmailFactory,
        "2": SMSFactory,
        "3": PushFactory,
    }

    factory_class = factories.get(option)
    if factory_class is None:
        print("Opção de canal inválida.")
        return

    print("\nPolítica: 1 - Sem repetição | 2 - Até 3 tentativas")
    policy_option = input("Escolha: ").strip()

    if policy_option == "1":
        policy = NoRetryPolicy()
    elif policy_option == "2":
        policy = FixedRetryPolicy(max_attempts=3)
    else:
        print("Opção de política inválida.")
        return

    notification = Notification(recipient, message)
    service = NotificationService()
    service.send(notification, factory_class(), policy)


if __name__ == "__main__":
    main()
