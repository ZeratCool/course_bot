from .start import router as start_router
from .callbacks import router as callbacks_router
from .broadcast import router as broadcast_router

def get_routers():
    return [start_router, callbacks_router, broadcast_router]