"""
Experimental code - trying different approaches
Some of this works, some doesn't. Keeping it for reference.
"""

import sqlite3

# Trying to read WAL file - not working yet
def try_wal_parsing(db_path):
    """
    Attempt to parse WAL file
    TODO: This doesn't work yet, need to understand WAL format better
    """
    wal_path = db_path + "-wal"
    
    try:
        with open(wal_path, 'rb') as f:
            data = f.read(100)  # Just reading first 100 bytes to see format
            print(f"WAL file header: {data[:32].hex()}")
            # Not sure how to parse this yet...
    except FileNotFoundError:
        print("No WAL file found")

# Tried this approach first but it was too slow
def slow_message_retrieval(conn):
    """
    My first attempt - worked but was inefficient
    Keeping for reference
    """
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM message")
    all_rows = cursor.fetchall()
    
    # This loads everything into memory - bad for large databases!
    # Fixed by adding LIMIT in the main parser
    return all_rows

# Playing around with different query formats
def experimental_queries():
    """
    Different SQL queries I tried
    """
    
    # This one didn't work - wrong column names
    query1 = """
        SELECT message_id, sender, content 
        FROM messages
    """
    
    # This one was better but still not quite right
    query2 = """
        SELECT key_id, remote_jid, data
        FROM message
    """
    
    # Finally got it working with this
    query3 = """
        SELECT 
            key_id,
            key_remote_jid,
            data,
            timestamp
        FROM message
    """
    
    print("Using query3 in main parser")

# TODO: Figure out how to decrypt Signal databases
def signal_decryption_attempt():
    """
    Signal uses SQLCipher encryption
    Need to find the key first before we can read the database
    
    Key might be in:
    - shared_prefs/SignalPreferences.xml
    - Or in Android Keystore (harder to extract)
    
    Will work on this after WhatsApp is solid
    """
    pass

if __name__ == "__main__":
    print("This is experimental code - not meant to run directly")
    print("See sqlite_parser.py for working implementation")