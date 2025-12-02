from remit_service.base.load_router import register_nestable_blueprint_for_log


def init_routes(fastapi_app):
    # 此处必须用__name__, 否则会自动引入两次
    register_nestable_blueprint_for_log(
        fastapi_app, __name__, api_name='docs'
    )

    register_nestable_blueprint_for_log(
        fastapi_app, __name__, api_name='test'
    )
