from mongoengine import Document, StringField, BooleanField, connect


URI = "mongodb+srv://maksumfilyas808_db_user:Maks24092007@cluster0.hlv6ew9.mongodb.net/hw08?retryWrites=true&w=majority&appName=Cluster0"
connect(host=URI, ssl=True)

class Contact(Document):
    fullname = StringField(required=True)
    email = StringField(required=True)
    sent = BooleanField(default=False)  
    meta = {"collection": "contacts"}