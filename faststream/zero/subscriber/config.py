from dataclasses import dataclass
from faststream.zero.configs.broker import ZeroBrokerConfig

from faststream._internal.configs import (
    SubscriberSpecificationConfig,
    SubscriberUsecaseConfig,
)


@dataclass(kw_only=True)
class ZeroSubcscriberConfig(SubscriberUsecaseConfig):
    _outer_config: ZeroBrokerConfig


@dataclass(kw_only=True)
class ZeroSubscriberSpecificationConfig(SubscriberSpecificationConfig):
    endpoint: str