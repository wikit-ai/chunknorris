class ChunkNorrisException(Exception):
    def __init__(self, message: str):
        super().__init__(message)


class PdfParserException(Exception):
    def __init__(self, message: str):
        super().__init__(message)


class OCRException(PdfParserException):
    """Raised when an OCR engine is misconfigured or fails.
    Subclasses PdfParserException for backward compatibility.

    Attributes:
        status_code (int | None): the HTTP status code returned by the OCR API,
            if the error comes from an HTTP error response.
    """

    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


class ImageParserException(Exception):
    def __init__(self, message: str):
        super().__init__(message)


class TextNotFoundException(Exception):
    def __init__(self, message: str):
        super().__init__(message)


class PageNotFoundException(Exception):
    def __init__(self, message: str):
        super().__init__(message)
