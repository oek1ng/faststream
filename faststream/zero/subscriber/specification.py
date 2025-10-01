

from faststream._internal.endpoint.subscriber.specification import SubscriberSpecification
from faststream.zero.configs.broker import ZeroBrokerConfig
from faststream.zero.subscriber.config import ZeroSubscriberSpecificationConfig


class ZeroSubscriberSpecification(
    SubscriberSpecification[ZeroBrokerConfig, ZeroSubscriberSpecificationConfig],
): ...