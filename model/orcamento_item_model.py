from model.base_model import BaseModel


class OrcamentoItemModel(BaseModel):
    def __init__(self):
        super().__init__()

    def inserir_item(self, descricao, quantidade, valor, total, orcamento_id):
        query = """
            INSERT
                INTO
                orcamento_item
            (
                descricao,
                quantidade,
                valor,
                total,
                orcamento_id
            )
            VALUES(
                ?,
                ?,
                ?,
                ?,
                ?
            )
        """
        self.execute_query(query, [descricao, quantidade, valor, total, orcamento_id])

    def atualizar_item(self, id, descricao, quantidade, valor, total):
        query = """
            UPDATE
                orcamento_item
            SET
                descricao = ?,
                quantidade = ?,
                valor = ?,
                total = ?,
                data_atualizacao = datetime(CURRENT_TIMESTAMP, 'localtime')
            WHERE
                id = ?
        """
        self.execute_query(query, [descricao, quantidade, valor, total, id])

    def deletar_item(self, id):
        query = "DELETE FROM orcamento_item WHERE id = ?"
        self.execute_query(query, [id])

    def obter_itens_orcamento(self, id, term: str = ""):
        query = """
            SELECT
                id,
                descricao,
                quantidade,
                valor,
                total
            FROM
                orcamento_item
            where
                orcamento_id like ?
                AND descricao like ?
            ORDER BY
                descricao
            """
        params = [id, "%" + term + "%"]
        return self.fetch_all(query, params)
