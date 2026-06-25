from fastapi import UploadFile


class FileParserService:

    @staticmethod
    async def parse(file: UploadFile) -> str:
        """
        Parse an uploaded transcript file and return plain text.
        Currently supports only .txt files.
        """

        contents = await file.read()

        return contents.decode("utf-8")