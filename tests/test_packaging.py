import io
import os

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_license_included_in_package_manifest():
    license_path = os.path.join(ROOT_DIR, 'LICENSE')
    assert os.path.isfile(license_path)

    manifest_in_path = os.path.join(ROOT_DIR, 'MANIFEST.in')
    assert os.path.isfile(manifest_in_path)
    with io.open(manifest_in_path, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    assert 'include LICENSE' in lines

    manifest_path = os.path.join(ROOT_DIR, 'MANIFEST')
    if os.path.exists(manifest_path):
        with io.open(manifest_path, 'r', encoding='utf-8') as f:
            manifest_lines = [line.strip() for line in f if line.strip()]
        assert 'LICENSE' in manifest_lines
