"""Queries SQL configuráveis"""

class Queries:
    """Gerencia queries baseadas na configuração"""
    
    def __init__(self, config):
        self.config = config
        self.campos = config['campos']
        self.tabela = config['banco']['tabela']
        self.status_abertos = config.get('status_abertos', ['aberto', 'em_andamento'])

    def get_query_listar_chamados(self):
        """Monta query para listar chamados abertos"""
        
        # Mapeamento de prioridade para ORDER BY
        order_cases = []
        for prio, ordem in self.config['mapeamento_prioridade'].items():
            order_cases.append(f"WHEN '{prio}' THEN {ordem}")
        
        order_by = f"""
            ORDER BY 
                CASE LOWER({self.campos['prioridade']})
                    {' '.join(order_cases)}
                    ELSE 99
                END,
                {self.campos['data_abertura']} ASC
        """
        
        # Lista de status para filtrar
        status_list = "', '".join(self.status_abertos)
        where_status = f"LOWER({self.campos['status']}) IN ('{status_list}')"
        
        # Query completa
        query = f"""
            SELECT 
                {self.campos['id']},
                {self.campos['titulo']},
                {self.campos['cliente']},
                {self.campos['prioridade']},
                {self.campos['data_abertura']}
            FROM {self.tabela}
            WHERE {where_status}
            {order_by}
        """
        
        return query

    def mapear_resultado(self, row):
        """Mapeia tupla do banco para dicionário"""
        return {
            'id': row[0],
            'titulo': row[1],
            'cliente': row[2],
            'prioridade': row[3].lower(),
            'data_abertura': str(row[4])
        }
