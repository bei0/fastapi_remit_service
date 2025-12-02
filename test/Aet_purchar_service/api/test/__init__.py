from remit_service.base.controller import Controller, RequestGet


@Controller(prefix="", tags=["接口文档"])
class DocsView:

    @RequestGet(path="/test")
    async def test(self,):
        return {"service": "Aet_purchar_service", "version": "0.1"}