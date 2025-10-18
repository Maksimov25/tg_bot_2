from database.utils.CRUD import CRUD
from database.common.models import db, User

db.connect()
db.create_tables([User])

crud = CRUD()

if __name__ == '__main__':
    crud()
