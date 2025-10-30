"""
Multi-Source Correlation Engine
Combines evidence from database, WAL, cache, and memory
"""

from datetime import timedelta
import hashlib

class CorrelationEngine:
    """
    Correlate findings from multiple data sources
    to build comprehensive message recovery
    """
    
    def __init__(self):
        self.database_records = []
        self.wal_records = []
        self.cache_files = []
        self.memory_dumps = []
        self.correlations = []
    
    def add_database_records(self, records):
        """Add records from database analysis"""
        self.database_records = records
        print(f"[+] Added {len(records)} database records")
    
    def add_wal_records(self, records):
        """Add records from WAL file analysis"""
        self.wal_records = records
        print(f"[+] Added {len(records)} WAL records")
    
    def add_cache_files(self, files):
        """Add files from cache analysis"""
        self.cache_files = files
        print(f"[+] Added {len(files)} cache files")
    
    def correlate_by_timestamp(self, time_window=300):
        """
        Correlate records by timestamp proximity
        
        Args:
            time_window: Time window in seconds (default 5 minutes)
            
        Returns:
            list: Correlated record groups
        """
        print(f"\n[*] Correlating by timestamp (window: {time_window}s)")
        
        correlations = []
        
        # Match database records with cache files
        for db_record in self.database_records:
            if 'timestamp' not in db_record:
                continue
            
            db_time = db_record['timestamp']
            correlation = {
                'database': db_record,
                'cache_files': [],
                'confidence': 0,
                'method': 'timestamp'
            }
            
            # Find matching cache files
            for cache_file in self.cache_files:
                if 'created' not in cache_file:
                    continue
                
                cache_time = cache_file['created']
                time_diff = abs((db_time - cache_time).total_seconds())
                
                if time_diff <= time_window:
                    correlation['cache_files'].append({
                        'file': cache_file,
                        'time_diff': time_diff
                    })
                    
                    # Calculate confidence based on time proximity
                    if time_diff < 60:
                        correlation['confidence'] += 40
                    elif time_diff < 180:
                        correlation['confidence'] += 25
                    else:
                        correlation['confidence'] += 10
            
            # Add WAL matches
            correlation['wal_matches'] = []
            for wal_record in self.wal_records:
                if 'content' in wal_record and 'chat' in db_record:
                    if db_record['chat'] in wal_record['content']:
                        correlation['wal_matches'].append(wal_record)
                        correlation['confidence'] += 20
            
            if correlation['cache_files'] or correlation['wal_matches']:
                correlations.append(correlation)
        
        print(f"[+] Found {len(correlations)} correlations")
        return correlations
    
    def correlate_by_content(self):
        """Correlate by content similarity (phone numbers, keywords)"""
        print("\n[*] Correlating by content")
        
        content_correlations = []
        
        for db_record in self.database_records:
            if 'chat' not in db_record:
                continue
            
            phone = db_record['chat']
            matches = {
                'database': db_record,
                'wal_mentions': [],
                'cache_related': []
            }
            
            # Look for phone number in WAL
            for wal_record in self.wal_records:
                if 'content' in wal_record and phone in wal_record['content']:
                    matches['wal_mentions'].append(wal_record)
            
            # Look for related cache files (by filename patterns)
            for cache_file in self.cache_files:
                filename = cache_file.get('filename', '').lower()
                # Check if filename contains part of phone number
                phone_digits = ''.join(c for c in phone if c.isdigit())
                if phone_digits and phone_digits[:4] in filename:
                    matches['cache_related'].append(cache_file)
            
            if matches['wal_mentions'] or matches['cache_related']:
                content_correlations.append(matches)
        
        print(f"[+] Found {len(content_correlations)} content correlations")
        return content_correlations
    
    def calculate_recovery_confidence(self, correlation):
        """
        Calculate confidence score for a recovery
        
        Confidence factors:
        - Multiple sources confirm = higher confidence
        - Timestamp proximity = higher confidence
        - Content matches = higher confidence
        - Single source only = lower confidence
        
        Returns:
            int: Confidence score 0-100
        """
        score = 0
        
        # Base score for database record
        if 'database' in correlation:
            score += 30
        
        # WAL file confirmation
        if 'wal_matches' in correlation and correlation['wal_matches']:
            score += 25
        
        # Cache file confirmation
        if 'cache_files' in correlation and correlation['cache_files']:
            score += 20
            # Bonus for multiple cache files
            if len(correlation['cache_files']) > 1:
                score += 10
        
        # Timestamp proximity
        if 'cache_files' in correlation:
            for cache_match in correlation['cache_files']:
                if cache_match['time_diff'] < 60:
                    score += 15
                    break
        
        return min(score, 100)
    
    def build_timeline(self):
        """
        Build chronological timeline of all events
        
        Returns:
            list: Timeline events sorted by timestamp
        """
        print("\n[*] Building recovery timeline")
        
        timeline = []
        
        # Add database events
        for record in self.database_records:
            if 'timestamp' in record:
                timeline.append({
                    'timestamp': record['timestamp'],
                    'source': 'database',
                    'type': 'message',
                    'data': record
                })
        
        # Add cache file events
        for cache_file in self.cache_files:
            if 'created' in cache_file:
                timeline.append({
                    'timestamp': cache_file['created'],
                    'source': 'cache',
                    'type': 'file',
                    'data': cache_file
                })
        
        # Sort by timestamp
        timeline.sort(key=lambda x: x['timestamp'])
        
        print(f"[+] Timeline contains {len(timeline)} events")
        return timeline
    
    def generate_correlation_report(self):
        """Generate comprehensive correlation report"""
        print("\n" + "=" * 70)
        print("CORRELATION ANALYSIS REPORT")
        print("=" * 70)
        print()
        
        # Perform correlations
        time_correlations = self.correlate_by_timestamp()
        content_correlations = self.correlate_by_content()
        
        print("\nCorrelation Summary:")
        print(f"  Timestamp-based: {len(time_correlations)}")
        print(f"  Content-based: {len(content_correlations)}")
        print()
        
        # Show high-confidence recoveries
        print("High-Confidence Recoveries:")
        for i, corr in enumerate(time_correlations[:5], 1):
            confidence = self.calculate_recovery_confidence(corr)
            if confidence >= 70:
                db_rec = corr['database']
                print(f"\n  [{i}] Confidence: {confidence}%")
                print(f"      Message: {db_rec.get('id', 'Unknown')}")
                print(f"      Chat: {db_rec.get('chat', 'Unknown')}")
                print(f"      Time: {db_rec.get('timestamp', 'Unknown')}")
                print(f"      Sources: Database", end="")
                if corr.get('wal_matches'):
                    print(" + WAL", end="")
                if corr.get('cache_files'):
                    print(f" + {len(corr['cache_files'])} cache files", end="")
                print()
        
        # Timeline
        timeline = self.build_timeline()
        
        print("\nTimeline Preview (Last 5 Events):")
        for event in timeline[-5:]:
            print(f"  {event['timestamp']} | {event['source']:10} | {event['type']}")
        
        print("\n" + "=" * 70)
        print("Key Findings:")
        print("=" * 70)
        print(f"• Total records analyzed: {len(self.database_records)}")
        print(f"• Successfully correlated: {len(time_correlations)}")
        print(f"• Multi-source confirmations: {sum(1 for c in time_correlations if len(c.get('cache_files', [])) > 0)}")
        print(f"• Average confidence: {sum(self.calculate_recovery_confidence(c) for c in time_correlations) // max(len(time_correlations), 1)}%")
        print("=" * 70)
        
        return {
            'time_correlations': time_correlations,
            'content_correlations': content_correlations,
            'timeline': timeline
        }


