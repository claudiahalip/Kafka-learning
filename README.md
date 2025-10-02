Kafka Learning Repo 🚀

This repository contains my experiments while learning Apache Kafka using Docker and Python (confluent-kafka).

Clone this repo:

```
git clone https://github.com/<your-username>/kafka-learning.git
cd kafka-learning
```


📦 Prerequisites

Install Docker Desktop
 and make sure it’s running.

Install Python 3.9+

Create a virtual environment and install dependencies:
```
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate      # Windows

pip install -r requirements.txt

```

🐳 Running Kafka with Docker

Open Docker Desktop.

Start Kafka using docker-compose:

```
docker-compose up
```

This will spin up:

Kafka broker (KRaft mode)

Kafka storage volume

A default Docker network

To stop and remove everything:

```
docker-compose down -v
```
💻 Run Producer and Consumer

This repo includes two scripts:

producer.py → sends an order event to Kafka

tracker.py → consumes and prints the order events
```
python producer.py
```
You should see something like:
```
Delivery successful: {"order_id": "...", "user": "Bea", "item": "soup", "quantity": 6}
```

```
python tracker.py
```

Expected output:
```angular2html
🟢 consumer is running and subscribed to orders topic
📦 Received order: 6 X soup from Bea
```

