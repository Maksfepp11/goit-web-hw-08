import pika
import time
from models_rabbit import Contact

connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = connection.channel()
channel.queue_declare(queue='email_queue')

def callback(ch, method, properties, body):
    contact_id = body.decode()
    print(f" [v] Отримано ID: {contact_id}. Починаю розсилку...")
    
    contact = Contact.objects(id=contact_id).first()
    if contact:
        # Імітація роботи (заглушка)
        time.sleep(1) 
        contact.update(set__sent=True)
        print(f" [!] Лист надіслано для: {contact.email}")

    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(queue='email_queue', on_message_callback=callback)
print(' [*] Очікування повідомлень. Для виходу натисніть CTRL+C')
channel.start_consuming()