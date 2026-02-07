from aiogram import Router

from .user_router import router as user_router


def setup_routers() -> Router:
    """
    Create and configure the main router with all sub-routers.

    Returns:
        Router: The main router with all handlers included.
    """
    
    router = Router()
    router.include_routers(user_router)
    return router
