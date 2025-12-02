from remit_service.base.controller import Controller, RequestGet
from remit_service.nacos import FeignClient, GetMapping, PostMapping


@FeignClient("et_purchar_service")
class UserServiceClient:
    @GetMapping("/test")
    async def test(self):
        pass


@Controller(prefix="", tags=["接口文档"])
class DocsView:

    @RequestGet(path="/test")
    async def test(self,):
        client = UserServiceClient()
        user = await client.test()
        print(user)
        return {"service": "Aet_order_service", "version": "0.1"}
