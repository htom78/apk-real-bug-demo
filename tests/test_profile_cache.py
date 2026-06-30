from __future__ import annotations

import unittest

from privacy_cache_lab import clear_cache, get_profile


class ProfileCacheTests(unittest.TestCase):
    def setUp(self) -> None:
        clear_cache()

    def test_public_profile_does_not_reuse_private_cache_entry(self) -> None:
        private_profile = get_profile("user-1", include_private=True)
        public_profile = get_profile("user-1", include_private=False)

        self.assertIn("email", private_profile)
        self.assertNotIn("email", public_profile)


if __name__ == "__main__":
    unittest.main()
