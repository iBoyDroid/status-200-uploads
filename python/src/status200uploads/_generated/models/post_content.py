from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostContent")


@_attrs_define
class PostContent:
    """
    Attributes:
        text (str | Unset): The caption, post text or title. Required when the post has no media. On YouTube and TikTok
            photo posts it fills the title or the description you do not send. Not used on an Instagram Story, or on a pin
            that has pinterest.title (warnings says so: field_not_used).
        media_urls (list[str] | Unset): Public URLs of the files. Whether a file is an image or a video is read from the
            end of its URL (.jpg, .png, .mp4 ...). On Skool, the type a file's address serves decides whether it is sent as
            an image or a video, and the end of its URL only when the address serves a generic type such as
            application/octet-stream; an address that serves anything else is refused (400 bad_request). A Skool post with a
            file over 100 MB at an address ending in .mp4, .mov, .webm, .m4v, .avi or .mkv is sent in the background, and
            every address of that post with such an ending is then sent as a video, whatever type it serves. A scheduled
            post fetches them when it goes out, not now (warning media_url_not_kept). Not used when file ids are sent too.
            Each must be a full web address that a URL parser reads, starting with https:// or http://; anything else (a
            file name joined in front of the address, a file path, an empty value, a value that is not text) is 400
            bad_request with error.field (for example post.content.mediaUrls[0]), before anything is sent. Every item of
            content.mediaUrls is checked, even one the network would not use (Pinterest, YouTube and a Facebook video or
            Reel use only the first, LinkedIn uploads and attaches only the first, and a Facebook post with postType text
            uses none; Instagram takes several files only as a carousel: a Reel, Story or feed image (postType reel, story
            or feed_image) with several files is 400 media_wrong_for_post_type). When Pinterest, YouTube, LinkedIn or a
            Facebook video or Reel gets only the first file, warnings says so (field_not_used). An address with spaces or
            other unusual characters that the parser reads is sent as it came.
        media_id (list[str] | Unset): File ids from POST /media, or from an upload link once POST
            /media/uploads/{file_id}/complete said ready (UUIDs; also read as mediaIds). Used first, before mediaUrls. An id
            that does not exist on your account is 404 media_not_found, and so is an upload link's file that is not ready
            yet; one still importing is waited for, then 409 media_processing. A value sent as text instead of a list is
            400. With several images or videos, Pinterest, YouTube, LinkedIn and a Facebook video or Reel post only the
            first, and warnings says so (field_not_used).
    """

    text: str | Unset = UNSET
    media_urls: list[str] | Unset = UNSET
    media_id: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        media_urls: list[str] | Unset = UNSET
        if not isinstance(self.media_urls, Unset):
            media_urls = self.media_urls

        media_id: list[str] | Unset = UNSET
        if not isinstance(self.media_id, Unset):
            media_id = self.media_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if text is not UNSET:
            field_dict["text"] = text
        if media_urls is not UNSET:
            field_dict["mediaUrls"] = media_urls
        if media_id is not UNSET:
            field_dict["mediaID"] = media_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        text = d.pop("text", UNSET)

        media_urls = cast(list[str], d.pop("mediaUrls", UNSET))

        media_id = cast(list[str], d.pop("mediaID", UNSET))

        post_content = cls(
            text=text,
            media_urls=media_urls,
            media_id=media_id,
        )

        post_content.additional_properties = d
        return post_content

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
