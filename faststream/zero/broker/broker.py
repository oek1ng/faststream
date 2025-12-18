from typing import Any, Iterable, Optional, TypedDict, Union
from zmq import Frame, Context
from zmq.asyncio import Context, Socket

from faststream._internal.broker import BrokerUsecase
from faststream._internal.broker.registrator import Registrator
from faststream._internal.configs.broker import BrokerConfig
from faststream.redis.security import BaseSecurity
from faststream.specification.schema import Tag, TagDict
from faststream.specification.schema.broker import BrokerSpec
from faststream.zero.broker.registrator import ZMQRegistrator
from faststream.zero.configs.broker import ZMQBrokerConfig



class ZMQInitKwargs(TypedDict, total=False):
    io_threads: int | Context
    shadow: Context | int


class ZMQBroker(
    ZMQRegistrator,
    BrokerUsecase[Frame, Socket],
):

    def __init__(
        self,
        *,
        addr: str,
        routers: Iterable[ZMQRegistrator] = (),
        protocol: str | None = None,
        protocol_version: str | None = None,
        description: str | None = None,
        tags: Iterable[Union["Tag", "TagDict"]] = (),
        security: Optional["BaseSecurity"] = None,
    ) -> None:
        borker_config = ZMQBrokerConfig()
        specification = BrokerSpec(
            url=[addr],
            protocol=protocol,
            protocol_version=protocol_version,
            description=description,
            tags=tags,
            security=security,
        )
        connection_kwargs = {}


        super().__init__(
            config=borker_config,
            specification=specification,
            routers=routers,
            **connection_kwargs,
        )
