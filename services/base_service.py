from extension import db

class BaseService:
    def __init__(self, model):
        self.model = model

    def get_all(self):
        return self.model.query.all()

    def get_by_id(self, id):
        return self.model.query.get(id)

    def create(self, data):
        obj = self.model(**data)
        db.session.add(obj)
        db.session.commit()
        return obj

    def update(self, id, data):
        obj = self.get_by_id(id)   # ✅ FIXED
        if not obj:
            return None

        for key, value in data.items():
            setattr(obj, key, value)

        db.session.commit()
        return obj

    def delete(self, id):
        obj = self.get_by_id(id)
        if not obj:
            return False

        db.session.delete(obj)
        db.session.commit()
        return True
