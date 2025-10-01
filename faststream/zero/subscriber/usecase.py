

from typing import Any
from faststream._internal.endpoint.subscriber.call_item import CallsCollection
from faststream._internal.endpoint.subscriber.mixins import TasksMixin
from faststream._internal.endpoint.subscriber.specification import SubscriberSpecification
from faststream._internal.endpoint.subscriber.usecase import SubscriberUsecase
from faststream.zero.configs.broker import ZeroBrokerConfig
from faststream.zero.message import UnifyZeroDict
from faststream.zero.subscriber.config import ZeroSubcscriberConfig


class LogicSubscriber(TasksMixin, SubscriberUsecase[UnifyZeroDict]):
    _outer_config: "ZeroBrokerConfig"

    def __init__(
        self,
        config: "ZeroSubcscriberConfig",
        specification: "SubscriberSpecification[Any, Any]",
        calls: "CallsCollection[Any]",
    ) -> None:
        super().__init__(config, specification, calls)
        self.config = config
