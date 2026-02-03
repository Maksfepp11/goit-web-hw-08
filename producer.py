
import pika
from faker import Faker
from models_rabbit import Contact

fake = Faker()

connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = connection.channel()
channel.queue_declare(queue='email_queue')

def create_tasks():
    for _ in range(5):  
        contact = Contact(
            fullname=fake.name(),
            email=fake.email()
        ).save()
        
     
        channel.basic_publish(
            exchange='',
            routing_key='email_queue',
            body=str(contact.id)
        )
        print(f" [x] Створено контакт та додано в чергу: {contact.fullname}")

    connection.close()

if __name__ == "__main__":
    create_tasks()