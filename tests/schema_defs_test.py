"""Test that upload_design_md outputSchema has resolvable $defs."""

import json
import os
import sys
import tempfile

# Add the scripts directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'skills', 'upload-to-stitch', 'scripts'))
from upload_to_stitch import upload_design_md

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_output_schema_has_defs():
    """Test that outputSchema from upload_design_md has resolvable $defs with ScreenInstance."""
    # Create a minimal DESIGN.md for testing
    with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
        f.write('---\ntitle: Test Design\n---\n# Test Design\n')
        tmp_path = f.name

    try:
        result = upload_design_md(tmp_path)
        output_schema = result['outputSchema']

        # Acceptance: outputSchema references resolvable $defs
        assert '$defs' in output_schema, (
            "outputSchema must contain \$defs key"
        )
        defs = output_schema['$defs']

        # Acceptance: ScreenInstance schema defined within schema
        assert 'ScreenInstance' in defs, (
            "ScreenInstance must be defined within \$defs"
        )

        # ScreenInstance has required fields
        si = defs['ScreenInstance']
        assert 'id' in si.get('required', []), (
            "ScreenInstance must have 'id' in required"
        )
        assert 'name' in si.get('required', []), (
            "ScreenInstance must have 'name' in required"
        )

        # ScreenInstance has expected properties
        expected_props = {'id', 'name', 'properties', 'styles'}
        actual_props = set(si.get('properties', {}).keys())
        assert actual_props >= expected_props, (
            f"ScreenInstance properties must include {expected_props}, got {actual_props}"
        )

        print("test_output_schema_has_defs PASSED")
    finally:
        os.unlink(tmp_path)


def test_schema_is_valid_json_schema():
    """Test that the output schema is valid JSON Schema draft-07."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
        f.write('---\ntitle: Test Design\n---\n# Test Design\n')
        tmp_path = f.name

    try:
        result = upload_design_md(tmp_path)
        output_schema = result['outputSchema']

        # Schema must have $schema declaration
        assert '$schema' in output_schema, (
            "outputSchema must have \$schema declaration"
        )
        assert output_schema['$schema'] == 'http://json-schema.org/draft-07/schema#', (
            "outputSchema \$schema must be draft-07"
        )

        # \$defs must be present and non-empty
        assert '$defs' in output_schema and output_schema['$defs'], (
            "outputSchema must have non-empty \$defs"
        )

        # All \$defs entries must be valid objects
        for key, schema in output_schema['$defs'].items():
            assert isinstance(schema, dict), f"\$defs[{key!r}] must be an object"
            assert 'type' in schema, f"\$defs[{key!r}] must have 'type'"

        print("test_schema_is_valid_json_schema PASSED")
    finally:
        os.unlink(tmp_path)


if __name__ == '__main__':
    test_output_schema_has_defs()
    test_schema_is_valid_json_schema()
    print("\nAll schema-defs tests passed!")
