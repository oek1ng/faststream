
from collections.abc import Iterable, Sequence
import logging
from typing import Any, Optional, Union, override, List


from fast_depends import Provider
import zmq
from zmq.asyncio import Context, Socket
from faststream._internal.basic_types import LoggerProto
from faststream._internal.broker.broker import BrokerUsecase
from faststream._internal.broker.registrator import Registrator
from faststream._internal.constants import EMPTY
from faststream._internal.context.repository import ContextRepo
from faststream._internal.types import BrokerMiddleware, CustomCallable
from faststream.security import BaseSecurity
from faststream.specification.schema.broker import BrokerSpec
from faststream.specification.schema.extra.tag import Tag, TagDict
from faststream.zero.subscriber.factory import create_subscriber
from faststream.zero.broker.registrator import ZeroRegistrator
from faststream.zero.configs.broker import ZeroBrokerConfig
from faststream.zero.message import UnifyZeroDict
from fast_depends.library.serializer import SerializerProto
from fast_depends.dependencies import Dependant


class ZeroBroker(
    ZeroRegistrator,
    BrokerUsecase[
        UnifyZeroDict,
        Socket,
    ],
):

    def __init__(
        self,
        url: str = "tcp://localhost:5555",
        *,
        sock_ctx: Context = Context(),
        # broker base args
        graceful_timeout: float | None = 15.0,
        decoder: Optional["CustomCallable"] = None,
        parser: Optional["CustomCallable"] = None,
        dependencies: Iterable["Dependant"] = (),
        middlewares: Sequence["BrokerMiddleware[Any, Any]"] = (),
        routers: Sequence["Registrator[UnifyZeroDict]"] = (),
        # AsyncAPI args
        security: Optional["BaseSecurity"] = None,
        specification_url: str | Iterable[str] | None = None,
        protocol: str | None = None,
        protocol_version: str | None = "auto",
        description: str | None = None,
        tags: Iterable[Union["Tag", "TagDict"]] = (),
    ) -> None:
        if specification_url is None:
            specification_url = url
    

        return super().__init__(
            config=ZeroBrokerConfig(
                graceful_timeout=graceful_timeout,
                broker_decoder=decoder,
                broker_parser=parser,
                broker_dependencies=dependencies,
                broker_middlewares=middlewares,
                sock_ctx=sock_ctx,
            ),
            specification=BrokerSpec(
                url=[url],
                protocol=protocol,
                protocol_version=protocol_version,
                description=description,
                tags=tags,
                security=security,
            ),
            routers=routers,
        )

    @override
    async def _connect(self) -> Socket:
        ctx = Context.instance()
        sock = ctx.socket(zmq.SUB)
        sock.setsockopt(
            zmq.SUBSCRIBE, 1,
        )
