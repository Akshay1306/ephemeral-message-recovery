"""
Create realistic cache files for demo
"""

import os
from datetime import datetime, timedelta
import random

def create_realistic_cache():
    """Create realistic cache directory"""
    
    cache_dir = "realistic_cache"
    os.makedirs(cache_dir, exist_ok=True)
    
    print("Creating realistic cache directory...")
    
    # JPEG header (valid image file signature)
    jpeg_header = b'\xFF\xD8\xFF\xE0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00'
    
    # PNG header
    png_header = b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01'
    
    # View Once thumbnails (these are the "deleted" ones we want to find!)
    view_once_files = [
        {
            'name': 'view_once_2024_10_28_143022.jpg',
            'size': 45000,
            'days_ago': 2,
            'header': jpeg_header
        },
        {
            'name': 'view_once_2024_10_27_160815.jpg',
            'size': 38000,
            'days_ago': 3,
            'header': jpeg_header
        },
        {
            'name': 'view_once_2024_10_26_201445.jpg',
            'size': 52000,
            'days_ago': 4,
            'header': jpeg_header
        },
        {
            'name': 'view_once_2024_10_25_221130.jpg',
            'size': 41000,
            'days_ago': 5,
            'header': jpeg_header
        },
    ]
    
    # Regular thumbnails
    regular_files = [
        {'name': 'thumb_image_001.jpg', 'size': 28000, 'days_ago': 1, 'header': jpeg_header},
        {'name': 'thumb_image_002.jpg', 'size': 33000, 'days_ago': 2, 'header': jpeg_header},
        {'name': 'cached_photo_123.jpg', 'size': 67000, 'days_ago': 3, 'header': jpeg_header},
        {'name': 'profile_pic_cache.jpg', 'size': 15000, 'days_ago': 4, 'header': jpeg_header},
        {'name': 'status_image_456.jpg', 'size': 44000, 'days_ago': 1, 'header': jpeg_header},
    ]
    
    # Video thumbnails
    video_files = [
        {'name': 'video_thumb_001.jpg', 'size': 22000, 'days_ago': 2, 'header': jpeg_header},
        {'name': 'video_thumb_002.jpg', 'size': 25000, 'days_ago': 5, 'header': jpeg_header},
    ]
    
    all_files = view_once_files + regular_files + video_files
    
    print(f"\nCreating {len(all_files)} cache files:")
    print(f"  • {len(view_once_files)} View Once thumbnails (RECOVERABLE)")
    print(f"  • {len(regular_files)} regular cached images")
    print(f"  • {len(video_files)} video thumbnails\n")
    
    for file_info in all_files:
        filepath = os.path.join(cache_dir, file_info['name'])
        
        # Create file with proper header and random data
        with open(filepath, 'wb') as f:
            # Write header
            f.write(file_info['header'])
            # Write random data to reach desired size
            remaining = file_info['size'] - len(file_info['header'])
            f.write(os.urandom(remaining))
        
        # Set file timestamp to days ago
        days_ago = file_info['days_ago']
        timestamp = (datetime.now() - timedelta(days=days_ago)).timestamp()
        os.utime(filepath, (timestamp, timestamp))
        
        file_type = "VIEW ONCE" if 'view_once' in file_info['name'] else "regular"
        print(f"  ✓ {file_info['name']:40} ({file_info['size']:6} bytes) [{file_type}]")
    
    print(f"\n✅ Cache directory created: {cache_dir}")
    print(f"\n🎯 These files will correlate with your database messages!")

if __name__ == "__main__":
    create_realistic_cache()