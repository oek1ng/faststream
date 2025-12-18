from typing import Union
from faststream.response.response import PublishCommand


class ZMQPublishCommand(PublishCommand):

    @classmethod
    def from_cmd(
        cls,
        cmd: "Union[PublishCommand, ZMQPublishCommand]",
    ) -> "ZMQPublishCommand":
        return cls(
            body=cmd.body,
            _publish_type=cmd.publish_type,
        )
