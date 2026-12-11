import json
import sys
from pathlib import Path

path = Path('data/site-settings.json')

if not path.is_file():
    print('AtlasStore validation: FAILED - configuration file missing')
    sys.exit(1)

settings = json.loads(path.read_text())
message = settings.get('banner', {}).get('message')

if not isinstance(message, str) or not message.strip():
    print('AtlasStore validation: FAILED - settings or product requirements not met')
    sys.exit(1)

print('AtlasStore validation: PASSED')
