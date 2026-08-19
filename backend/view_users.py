#!/usr/bin/env python3
"""View all users in the database"""
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

load_dotenv()
engine = create_engine(os.getenv('DATABASE_URL'))

with engine.connect() as conn:
    result = conn.execute(text('SELECT id, name, email, role, created_at FROM users ORDER BY id'))
    rows = result.fetchall()
    
    print('\n' + '=' * 100)
    print('Current Users in PostgreSQL Database (cts_vbc)')
    print('=' * 100)
    print(f"{'ID':<5} {'Name':<25} {'Email':<40} {'Role':<10}")
    print('=' * 100)
    
    for row in rows:
        print(f"{row[0]:<5} {row[1]:<25} {row[2]:<40} {row[3]:<10}")
    
    print('=' * 100)
    print(f'Total users: {len(rows)}')
    print('=' * 100 + '\n')
