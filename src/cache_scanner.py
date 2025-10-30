"""
Cache File Scanner for Media Recovery
Recovers thumbnails and media files from app cache directories
"""

import os
import hashlib
from datetime import datetime
import mimetypes

class CacheScanner:
    """
    Scan application cache directories for recoverable media
    """
    
    def __init__(self, cache_path):
        self.cache_path = cache_path
        self.supported_extensions = [
            '.jpg', '.jpeg', '.png', '.gif', '.webp',  # Images
            '.mp4', '.3gp', '.mov', '.avi',            # Videos
            '.mp3', '.m4a', '.ogg', '.opus',           # Audio
            '.pdf', '.doc', '.docx'                     # Documents
        ]
    
    def scan_directory(self, recursive=True):
        """
        Scan cache directory for media files
        
        Args:
            recursive: Scan subdirectories
            
        Returns:
            list: Found cache files with metadata
        """
        if not os.path.exists(self.cache_path):
            print(f"[-] Cache directory not found: {self.cache_path}")
            return []
        
        files_found = []
        
        if recursive:
            for root, dirs, files in os.walk(self.cache_path):
                for filename in files:
                    filepath = os.path.join(root, filename)
                    file_info = self._analyze_file(filepath)
                    if file_info:
                        files_found.append(file_info)
        else:
            for filename in os.listdir(self.cache_path):
                filepath = os.path.join(self.cache_path, filename)
                if os.path.isfile(filepath):
                    file_info = self._analyze_file(filepath)
                    if file_info:
                        files_found.append(file_info)
        
        print(f"[+] Found {len(files_found)} cached files")
        return files_found
    
    def _analyze_file(self, filepath):
        """
        Analyze individual file
        
        Returns:
            dict: File metadata or None if not relevant
        """
        try:
            # Get file stats
            stats = os.stat(filepath)
            filename = os.path.basename(filepath)
            extension = os.path.splitext(filename)[1].lower()
            
            # Check if supported type
            if extension not in self.supported_extensions:
                # Try to detect by content
                mime_type = self._detect_mime_type(filepath)
                if not mime_type:
                    return None
            else:
                mime_type = mimetypes.types_map.get(extension, 'unknown')
            
            # Calculate hash for chain of custody
            file_hash = self._calculate_hash(filepath)
            
            file_info = {
                'filename': filename,
                'filepath': filepath,
                'size': stats.st_size,
                'created': datetime.fromtimestamp(stats.st_ctime),
                'modified': datetime.fromtimestamp(stats.st_mtime),
                'accessed': datetime.fromtimestamp(stats.st_atime),
                'extension': extension,
                'mime_type': mime_type,
                'hash': file_hash,
                'category': self._categorize_file(extension, mime_type)
            }
            
            return file_info
            
        except Exception as e:
            print(f"[-] Error analyzing {filepath}: {e}")
            return None
    
    def _detect_mime_type(self, filepath):
        """Detect MIME type by reading file header"""
        try:
            with open(filepath, 'rb') as f:
                header = f.read(12)
                
                # Check magic numbers
                if header.startswith(b'\xFF\xD8\xFF'):
                    return 'image/jpeg'
                elif header.startswith(b'\x89PNG'):
                    return 'image/png'
                elif header.startswith(b'GIF89a') or header.startswith(b'GIF87a'):
                    return 'image/gif'
                elif header[4:12] == b'ftypmp42' or header[4:12] == b'ftypisom':
                    return 'video/mp4'
                
        except:
            pass
        
        return None
    
    def _calculate_hash(self, filepath):
        """Calculate SHA256 hash of file"""
        try:
            sha256 = hashlib.sha256()
            with open(filepath, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b''):
                    sha256.update(chunk)
            return sha256.hexdigest()
        except:
            return None
    
    def _categorize_file(self, extension, mime_type):
        """Categorize file type"""
        if 'image' in mime_type:
            return 'image'
        elif 'video' in mime_type:
            return 'video'
        elif 'audio' in mime_type:
            return 'audio'
        elif 'pdf' in mime_type or 'document' in mime_type:
            return 'document'
        else:
            return 'other'
    
    def find_view_once_thumbnails(self, files):
        """
        Identify potential View Once thumbnails
        
        Args:
            files: List of file info dicts from scan_directory
            
        Returns:
            list: Files likely to be View Once thumbnails
        """
        view_once_files = []
        
        for file_info in files:
            filename = file_info['filename'].lower()
            
            # WhatsApp View Once thumbnails often have these patterns
            if 'view_once' in filename or 'thumbnail' in filename:
                file_info['likelihood'] = 'high'
                view_once_files.append(file_info)
            # Small images (< 50KB) might be thumbnails
            elif file_info['category'] == 'image' and file_info['size'] < 50000:
                file_info['likelihood'] = 'medium'
                view_once_files.append(file_info)
        
        print(f"[+] Found {len(view_once_files)} potential View Once thumbnails")
        return view_once_files
    
    def export_findings(self, files, output_file):
        """Export findings to JSON"""
        import json
        
        try:
            # Convert datetime objects to strings
            export_data = []
            for f in files:
                f_copy = f.copy()
                f_copy['created'] = f['created'].isoformat()
                f_copy['modified'] = f['modified'].isoformat()
                f_copy['accessed'] = f['accessed'].isoformat()
                export_data.append(f_copy)
            
            with open(output_file, 'w', encoding='utf-8') as outfile:
                json.dump(export_data, outfile, indent=2)
            
            print(f"[+] Exported findings to {output_file}")
            return True
        except Exception as e:
            print(f"[-] Error exporting: {e}")
            return False


def test_cache_scanner():
    """Test cache scanner"""
    print("=" * 60)
    print("Cache File Scanner Test")
    print("=" * 60)
    print()
    
    # Create test cache directory
    test_cache = "test_data/mock_cache"
    os.makedirs(test_cache, exist_ok=True)
    
    # Create some test files
    test_files = [
        "view_once_12345.jpg",
        "thumbnail_67890.jpg",
        "normal_photo.jpg",
        "video_cache.mp4"
    ]
    
    for filename in test_files:
        filepath = os.path.join(test_cache, filename)
        if not os.path.exists(filepath):
            # Create dummy file
            with open(filepath, 'wb') as f:
                # Write JPEG header for .jpg files
                if filename.endswith('.jpg'):
                    f.write(b'\xFF\xD8\xFF\xE0\x00\x10JFIF')
                f.write(b'0' * 1024)  # 1KB dummy data
    
    scanner = CacheScanner(test_cache)
    files = scanner.scan_directory()
    
    if files:
        print("\nFound cache files:")
        for f in files:
            print(f"\n  File: {f['filename']}")
            print(f"  Size: {f['size']} bytes")
            print(f"  Type: {f['category']}")
            print(f"  Modified: {f['modified']}")
        
        # Look for View Once specific files
        vo_files = scanner.find_view_once_thumbnails(files)
        
        if vo_files:
            print("\n" + "=" * 60)
            print("Potential View Once Thumbnails:")
            print("=" * 60)
            for f in vo_files:
                print(f"\n  ✓ {f['filename']}")
                print(f"    Likelihood: {f['likelihood']}")
                print(f"    Hash: {f['hash'][:16]}...")


if __name__ == "__main__":
    test_cache_scanner()