import os
import uvicorn
from remit_service.app import FastSkeletonApp
from test.Aet_purchar_service.api import init_routes
from test.setting import Setting

resources_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app = FastSkeletonApp(
    init_routes,
    __file__,
    resources_path=Setting.RESOURCES_DIR
).app

if __name__ == '__main__':
    uvicorn.run(app=app, host=app.HOST, port=app.PORT)
