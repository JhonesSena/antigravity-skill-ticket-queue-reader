"""Skill AntGravity para ler fila de chamados do banco de dados"""
from antgravity import Skill
from database.conexao import DatabaseConnection
from database.queries import Queries
import os
from dotenv import load_dotenv
import yaml
from pathlib import Path

load_dotenv()

class LeitorChamados(Skill):
    """
    Skill que lê chamados do banco e mostra a fila de trabalho
    """
    
    def __init__(self, config_path=None):
        super().__init__("Leitor de Fila de Chamados")
        self.config = self._carregar_config(config_path)
        self.db = DatabaseConnection(self.config['banco'])
        self.queries = Queries(self.config)

    def _carregar_config(self, config_path):
        """Carrega configuração do arquivo YAML ou env vars"""
        if not config_path:
            config_path = Path(__file__).parent / 'config.yaml'
        
        # Carrega YAML
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
        
        # Sobrescreve com env vars se existirem
        if os.getenv('DB_TYPE'):
            config['banco']['tipo'] = os.getenv('DB_TYPE')
            config['banco']['host'] = os.getenv('DB_HOST', 'localhost')
            config['banco']['porta'] = int(os.getenv('DB_PORT', 3306))
            config['banco']['nome'] = os.getenv('DB_NAME', 'helpdesk')
            config['banco']['usuario'] = os.getenv('DB_USER', 'root')
            config['banco']['senha'] = os.getenv('DB_PASSWORD', '')
            config['banco']['tabela'] = os.getenv('DB_TABLE', 'chamados')
        
        return config

    def executar(self, contexto=None):
        """
        Método principal executado pela skill
        """
        try:
            # Conectar ao banco
            self.db.conectar()
            
            # Buscar chamados
            chamados = self._buscar_chamados()
            
            # Mostrar resultado
            if chamados:
                self._mostrar_fila(chamados)
                return f"✅ Encontrados {len(chamados)} chamados na fila"
            else:
                print("📭 Nenhum chamado aberto no momento")
                return "✅ Nenhum chamado encontrado"
                
        except Exception as e:
            print(f"❌ Erro ao ler chamados: {e}")
            return f"❌ Erro: {str(e)}"
        finally:
            self.db.fechar()

    def _buscar_chamados(self):
        """Busca chamados no banco"""
        cursor = self.db.cursor()
        
        # Monta query
        query = self.queries.get_query_listar_chamados()
        
        # Executa
        cursor.execute(query)
        
        # Mapeia resultados
        chamados = []
        for row in cursor.fetchall():
            chamado = self.queries.mapear_resultado(row)
            chamados.append(chamado)
        
        return chamados

    def _mostrar_fila(self, chamados):
        """Mostra a fila formatada"""
        
        # Calcula estatísticas
        stats = {}
        for p in self.config['mapeamento_prioridade'].keys():
            stats[p] = sum(1 for c in chamados if c['prioridade'] == p)
        
        print("\n" + "=" * 80)
        print("📋 FILA DE CHAMADOS - O QUE TEM PRA FAZER")
        print("=" * 80)
        
        # Resumo
        print(f"\n📊 Resumo: {len(chamados)} chamados | ", end='')
        for prio, qtd in stats.items():
            emoji = self._emoji_prioridade(prio)
            print(f"{emoji} {qtd} {prio.upper()} ", end='')
        print()
        print("-" * 80)
        
        # Lista chamados
        for i, chamado in enumerate(chamados[:15], 1):  # Max 15 na tela
            emoji = self._emoji_prioridade(chamado['prioridade'])
            
            print(f"\n{i}. {emoji} [#{chamado['id']}] {chamado['titulo'][:50]}")
            print(f"   Cliente: {chamado['cliente']} | "
                  f"Prioridade: {chamado['prioridade'].upper()} | "
                  f"Aberto: {chamado['data_abertura'][:16]}")
        
        print("\n" + "=" * 80)
        
        # Próximos a atender
        print("\n🎯 PRÓXIMOS A ATENDER (faça esses primeiro):")
        for chamado in chamados[:5]:
            print(f"   → #{chamado['id']}: {chamado['titulo'][:50]}")

    def _emoji_prioridade(self, prioridade):
        """Retorna emoji conforme prioridade"""
        emojis = {
            'urgente': '🔴',
            'alta': '🟠',
            'media': '🟡',
            'baixa': '🔵'
        }
        return emojis.get(prioridade.lower(), '⚪')
