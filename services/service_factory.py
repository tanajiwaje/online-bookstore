from models import MODEL_REGISTRY
from services.base_service import BaseService

def get_service(entity):
    model = MODEL_REGISTRY.get(entity)
    if not model:
        return None
    return BaseService(model)
