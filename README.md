# APK Real Bug Demo

Small public repository used to dogfood Agent Production Kernel against a real,
reproducible bug.

## Bug

`get_profile()` caches profiles by `user_id` only. If a private profile is
requested first, a later public request can receive cached private fields.

## Reproduce

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

The privacy cache test is expected to fail until the cache key includes the
privacy scope.
