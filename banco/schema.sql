-- Estrutura do banco (mesma do script "Banco Projeto de Extensão.sql").
-- Pode ser executado mais de uma vez sem erro.

CREATE TABLE IF NOT EXISTS colunas (
    id VARCHAR(50) PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    position INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS tarefas (
    id VARCHAR(50) PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    priority VARCHAR(10) NOT NULL DEFAULT 'baixa',
    due_date DATE,
    column_id VARCHAR(50) NOT NULL,
    position INTEGER NOT NULL DEFAULT 0,

    CONSTRAINT fk_tarefas_colunas
        FOREIGN KEY (column_id)
        REFERENCES colunas(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE,

    CONSTRAINT chk_priority
        CHECK (priority IN ('baixa', 'media', 'alta'))
);

CREATE INDEX IF NOT EXISTS idx_tarefas_column
ON tarefas(column_id);

CREATE INDEX IF NOT EXISTS idx_tarefas_position
ON tarefas(column_id, position);
