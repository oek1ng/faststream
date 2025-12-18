from dataclasses import dataclass

from zmq.constants import SocketType

from faststream._internal.configs import SubscriberSpecificationConfig
from faststream._internal.configs.endpoint import SubscriberUsecaseConfig


@dataclass(kw_only=True)
class ZMQSubscriberSpecificationConfig(SubscriberSpecificationConfig):
    pass


@dataclass(kw_only=True)
class ZMQSubscriberConfig(SubscriberUsecaseConfig):
    addr: str
    socket_type: SocketType
