from model.base_model import BaseModel


class OrcamentoModel(BaseModel):
    def __init__(self):
        super().__init__()

    def inserir_orcamento(self, descricao):
        query = "INSERT INTO orcamento (descricao) VALUES (?)"
        self.execute_query(query, [descricao])

    def atualizar_orcamento(self, id, descricao):
        query = """
            UPDATE
                orcamento
            SET
                descricao = ?
            WHERE
                id = ?
        """
        self.execute_query(query, [descricao, id])

    def deletar_orcamento(self, id):
        query = "DELETE FROM orcamento WHERE id = ?"
        self.execute_query(query, [id])

    def obter_orcamentos(self, term: str):
        query = """
            SELECT
                *
            FROM
                orcamento
            where
                descricao like ?
                OR data_registro like ?
                OR data_atualizacao like ?
            ORDER BY
                data_atualizacao DESC
            """
        params = ["%" + term + "%", "%" + term + "%", "%" + term + "%"]
        return self.fetch_all(query, params)

    def obter_orcamento(self, id):
        query = """
            SELECT
                *
            FROM
                orcamento
            where
                id like ?
            """
        params = [id]
        return self.fetch_all(query, params)

    def atualiza_totais(self, id):
        query = """
            UPDATE
                orcamento
            SET
                total_itens = (SELECT COUNT(1) FROM	orcamento_item oi WHERE	oi.orcamento_id = ?),
                total_unidade = (SELECT SUM(oi.quantidade) FROM orcamento_item oi WHERE oi.orcamento_id = ?),
                valor_total = (SELECT SUM(oi.total) FROM orcamento_item oi WHERE oi.orcamento_id = ?)
            WHERE
                orcamento.id = ?
        """
        self.execute_query(query, [id, id, id, id])