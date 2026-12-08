
import json
import os

from jsonschema import validate
from jsonschema.exceptions import ValidationError


class SchemaValidator:

    @staticmethod
    def validate_schema(response_data, schema_file):

        project_root = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        schema_path = os.path.join(
            project_root,
            "schemas",
            schema_file
        )

        with open(schema_path, "r", encoding="utf-8") as file:
            schema = json.load(file)

        try:
            validate(
                instance=response_data,
                schema=schema
            )

        except ValidationError as error:
            raise AssertionError(
                f"JSON Schema validation failed: {error.message}"
            ) from error
