#!/usr/bin/env sh
set -e

exec gunicorn app:app --bind "0.0.0.0:${PORT:-10000}"
