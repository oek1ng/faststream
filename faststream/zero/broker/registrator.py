from typing import cast, override
from faststream._internal.broker.registrator import Registrator
from faststream.zero.subscriber.factory import create_subscriber
from faststream.zero.configs.broker import ZeroBrokerConfig
from faststream.zero.message import UnifyZeroDict
from faststream.zero.subscriber.usecase import LogicSubscriber


class ZeroRegistrator(
    Registrator[
        UnifyZeroDict,
        ZeroBrokerConfig,
    ],
):

    @override
    def subscriber(
        self,
        endpoint: str,
        *,
        # AsyncAPI information
        title: str | None = None,
        description: str | None = None,
        include_in_schema: bool = True,
    ) -> LogicSubscriber:
       return create_subscriber(
           endpoint,
           title_=title,
           description_=description,
           broker_config=cast("ZeroBrokerConfig", self.config),
       )
