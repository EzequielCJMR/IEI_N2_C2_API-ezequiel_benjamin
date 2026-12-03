USE inventario_db;

-- Replace the placeholder with the same local-only password configured in .env.
CREATE USER IF NOT EXISTS 'inventario_user'@'localhost'
    IDENTIFIED BY 'replace_with_a_local_password';

GRANT ALL PRIVILEGES ON inventario_db.* TO 'inventario_user'@'localhost';
FLUSH PRIVILEGES;
