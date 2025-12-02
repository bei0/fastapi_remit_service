import base64
from enum import Enum

# from apis.docs import docs
from fastapi import Depends, HTTPException, status, APIRouter, Query
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.security import OAuth2PasswordRequestForm, HTTPBasicCredentials, HTTPBasic
from starlette.status import HTTP_401_UNAUTHORIZED
from fastapi.openapi.docs import get_redoc_html

from remit_service.base.controller import Controller, RequestGet


security = HTTPBasic()


@Controller(prefix="", tags=["接口文档"])
class DocsView:

    credentials: HTTPBasicCredentials = Depends(security)

    @RequestGet(path="/docs", include_in_schema=False)
    async def get_documentation(
            self,
            save_log: bool = Query(False, include_in_schema=False)  # 请求是否记录日志
    ):
        if self.credentials.username != "doc" or self.credentials.password != "doc":
            raise HTTPException(status_code=HTTP_401_UNAUTHORIZED,
                                detail="Incorrect email or password",
                                headers={"WWW-Authenticate": "Basic"},
                                )

        return get_swagger_ui_html(
            openapi_url="openapi.json", title="Et Admin API",
            # swagger_js_url="/static/swagger-ui/swagger-ui-bundle.js",
            # swagger_css_url="/static/swagger-ui/swagger-ui.css",
        )

    @RequestGet(path="/redoc", include_in_schema=False)
    async def redoc_html(
            self,
            save_log: bool = Query(False, include_in_schema=False)  # 请求是否记录日志
    ):

        if self.credentials.username != "doc" or self.credentials.password != "doc":
            raise HTTPException(
                status_code=HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Basic"},
            )

        return get_redoc_html(
            openapi_url="openapi.json",
            title="Et Admin API",
            # redoc_js_url="/static/redoc/bundles/redoc.standalone.js",
        )
