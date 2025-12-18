from dataclasses import dataclass

from faststream._internal.configs import BrokerConfig


@dataclass(kw_only=True)
class ZMQBrokerConfig(BrokerConfig):
    pass