def test_correlation_engine():
    """Test correlation engine with sample data"""
    from datetime import datetime, timedelta
    
    print("=" * 70)
    print("Correlation Engine Test")
    print("=" * 70)
    print()
    
    engine = CorrelationEngine()
    
    # Create sample data
    base_time = datetime.now()
    
    # Sample database records
    db_records = [
        {
            'id': 'msg1',
            'chat': '1234567890@s.whatsapp.net',
            'timestamp': base_time,
            'status': 'viewed'
        },
        {
            'id': 'msg2',
            'chat': '9876543210@s.whatsapp.net',
            'timestamp': base_time + timedelta(minutes=2),
            'status': 'viewed'
        }
    ]
    
    # Sample cache files
    cache_files = [
        {
            'filename': 'view_once_12345.jpg',
            'created': base_time + timedelta(seconds=30),
            'size': 45000
        },
        {
            'filename': 'thumb_1234.jpg',
            'created': base_time + timedelta(minutes=2, seconds=15),
            'size': 23000
        }
    ]
    
    # Sample WAL records
    wal_records = [
        {
            'type': 'phone_identifier',
            'content': '1234567890@s.whatsapp.net',
            'source': 'WAL'
        }
    ]
    
    # Add to engine
    engine.add_database_records(db_records)
    engine.add_cache_files(cache_files)
    engine.add_wal_records(wal_records)
    
    # Generate report
    report = engine.generate_correlation_report()
    
    print("\n✓ Correlation engine test complete")


if __name__ == "__main__":
    test_correlation_engine()