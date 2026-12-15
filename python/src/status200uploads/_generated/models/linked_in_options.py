from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LinkedInOptions")


@_attrs_define
class LinkedInOptions:
    """
    Attributes:
        text (str | Unset): Overrides content.text for LinkedIn.
        title (str | Unset): The title of a LinkedIn document post, where LinkedIn documents are switched on for your
            account: one PDF from your media library (its file id in content.mediaID) as the post's only file, which
            LinkedIn shows page by page, the swipeable post people call a carousel. Required for a document post (400
            document_title_required without it). A title over 400 characters is cut to its first 400, and a title_shortened
            warning says so. On any other LinkedIn post it is not used, and a field_not_used warning says so.
        carousel (bool | Unset): Not used, and named in warnings. A swipeable LinkedIn post is a document post: one PDF
            with post.linkedin.title, where LinkedIn documents are switched on for your account.
        carousel_name (str | Unset): Not used, and named in warnings (see carousel).
    """

    text: str | Unset = UNSET
    title: str | Unset = UNSET
    carousel: bool | Unset = UNSET
    carousel_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        title = self.title

        carousel = self.carousel

        carousel_name = self.carousel_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if text is not UNSET:
            field_dict["text"] = text
        if title is not UNSET:
            field_dict["title"] = title
        if carousel is not UNSET:
            field_dict["carousel"] = carousel
        if carousel_name is not UNSET:
            field_dict["carouselName"] = carousel_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        text = d.pop("text", UNSET)

        title = d.pop("title", UNSET)

        carousel = d.pop("carousel", UNSET)

        carousel_name = d.pop("carouselName", UNSET)

        linked_in_options = cls(
            text=text,
            title=title,
            carousel=carousel,
            carousel_name=carousel_name,
        )

        linked_in_options.additional_properties = d
        return linked_in_options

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
