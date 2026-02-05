import pika
import json


def callback(ch, method, properties, body):
    event = json.loads(body)
    print("Processado:", event)


conn = pika.BlockingConnection(pika.ConnectionParameters("rabbitmq"))
ch = conn.channel()
ch.queue_declare(queue="events")
ch.basic_consume(queue="events", on_message_callback=callback, auto_ack=True)

ch.start_consuming()
