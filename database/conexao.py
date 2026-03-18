"""Gerenciador de conexão com banco de dados"""
import mysql.connector
import psycopg2
import sqlite3
import pymssql

class DatabaseConnection:
    """Gerencia conexão com diferentes bancos"""
    
    def __init__(self, config):
        self.config = config
        self.connection = None

    def conectar(self):
        """Estabelece conexão conforme tipo do banco"""
        tipo = self.config['tipo']
        
        if tipo == 'mysql':
            self.connection = mysql.connector.connect(
                host=self.config['host'],
                port=self.config['porta'],
                database=self.config['nome'],
                user=self.config['usuario'],
                password=self.config['senha']
            )
        
        elif tipo == 'postgresql':
            self.connection = psycopg2.connect(
                host=self.config['host'],
                port=self.config['porta'],
                dbname=self.config['nome'],
                user=self.config['usuario'],
                password=self.config['senha']
            )
        
        elif tipo == 'sqlite':
            self.connection = sqlite3.connect(self.config['nome'])
        
        elif tipo == 'sqlserver':
            self.connection = pymssql.connect(
                server=self.config['host'],
                port=self.config['porta'],
                database=self.config['nome'],
                user=self.config['usuario'],
                password=self.config['senha']
            )
        
        else:
            raise ValueError(f"Tipo de banco não suportado: {tipo}")

    def cursor(self):
        """Retorna cursor do banco"""
        if not self.connection:
            self.conectar()
        return self.connection.cursor()

    def fechar(self):
        """Fecha conexão"""
        if self.connection:
            self.connection.close()
            self.connection = None
