from typing import NotRequired, TypedDict

from zmq import Frame


class UnifyZeroDict(TypedDict):
    data: bytes | Frame | memoryview
    flags: NotRequired[int]
    copy: NotRequired[bool]
    track: NotRequired[bool]
    routing_id: NotRequired[int | None]
    group: NotRequired[str | None]
