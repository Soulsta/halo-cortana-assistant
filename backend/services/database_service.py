"""
Azure SQL Database Service - Store and retrieve conversations
"""
import pyodbc
import logging
from typing import List, Dict, Optional
from datetime import datetime

logger = logging.getLogger(__name__)

class DatabaseService:
    def __init__(self, server: str, database: str, username: str, password: str):
        self.connection_string = (
            f"DRIVER={{ODBC Driver 18 for SQL Server}};"
            f"SERVER={server};"
            f"DATABASE={database};"
            f"UID={username};"
            f"PWD={password};"
            f"Encrypt=yes;"
            f"TrustServerCertificate=no;"
        )
        logger.info("Database service initialized")
    
    def connect(self):
        """Create database connection"""
        try:
            return pyodbc.connect(self.connection_string)
        except Exception as e:
            logger.error(f"Database connection error: {e}")
            return None
    
    def save_conversation(self, user_input: str, cortana_response: str) -> bool:
        """
        Save conversation to database
        
        Args:
            user_input: User's message
            cortana_response: Cortana's response
            
        Returns:
            True if successful, False otherwise
        """
        try:
            conn = self.connect()
            if not conn:
                return False
            
            cursor = conn.cursor()
            
            query = """
            INSERT INTO conversations (timestamp, user_input, cortana_response)
            VALUES (?, ?, ?)
            """
            
            cursor.execute(query, (datetime.now(), user_input, cortana_response))
            conn.commit()
            
            cursor.close()
            conn.close()
            
            logger.info("Conversation saved to database")
            return True
            
        except Exception as e:
            logger.error(f"Error saving conversation: {e}")
            return False
    
    def get_recent_conversations(self, limit: int = 10) -> List[Dict]:
        """
        Get recent conversations from database
        
        Args:
            limit: Number of conversations to retrieve
            
        Returns:
            List of conversation dictionaries
        """
        try:
            conn = self.connect()
            if not conn:
                return []
            
            cursor = conn.cursor()
            
            query = """
            SELECT TOP (?) id, timestamp, user_input, cortana_response
            FROM conversations
            ORDER BY timestamp DESC
            """
            
            cursor.execute(query, limit)
            
            conversations = []
            for row in cursor.fetchall():
                conversations.append({
                    'id': row[0],
                    'timestamp': row[1].isoformat(),
                    'user_input': row[2],
                    'cortana_response': row[3]
                })
            
            cursor.close()
            conn.close()
            
            logger.info(f"Retrieved {len(conversations)} conversations")
            return conversations
            
        except Exception as e:
            logger.error(f"Error retrieving conversations: {e}")
            return []
    
    def init_database(self):
        """Initialize database tables"""
        try:
            conn = self.connect()
            if not conn:
                return False
            
            cursor = conn.cursor()
            
            # Create conversations table
            create_table_query = """
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='conversations' AND xtype='U')
            CREATE TABLE conversations (
                id INT IDENTITY(1,1) PRIMARY KEY,
                timestamp DATETIME NOT NULL,
                user_input NVARCHAR(MAX) NOT NULL,
                cortana_response NVARCHAR(MAX) NOT NULL
            )
            """
            
            cursor.execute(create_table_query)
            conn.commit()
            
            cursor.close()
            conn.close()
            
            logger.info("Database initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error initializing database: {e}")
            return False
