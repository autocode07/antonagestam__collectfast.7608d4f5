from typing import Optional

from django.core.files.storage import FileSystemStorage

from .base import HashStrategy


import hashlib
from typing import Optional

from django.core.files.storage import FileSystemStorage

from .base import HashStrategy


class FileSystemStrategy(HashStrategy[FileSystemStorage]):

    def get_remote_file_hash(self, prefixed_path):
        """TODO: Implement this function"""
        try:
            if not self.storage.exists(prefixed_path):
                return None
            
            with self.storage.open(prefixed_path, 'rb') as f:
                file_hash = hashlib.md5()
                for chunk in iter(lambda: f.read(4096), b""):
                    file_hash.update(chunk)
                return file_hash.hexdigest()
        except (OSError, IOError):
            return None
