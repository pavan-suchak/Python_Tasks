# 14. Abstract Base Class Create an abstract Notification class with send(). Implement EmailNotification, SMSNotification, and PushNotification.

from abc import ABC, abstractmethod

class Notification(ABC):

    @abstractmethod
    def sendNotification(self):
        pass

class EmailNotification(Notification):

    def sendNotification(self):
        print("This is From Email Notification Class")

class SMSNotification(Notification):

    def sendNotification(self):
        print("This is From SMS Notification Class")

class PushNotification(Notification):

    def sendNotification(self):
        print("This is From Push Notification Class")

email = EmailNotification()
sms = SMSNotification()
push = PushNotification()

email.sendNotification()
sms.sendNotification()
push.sendNotification()