from typing import Any, Iterable, override

from zmq import Frame

from faststream._internal.endpoint.publisher import PublisherSpecification
from faststream._internal.endpoint.publisher import PublisherUsecase
from faststream._internal.types import PublisherMiddleware
from faststream._internal.basic_types import SendableMessage
from faststream.message import gen_cor_id
from faststream.response.publish_type import PublishType
from faststream.response.response import PublishCommand
from faststream.zero.publisher.config import ZMQPusblisherConfig
from faststream.zero.response import ZMQPublishCommand


class LogicPublisher(PublisherUsecase):

    def __init__(
        self,
        config: ZMQPusblisherConfig,
        specification: PublisherSpecification[Any, Any],
    ) -> None:
        super().__init__(config, specification)

    @override
    async def publish(
        self,
        message: "SendableMessage",
        correlation_id: str | None = None,
    ) -> None:
        cmd = ZMQPublishCommand(
            message,
            correlation_id=correlation_id or gen_cor_id(),
            _publish_type=PublishType.PUBLISH,
        )
        response = await self._basic_publish(
            cmd,
            producer=self._outer_config.producer,
            _extra_middlewares=(),
        )

        return response

    @override
    async def _publish(
        self,
        cmd: PublishCommand,
        *,
        _extra_middlewares: Iterable[PublisherMiddleware[PublishCommand]]
    ) -> None:
        cmd = ZMQPublishCommand.from_cmd(cmd)
        producer = self._outer_config.producer
        await self._basic_publish(
            cmd,
            producer=producer,
            _extra_middlewares=_extra_middlewares,
        )

    @override
    async def request(
        self,
        message: "SendableMessage",
        correlation_id: str | None = None,
    ) -> Frame,
        cmd = ZMQPublishCommand(
            body=message,
            correlation_id=correlation_id or gen_cor_id(),
            _publish_type=PublishType.REQUEST,
        )
        producer = self._outer_config.producer
        msg = await self._basic_request(
            cmd,
            producer=producer,
        )

        return msg
