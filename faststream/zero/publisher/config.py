from dataclasses import dataclass

from faststream._internal.configs.specification import PublisherSpecificationConfig
from faststream._internal.configs.endpoint import PublisherUsecaseConfig


@dataclass(kw_only=True)
class ZMQPusblisherSpecificationConfig(PublisherSpecificationConfig):
    pass


@dataclass(kw_only=True)
class ZMQPusblisherConfig(PublisherUsecaseConfig):
    pass
