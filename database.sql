CREATE DATABASE estoque_db;
USE estoque_db;
CERATE TABLE produtos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    quantidade INT,
    preco FLOAT
);