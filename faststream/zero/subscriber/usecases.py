from typing import Any
from faststream._internal.endpoint.subscriber.call_item import CallsCollection
from faststream._internal.endpoint.subscriber.usecase import SubscriberUsecase
from faststream._internal.types import MsgType
from faststream.confluent.subscriber.specification import SubscriberSpecification
from faststream.zero.subscriber.config import ZMQSubscriberConfig, ZMQSubscriberSpecificationConfig


class LogicSubscriber(SubscriberUsecase[MsgType]):
    """Basic class for all ZMQ Subscriber types."""

    def __init__(
        self,
        config: ZMQSubscriberConfig,
        specification: "SubscriberSpecification[Any, Any]",
        calls: CallsCollection[MsgType],
    ) -> None:
        super().__init__(config, specification, calls)
