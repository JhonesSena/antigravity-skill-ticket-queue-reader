"""Exemplo de uso da skill fora do AntGravity"""
from skill_chamados import LeitorChamados

def main():
    print("🚀 Testando Skill de Leitura de Chamados")
    print("=" * 50)
    
    # Criar skill (usa config.yaml automaticamente)
    skill = LeitorChamados()
    
    # Executar
    resultado = skill.executar()
    
    print(f"\n📌 Resultado final: {resultado}")

if __name__ == "__main__":
    main()
