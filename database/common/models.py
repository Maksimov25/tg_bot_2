from datetime import datetime
import peewee as pw

db = pw.SqliteDatabase('database.db')

class BaseModel(pw.Model):
    class Meta:
        database = db

class CatFact(BaseModel):
    text = pw.TextField()
    language = pw.CharField(max_length=10, default='rus')
    created_at = pw.DateTimeField(default=datetime.now)

    class Meta:
        table_name = 'Cat_Facts'

