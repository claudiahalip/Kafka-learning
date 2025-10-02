import json
import uuid
from gc import callbacks

from confluent_kafka import Producer

producer_config = {'bootstrap.servers': 'localhost:9092'}

producer= Producer(producer_config)
order = {
    "order_id": str(uuid.uuid4()) ,
    "user": "Bea",
    "item": "soup",
    "quantity": 6,
}

def delivery_report(err, msg):
    if err:
        print("Message delivery failed: {}".format(err))
    else:print('Delivery successful: {}'.format(msg.value().decode('utf-8')))

value = json.dumps(order).encode('utf-8')
producer.produce(topic='orders', value=value, callback=delivery_report)
producer.flush()

