"""A response must parse whatever proxy value a server reports."""

from firecrawl.v2.types import Document, DocumentMetadata
from firecrawl.v2.utils.normalize import normalize_document_input


def _document(proxy_used: str) -> dict:
    return {
        "markdown": "# Example",
        "metadata": {"sourceURL": "https://example.com", "proxyUsed": proxy_used},
    }


def test_document_parses_a_value_reported_from_a_self_hosted_instance():
    document = Document.model_validate(normalize_document_input(_document("none")))

    assert document.metadata is not None
    assert document.metadata.proxy_used == "none"


def test_document_still_parses_the_known_proxy_values():
    for value in ("basic", "stealth"):
        document = Document.model_validate(normalize_document_input(_document(value)))

        assert document.metadata is not None
        assert document.metadata.proxy_used == value


def test_metadata_keeps_an_unexpected_proxy_value():
    metadata = DocumentMetadata.model_validate({"proxy_used": "enhanced"})

    assert metadata.proxy_used == "enhanced"
