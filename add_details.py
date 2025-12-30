import re

# Ler o arquivo original
with open('generate_complete.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Dicionário com detalhes para adicionar às receitas
recipe_details = {
    # Jantares (23-32)
    23: {"difficulty": "Fácil", "calories": "~95 kcal/porção", "substitutions": "Adicione frango desfiado para mais proteína. Use gengibre fresco.", "storage": "Geladeira: 4 dias. Congela perfeitamente por até 3 meses."},
    24: {"difficulty": "Fácil", "calories": "~140 kcal/porção", "substitutions": "Troque linguiça por frango desfiado ou bacon. Use brócolis no lugar da couve-flor.", "storage": "Geladeira: 3 dias. Congela bem por até 2 meses."},
    25: {"difficulty": "Muito Fácil", "calories": "~170 kcal", "substitutions": "Adicione espinafre, cogumelos ou queijo branco. Use só claras para menos calorias.", "storage": "Consuma imediatamente para melhor textura."},
    26: {"difficulty": "Fácil", "calories": "~260 kcal/porção", "substitutions": "Use camarão ou tofu. Adicione leite de coco para versão cremosa.", "storage": "Geladeira: 3 dias. Congela bem."},
    27: {"difficulty": "Fácil", "calories": "~190 kcal", "substitutions": "Use salmão, bacalhau ou robalo. Pode grelhar em vez de assar.", "storage": "Geladeira: 2 dias. Não congela bem."},
    28: {"difficulty": "Fácil", "calories": "~240 kcal/porção", "substitutions": "Adicione broto de feijão, cogumelos shitake. Use molho shoyu sem açúcar.", "storage": "Geladeira: 3 dias. Melhor consumir fresco."},
    29: {"difficulty": "Fácil", "calories": "~100 kcal/porção", "substitutions": "Use batata-doce ou mandioquinha. Adicione gengibre.", "storage": "Geladeira: 4 dias. Congela bem."},
    30: {"difficulty": "Muito Fácil", "calories": "~200 kcal", "substitutions": "Varie os legumes. Use tofu ou tempeh para versão vegetariana.", "storage": "Consuma fresco. Pode guardar por 1 dia."},
    31: {"difficulty": "Muito Fácil", "calories": "~250 kcal", "substitutions": "Adicione ervas frescas, cebola roxa. Misture queijo ralado na carne.", "storage": "Consuma na hora. Pode congelar cru."},
    32: {"difficulty": "Fácil", "calories": "~150 kcal", "substitutions": "Use couve, rúcula ou agrião. Adicione queijo cottage.", "storage": "Consuma imediatamente."},
    
    # Lanches (33-42)
    33: {"difficulty": "Fácil", "calories": "~110 kcal/unidade", "substitutions": "Use farinha de amêndoas. Adicione gotas de chocolate 70%.", "storage": "Geladeira: 5 dias. Freezer: até 2 meses."},
    34: {"difficulty": "Fácil", "calories": "~80 kcal/porção", "substitutions": "Use chia ou gergelim. Adicione alho em pó, páprica.", "storage": "Pote fechado: até 1 semana em local seco."},
    35: {"difficulty": "Fácil", "calories": "~60 kcal/porção", "substitutions": "Use berinjela, batata-doce em fatias finas. Tempere com páprica defumada.", "storage": "Consuma no dia. Perde crocância se guardar."},
    36: {"difficulty": "Fácil", "calories": "~90 kcal/porção", "substitutions": "Adicione tahine para versão homus tradicional. Use feijão branco.", "storage": "Geladeira: 5 dias em pote fechado."},
    37: {"difficulty": "Fácil", "calories": "~85 kcal/porção", "substitutions": "Use atum ou salmão. Adicione cream cheese ou iogurte grego.", "storage": "Geladeira: 4 dias em pote fechado."},
    38: {"difficulty": "Muito Fácil", "calories": "~180 kcal/porção", "substitutions": "Adicione macadâmia, pistache. Evite castanhas salgadas.", "storage": "Pote fechado: até 1 mês em local seco."},
    39: {"difficulty": "Muito Fácil", "calories": "~160 kcal", "substitutions": "Use farinha de coco. Adicione queijo ralado para versão salgada.", "storage": "Consuma imediatamente."},
    40: {"difficulty": "Fácil", "calories": "~120 kcal/unidade", "substitutions": "Use pasta de amêndoas. Adicione cacau nibs ou sementes.", "storage": "Geladeira: 2 semanas. Freezer: até 2 meses."},
    41: {"difficulty": "Fácil", "calories": "~140 kcal/unidade", "substitutions": "Adicione azeitonas, tomate seco, bacon. Use farinha de coco.", "storage": "Geladeira: 4 dias. Freezer: até 1 mês."},
    42: {"difficulty": "Muito Fácil", "calories": "~100 kcal/unidade", "substitutions": "Use pasta de amêndoas ou castanha de caju. Adicione cacau.", "storage": "Geladeira: 1 semana em pote fechado."},
    
    # Doces (43-50)
    43: {"difficulty": "Fácil", "calories": "~150 kcal/porção", "substitutions": "Use abacate congelado para textura de sorvete. Adicione essência de baunilha.", "storage": "Geladeira: 3 dias em pote fechado."},
    44: {"difficulty": "Muito Fácil", "calories": "~200 kcal/porção", "substitutions": "Use leite de amêndoas. Adicione cacau para versão chocolate.", "storage": "Geladeira: 4 dias em pote fechado."},
    45: {"difficulty": "Muito Fácil", "calories": "~180 kcal", "substitutions": "Adicione pasta de amendoim. Use farinha de coco.", "storage": "Consuma imediatamente."},
    46: {"difficulty": "Fácil", "calories": "~130 kcal/porção", "substitutions": "Use batata-doce. Adicione essência de baunilha.", "storage": "Geladeira: 5 dias. Congela bem."},
    47: {"difficulty": "Fácil", "calories": "~110 kcal/unidade", "substitutions": "Use cacau nibs. Adicione coco ralado por fora.", "storage": "Geladeira: 2 semanas. Freezer: até 2 meses."},
    48: {"difficulty": "Médio", "calories": "~160 kcal/porção", "substitutions": "Adicione frutas vermelhas. Use creme de leite de coco.", "storage": "Freezer: até 1 mês. Deixe amolecer 5 min antes de servir."},
    49: {"difficulty": "Fácil", "calories": "~140 kcal/unidade", "substitutions": "Recheie com pasta de amendoim, geleia sem açúcar ou creme de avelã.", "storage": "Consuma na hora. Pode guardar por 1 dia."},
    50: {"difficulty": "Muito Fácil", "calories": "~120 kcal/porção", "substitutions": "Use pasta de amêndoas. Adicione essência de baunilha.", "storage": "Geladeira: 1 semana em pote fechado."}
}

# Função para adicionar detalhes a uma receita
def add_details_to_recipe(match):
    recipe_num = int(re.search(r'"num": (\d+)', match.group(0)).group(1))
    
    if recipe_num in recipe_details:
        details = recipe_details[recipe_num]
        recipe_text = match.group(0)
        
        # Adicionar difficulty e calories após time
        if '"difficulty"' not in recipe_text:
            recipe_text = recipe_text.replace(
                '"time":',
                f'"difficulty": "{details["difficulty"]}", "calories": "{details["calories"]}", "time":'
            )
        
        # Adicionar substitutions e storage antes do último }
        if '"substitutions"' not in recipe_text:
            # Encontrar a posição antes do último }
            last_brace = recipe_text.rfind('}')
            recipe_text = (
                recipe_text[:last_brace] +
                f',\n             "substitutions": "{details["substitutions"]}",\n' +
                f'             "storage": "{details["storage"]}"}}'
            )
        
        return recipe_text
    
    return match.group(0)

# Aplicar as modificações
# Padrão para encontrar receitas
pattern = r'\{"num": \d+,.*?\}'

# Processar o conteúdo
modified_content = re.sub(pattern, add_details_to_recipe, content, flags=re.DOTALL)

# Salvar o arquivo modificado
with open('generate_all_detailed.py', 'w', encoding='utf-8') as f:
    f.write(modified_content)

print("✅ Arquivo criado: generate_all_detailed.py")
print("📊 Todas as 50 receitas agora têm detalhes completos!")
print("🔄 Execute: python generate_all_detailed.py")
