# -*- coding: utf-8 -*-
"""
Created on Thu Sep 12 23:07:51 2024

@author: Chris Landry
"""

from flask import g
import sqlite3


def connect_db():
    sql=sqlite3.connect('C:\\Users\\Marco\\Desktop\\Question_and_answer_app\\database.db')
    sql.row_factory = sqlite3.Row
    return sql

def get_db():
    if not hasattr(g, 'sqlite_db'):
        g.sqlite_db = connect_db()
    return g.sqlite_db