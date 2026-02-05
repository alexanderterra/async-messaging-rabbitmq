import pika
import json

conn = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
ch = conn.channel()
ch.queue_declare(queue='events')

event = {"type": "USER_CREATED", "id": 1}
ch.basic_publish(exchange='', routing_key='events', body=json.dumps(event))

conn.close()
