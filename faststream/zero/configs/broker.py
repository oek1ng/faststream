

from dataclasses import dataclass
from zmq.asyncio import Context

from faststream._internal.configs.broker import BrokerConfig


@dataclass(kw_only=True)
class ZeroBrokerConfig(BrokerConfig):
    sock_ctx: Context



