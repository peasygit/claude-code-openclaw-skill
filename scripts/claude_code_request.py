#!/usr/bin/env python3
"""
Example wrapper to call Claude Code via its CLI or API.

Usage (CLI):
  # requires claude CLI installed and authenticated
  python3 claude_code_request.py --cli --prompt "Fix failing tests"

Usage (API):
  export CLAUDE_API_KEY=...
  python3 claude_code_request.py --api --prompt "Fix failing tests"

Note: This script is a minimal example. Adjust headers/payloads for the current Claude Code API.
"""
import os
import sys
import argparse
import subprocess
import json


def run_cli(prompt):
    # run local claude CLI with a prompt
    p = subprocess.run(['claude', '-p', prompt], capture_output=True, text=True)
    print(p.stdout)
    if p.stderr:
        print('--- stderr ---', p.stderr, file=sys.stderr)


def run_api(prompt):
    # placeholder example — actual API endpoints and payloads may differ; consult docs
    api_key = os.environ.get('CLAUDE_API_KEY')
    if not api_key:
        print('CLAUDE_API_KEY not set', file=sys.stderr)
        sys.exit(1)
    url = 'https://api.anthropic.com/v1/claude/code'  # example only
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    payload = {
        'prompt': prompt
    }
    import urllib.request
    req = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers=headers)
    with urllib.request.urlopen(req) as r:
        print(r.read().decode())


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--cli', action='store_true')
    parser.add_argument('--api', action='store_true')
    parser.add_argument('--prompt', type=str, required=True)
    args = parser.parse_args()
    if args.cli:
        run_cli(args.prompt)
    elif args.api:
        run_api(args.prompt)
    else:
        print('Specify --cli or --api')
