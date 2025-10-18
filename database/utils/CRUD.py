def _store_data(db, model, *data):
   if not data:
      return
   with db.atomic():
      model.insert_many(data).execute()

def _retrieve_data(model, *columns):
    """
    Возвращает все записи из модели
    Если указаны columns, то только эти колонки, иначе все
    """
    query = model.select(*columns) if columns else model.select()
    return query

def _update_data(model, values, where=None):
   res = model.update(**values)
   if where is not None:
      res = res.where(where)
   res.execute()

def _delete_data(model, where=None):
   res = model.delete()
   if where is None:
      raise ValueError("Нужно указать условие для удаления")
   res = res.where(where)
   res.execute()

class CRUD:
   @staticmethod
   def create():
      return _store_data

   @staticmethod
   def retrieve():
      return _retrieve_data

   @staticmethod
   def update():
      return _update_data

   @staticmethod
   def delete():
      return _delete_data