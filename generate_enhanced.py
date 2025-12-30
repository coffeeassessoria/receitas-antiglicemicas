# Script MELHORADO para gerar HTML com receitas DETALHADAS
# Adicionando: dificuldade, calorias, substituições, armazenamento

recipes_all = {
    "breakfast": {
        "title": "🍳 CAFÉ DA MANHÃ",
        "subtitle": "Controle Glicêmico",
        "description": "Começar o dia sem pico glicêmico • Energia estável • Saciedade",
        "image": "images/breakfast.png",
        "recipes": [
            {"num": 1, "title": "Pão de Frigideira Low Carb", "servings": "1 unidade", "time": "10 min", "difficulty": "Fácil", "calories": "~180 kcal",
             "ingredients": ["1 ovo", "1 colher (sopa) de farinha de amêndoas", "1 colher (chá) de fermento químico", "1 pitada de sal"],
             "instructions": ["Misture todos os ingredientes até formar uma massa homogênea.", "Despeje em frigideira antiaderente untada.", "Cozinhe em fogo baixo por 3 a 4 minutos de cada lado."],
             "tip": "Excelente substituto do pão tradicional, sem elevar a glicose.",
             "substitutions": "Pode substituir farinha de amêndoas por farinha de coco (use metade da quantidade).",
             "storage": "Consuma imediatamente. Pode preparar a massa e guardar na geladeira por até 1 dia."},
            
            {"num": 2, "title": "Panqueca de Banana Low Carb", "servings": "2 unidades", "time": "10 min", "difficulty": "Fácil", "calories": "~200 kcal",
             "ingredients": ["1 banana pequena bem madura", "2 ovos", "Canela a gosto"],
             "instructions": ["Amasse a banana com um garfo até formar um purê.", "Acrescente os ovos e misture bem.", "Adicione canela a gosto.", "Grelhe em frigideira antiaderente em fogo baixo, virando quando as bordas estiverem firmes."],
             "tip": "Ideal consumir com proteína (ovo cozido, pasta de amendoim) para evitar pico glicêmico.",
             "substitutions": "Pode usar abóbora cozida no lugar da banana para versão ainda mais low carb.",
             "storage": "Consuma na hora. Pode refrigerar por até 2 dias e reaquecer."},
            
            {"num": 3, "title": "Mingau de Chia com Coco", "servings": "1 porção", "time": "5 min + 2h descanso", "difficulty": "Muito Fácil", "calories": "~250 kcal",
             "ingredients": ["2 colheres (sopa) de chia", "200 ml de leite de coco sem açúcar", "Canela ou baunilha", "Opcional: frutas vermelhas"],
             "instructions": ["Misture a chia com o leite de coco em um pote.", "Adicione canela ou baunilha.", "Leve à geladeira por no mínimo 2 horas (ou overnight).", "Mexa antes de consumir e adicione frutas se desejar."],
             "tip": "Alta fibra → absorção lenta de carboidratos. Prepare à noite para consumir no café da manhã.",
             "substitutions": "Pode usar leite de amêndoas ou leite integral. Chia pode ser trocada por linhaça moída.",
             "storage": "Mantém na geladeira por até 3 dias em pote fechado."},
            
            {"num": 4, "title": "Omelete Funcional Matinal", "servings": "1 porção", "time": "8 min", "difficulty": "Fácil", "calories": "~160 kcal",
             "ingredients": ["2 ovos", "1 colher (sopa) de cebola picada", "1 colher (sopa) de tomate picado", "Sal e ervas a gosto (orégano, manjericão)"],
             "instructions": ["Bata os ovos com um garfo.", "Acrescente cebola, tomate e temperos.", "Despeje em frigideira antiaderente aquecida.", "Cozinhe em fogo médio-baixo até as bordas firmarem, então dobre ao meio."],
             "tip": "Combinação perfeita de proteína + gordura boa. Adicione queijo branco para mais saciedade.",
             "substitutions": "Pode adicionar espinafre, cogumelos, pimentão. Use 3 claras + 1 ovo inteiro para versão mais leve.",
             "storage": "Consuma imediatamente para melhor textura."},
            
            {"num": 5, "title": "Crepioca Low Carb Adaptada", "servings": "1 unidade", "time": "5 min", "difficulty": "Muito Fácil", "calories": "~140 kcal",
             "ingredients": ["1 ovo", "1 colher (sopa) de farinha de coco", "Sal a gosto", "Água se necessário"],
             "instructions": ["Bata o ovo com a farinha de coco e sal.", "Ajuste consistência com água se necessário (deve ficar líquida).", "Despeje em frigideira antiaderente bem quente.", "Grelhe em fogo médio por 2 minutos de cada lado."],
             "tip": "Versão low carb da crepioca tradicional. Recheie com frango, queijo ou atum.",
             "substitutions": "Pode usar farinha de amêndoas. Para versão tradicional, use 2 colheres de tapioca.",
             "storage": "Melhor consumir na hora. Pode guardar na geladeira por 1 dia."},
            
            {"num": 6, "title": "Iogurte Funcional com Sementes", "servings": "1 porção", "time": "3 min", "difficulty": "Muito Fácil", "calories": "~180 kcal",
             "ingredients": ["1 pote (170g) de iogurte natural sem açúcar", "1 colher (sopa) de chia ou linhaça", "Canela a gosto", "Opcional: nozes picadas"],
             "instructions": ["Coloque o iogurte em uma tigela.", "Adicione as sementes e canela.", "Misture bem e consuma imediatamente.", "Opcional: deixe descansar 5 min para sementes hidratarem."],
             "tip": "Ajuda no controle do apetite ao longo da manhã. Proteína + fibra = saciedade prolongada.",
             "substitutions": "Pode usar iogurte grego para mais proteína. Adicione cacau nibs para versão chocolate.",
             "storage": "Prepare na hora. Sementes podem ser pré-misturadas e armazenadas."},
            
            {"num": 7, "title": "Muffin Salgado Low Carb", "servings": "2 unidades", "time": "20 min", "difficulty": "Fácil", "calories": "~150 kcal/unidade",
             "ingredients": ["2 ovos", "2 colheres (sopa) de farinha de amêndoas", "1 colher (chá) de fermento", "Sal e legumes picados (tomate, espinafre, cebola)", "Opcional: queijo ralado"],
             "instructions": ["Pré-aqueça o forno a 180°C.", "Misture ovos, farinha, fermento e sal.", "Adicione legumes picados.", "Distribua em 2 forminhas de silicone untadas.", "Asse por 15 minutos ou até dourar."],
             "tip": "Ótimo para preparar com antecedência. Faça várias unidades e congele.",
             "substitutions": "Use farinha de coco (metade da quantidade). Adicione bacon ou presunto picado.",
             "storage": "Geladeira: 3 dias. Freezer: até 1 mês. Reaqueça no micro-ondas."},
            
            {"num": 8, "title": "Vitamina Verde Anti-Pico", "servings": "1 copo (300ml)", "time": "5 min", "difficulty": "Muito Fácil", "calories": "~120 kcal",
             "ingredients": ["200 ml de água ou leite vegetal", "1 punhado de folhas verdes (couve ou espinafre)", "½ maçã verde com casca", "1 pedaço pequeno de gengibre", "Suco de ½ limão"],
             "instructions": ["Lave bem as folhas verdes.", "Corte a maçã em pedaços (com casca).", "Coloque tudo no liquidificador.", "Bata por 1-2 minutos até ficar homogêneo.", "Consuma sem coar para manter as fibras."],
             "tip": "Sempre manter a fibra para reduzir impacto glicêmico. Beba logo após o preparo.",
             "substitutions": "Pode usar pepino no lugar da maçã. Adicione abacate para cremosidade.",
             "storage": "Consuma imediatamente. Pode guardar por até 6 horas na geladeira em recipiente fechado."},
            
            {"num": 9, "title": "Bolinho de Coco Low Carb", "servings": "3 unidades", "time": "15 min", "difficulty": "Fácil", "calories": "~130 kcal/unidade",
             "ingredients": ["2 ovos", "2 colheres (sopa) de coco ralado sem açúcar", "1 colher (chá) de fermento", "Canela a gosto", "Opcional: adoçante natural"],
             "instructions": ["Pré-aqueça o forno a 180°C.", "Bata os ovos levemente.", "Misture coco ralado, fermento e canela.", "Distribua em 3 forminhas de silicone.", "Asse por 12 minutos ou até dourar levemente."],
             "tip": "Perfeito para o lanche da manhã. Pode adicionar gotas de chocolate 70% cacau.",
             "substitutions": "Adicione raspas de limão para sabor cítrico. Use essência de baunilha.",
             "storage": "Geladeira: 4 dias em pote fechado. Freezer: até 2 meses."},
            
            {"num": 10, "title": "Café Funcional com Gordura Boa", "servings": "1 xícara", "time": "3 min", "difficulty": "Muito Fácil", "calories": "~100 kcal",
             "ingredients": ["1 xícara de café coado fresco", "1 colher (chá) de óleo de coco ou manteiga ghee", "Opcional: canela em pó"],
             "instructions": ["Prepare o café normalmente.", "Coloque o café quente no liquidificador.", "Adicione o óleo de coco ou ghee.", "Bata por 20-30 segundos até formar espuma.", "Sirva imediatamente."],
             "tip": "Mais saciedade e menos compulsão por doce. A gordura retarda absorção da cafeína.",
             "substitutions": "Pode usar manteiga comum. Adicione cacau em pó para versão mocha.",
             "storage": "Consuma imediatamente após o preparo."}
        ]
    },
    "lunch": {
        "title": "🍽️ ALMOÇOS & JANTARES",
        "subtitle": "Pratos Completos",
        "description": "Pratos completos • Glicemia estável • Energia sem picos",
        "image": "images/lunch.png",
        "recipes": [
            {"num": 11, "title": "Arroz de Couve-Flor Refogado", "servings": "2 porções", "time": "15 min", "difficulty": "Fácil", "calories": "~80 kcal/porção",
             "ingredients": ["1 couve-flor média triturada (use processador ou ralador)", "1 colher (sopa) de azeite de oliva", "1 dente de alho picado", "Sal e pimenta a gosto"],
             "instructions": ["Triture a couve-flor até ficar com textura de arroz.", "Aqueça o azeite e refogue o alho por 30 segundos.", "Acrescente a couve-flor triturada.", "Refogue por 5-7 minutos em fogo médio, mexendo.", "Tempere com sal e pimenta."],
             "tip": "Substitui o arroz comum sem elevar a glicose. Rende muito e é super versátil.",
             "substitutions": "Pode usar brócolis triturado. Adicione cebola, cenoura ralada ou ervas.",
             "storage": "Geladeira: 3 dias. Congela bem por até 2 meses."},
            
            {"num": 12, "title": "Frango Grelhado com Legumes", "servings": "2 porções", "time": "20 min", "difficulty": "Fácil", "calories": "~280 kcal/porção",
             "ingredients": ["2 filés de peito de frango (cerca de 300g)", "1 abobrinha média em tiras", "1 cenoura em tiras", "2 colheres (sopa) de azeite", "Sal, pimenta e ervas (alecrim, tomilho)"],
             "instructions": ["Tempere o frango com sal, pimenta e ervas.", "Aqueça 1 colher de azeite em frigideira.", "Grelhe o frango por 5-6 minutos de cada lado.", "Retire o frango e reserve.", "Na mesma frigideira, refogue os legumes por 3-4 minutos.", "Sirva o frango com os legumes."],
             "tip": "Refeição completa e balanceada. Proteína magra + fibras dos legumes.",
             "substitutions": "Use coxa de frango para versão mais suculenta. Varie os legumes (brócolis, pimentão).",
             "storage": "Geladeira: 3 dias. Congela bem separado dos legumes."},
            
            {"num": 13, "title": "Carne Moída Funcional", "servings": "3 porções", "time": "20 min", "difficulty": "Fácil", "calories": "~220 kcal/porção",
             "ingredients": ["500 g de carne moída magra (patinho ou alcatra)", "½ cebola média picada", "1 tomate grande picado", "2 dentes de alho picados", "1 colher (sopa) de azeite", "Sal, pimenta e cominho"],
             "instructions": ["Refogue a cebola e alho no azeite até dourar.", "Acrescente a carne moída.", "Refogue em fogo alto até dourar bem (8-10 min).", "Adicione o tomate picado.", "Tempere e cozinhe por mais 5 minutos.", "Ajuste sal e temperos."],
             "tip": "Versátil para diversas combinações. Sirva com salada ou legumes.",
             "substitutions": "Use carne de frango moída para versão mais leve. Adicione pimentão, berinjela.",
             "storage": "Geladeira: 4 dias. Freezer: até 3 meses em porções."},
            
            {"num": 14, "title": "Peixe Assado com Ervas", "servings": "2 porções", "time": "25 min", "difficulty": "Fácil", "calories": "~200 kcal/porção",
             "ingredients": ["2 filés de peixe branco (tilápia, merluza ou pescada - 400g)", "Suco de 1 limão", "2 dentes de alho amassados", "2 colheres (sopa) de azeite", "Ervas frescas ou secas (tomilho, alecrim, salsa)", "Sal e pimenta"],
             "instructions": ["Pré-aqueça o forno a 180°C.", "Tempere o peixe com limão, alho, sal e pimenta.", "Deixe marinar por 10 minutos.", "Coloque em assadeira, regue com azeite e polvilhe ervas.", "Asse por 20 minutos ou até o peixe ficar opaco.", "Sirva com limão extra."],
             "tip": "Proteína leve, ideal para o jantar. Ômega-3 ajuda na saúde cardiovascular.",
             "substitutions": "Use salmão para mais ômega-3. Pode grelhar em vez de assar.",
             "storage": "Geladeira: 2 dias. Não congela bem (perde textura)."},
            
            {"num": 15, "title": "Abobrinha Recheada com Frango", "servings": "2 porções", "time": "30 min", "difficulty": "Médio", "calories": "~240 kcal/porção",
             "ingredients": ["2 abobrinhas grandes", "200 g de frango cozido e desfiado", "½ cebola picada", "1 tomate picado", "1 colher (sopa) de azeite", "Sal, pimenta e orégano", "Opcional: queijo ralado"],
             "instructions": ["Corte as abobrinhas ao meio no sentido do comprimento.", "Retire a polpa com uma colher, deixando bordas de 1cm.", "Pique a polpa retirada.", "Refogue cebola, adicione polpa, tomate e frango.", "Tempere bem.", "Recheie as abobrinhas.", "Asse a 180°C por 20-25 minutos."],
             "tip": "Apresentação bonita e saborosa. Ótima para receber visitas.",
             "substitutions": "Use carne moída ou atum. Pode usar berinjela no lugar da abobrinha.",
             "storage": "Geladeira: 3 dias. Pode congelar antes de assar."},
            
            {"num": 16, "title": "Omelete de Forno Funcional", "servings": "2 porções", "time": "25 min", "difficulty": "Fácil", "calories": "~180 kcal/porção",
             "ingredients": ["4 ovos", "½ xícara de legumes picados (tomate, espinafre, cebola, pimentão)", "2 colheres (sopa) de leite ou água", "Sal, pimenta e ervas", "Opcional: queijo ralado"],
             "instructions": ["Pré-aqueça o forno a 180°C.", "Bata os ovos com leite, sal e pimenta.", "Adicione os legumes picados.", "Despeje em forma untada (20cm).", "Asse por 20 minutos ou até firmar.", "Corte em fatias e sirva."],
             "tip": "Prático para refeições rápidas. Pode preparar no domingo para a semana.",
             "substitutions": "Adicione bacon, presunto ou cogumelos. Use só claras para versão light.",
             "storage": "Geladeira: 4 dias. Reaqueça no micro-ondas ou forno."},
            
            {"num": 17, "title": "Salada Completa Anti-Pico", "servings": "1 prato grande", "time": "10 min", "difficulty": "Muito Fácil", "calories": "~320 kcal",
             "ingredients": ["2 xícaras de folhas verdes variadas (alface, rúcula, agrião)", "100g de frango grelhado ou 1 lata de atum", "½ abacate fatiado", "Tomate cereja", "Pepino fatiado", "2 colheres (sopa) de azeite extra virgem", "Suco de ½ limão", "Sal e pimenta"],
             "instructions": ["Lave e seque bem as folhas.", "Monte a base com as folhas verdes.", "Adicione a proteína escolhida.", "Distribua abacate, tomate e pepino.", "Tempere com azeite, limão, sal e pimenta.", "Misture na hora de comer."],
             "tip": "Sempre incluir proteína na salada para evitar pico glicêmico. Gordura boa do abacate aumenta saciedade.",
             "substitutions": "Use salmão, ovos cozidos ou queijo cottage. Adicione nozes ou sementes.",
             "storage": "Monte na hora. Pode pré-lavar folhas e guardar por 2 dias."},
            
            {"num": 18, "title": "Panela Única de Carne e Legumes", "servings": "3 porções", "time": "30 min", "difficulty": "Fácil", "calories": "~300 kcal/porção",
             "ingredients": ["500 g de carne (alcatra ou músculo) em cubos", "1 xícara de brócolis em floretes", "1 cenoura em rodelas", "1 abobrinha em cubos", "1 cebola picada", "2 dentes de alho", "2 colheres (sopa) de azeite", "Sal, pimenta e páprica"],
             "instructions": ["Tempere a carne com sal e pimenta.", "Aqueça o azeite em panela grande.", "Doure a carne em fogo alto (5 min).", "Adicione cebola e alho, refogue por 2 min.", "Acrescente os legumes mais duros (cenoura).", "Adicione água (½ xícara) e tampe por 10 min.", "Adicione legumes mais macios (brócolis, abobrinha).", "Cozinhe por mais 5 minutos."],
             "tip": "Refeição completa em uma panela. Menos louça, mais praticidade!",
             "substitutions": "Use frango em cubos. Varie os legumes conforme disponibilidade.",
             "storage": "Geladeira: 4 dias. Congela muito bem por até 3 meses."},
            
            {"num": 19, "title": "Frango Cremoso com Coco", "servings": "2 porções", "time": "25 min", "difficulty": "Fácil", "calories": "~310 kcal/porção",
             "ingredients": ["2 filés de frango (300g)", "100 ml de leite de coco", "1 colher (chá) de curry em pó", "½ cebola picada", "1 dente de alho", "1 colher (sopa) de azeite", "Sal e pimenta", "Coentro fresco (opcional)"],
             "instructions": ["Corte o frango em cubos.", "Tempere com sal, pimenta e curry.", "Refogue cebola e alho no azeite.", "Adicione o frango e doure por 5 min.", "Acrescente o leite de coco.", "Cozinhe em fogo baixo por 10 minutos.", "Ajuste temperos e finalize com coentro."],
             "tip": "Sabor exótico e saudável. O leite de coco adiciona cremosidade sem laticínios.",
             "substitutions": "Use camarão ou peixe. Adicione espinafre ou tomate.",
             "storage": "Geladeira: 3 dias. Congela bem por até 2 meses."},
            
            {"num": 20, "title": "Sopa Funcional de Legumes", "servings": "3 porções", "time": "30 min", "difficulty": "Fácil", "calories": "~110 kcal/porção",
             "ingredients": ["1 xícara de abóbora em cubos", "1 xícara de chuchu em cubos", "1 cenoura em rodelas", "½ cebola picada", "2 dentes de alho", "1 colher (sopa) de azeite", "4 xícaras de água ou caldo de legumes", "Sal, pimenta e ervas"],
             "instructions": ["Refogue cebola e alho no azeite.", "Adicione todos os legumes.", "Cubra com água ou caldo.", "Cozinhe por 20 minutos até legumes macios.", "Bata metade da sopa no liquidificador (para textura cremosa).", "Retorne à panela, misture e ajuste temperos.", "Sirva quente."],
             "tip": "Ideal para jantares leves, sem pico glicêmico. Hidrata e nutre.",
             "substitutions": "Varie os legumes (brócolis, couve-flor, abobrinha). Adicione gengibre.",
             "storage": "Geladeira: 5 dias. Congela perfeitamente por até 3 meses."}
        ]
    }
}

# Função para gerar HTML de cada receita COM DETALHES EXTRAS
def generate_recipe_html(recipe):
    # Badges de dificuldade com cores
    difficulty_colors = {
        "Muito Fácil": "background: linear-gradient(135deg, #d4fc79 0%, #96e6a1 100%);",
        "Fácil": "background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);",
        "Médio": "background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);"
    }
    
    difficulty_style = difficulty_colors.get(recipe.get('difficulty', 'Fácil'), difficulty_colors['Fácil'])
    
    html = f'''
                <div class="recipe-card">
                    <div class="recipe-number">{recipe['num']}</div>
                    <h3 class="recipe-title">{recipe['title']}</h3>
                    <div class="recipe-meta">
                        <span class="meta-badge">🍽️ {recipe['servings']}</span>
                        <span class="meta-badge">⏱️ {recipe['time']}</span>
                        <span class="meta-badge" style="{difficulty_style} color: #2d3748;">📊 {recipe.get('difficulty', 'Fácil')}</span>
                        <span class="meta-badge">🔥 {recipe.get('calories', 'N/A')}</span>
                    </div>
                    <div class="recipe-section">
                        <h4 class="section-title">📋 Ingredientes</h4>
                        <ul>
'''
    for ing in recipe["ingredients"]:
        html += f'                            <li>{ing}</li>\n'
    
    html += '''                        </ul>
                    </div>
                    <div class="recipe-section">
                        <h4 class="section-title">👨‍🍳 Modo de Preparo</h4>
                        <ul>
'''
    for i, inst in enumerate(recipe["instructions"], 1):
        html += f'                            <li><strong>Passo {i}:</strong> {inst}</li>\n'
    
    html += f'''                        </ul>
                    </div>
                    <div class="recipe-tip">
                        <div class="tip-title">💡 Dica Glicêmica</div>
                        <div class="tip-content">{recipe['tip']}</div>
                    </div>
'''
    
    # Adicionar substituições se existir
    if 'substitutions' in recipe:
        html += f'''                    <div class="recipe-substitutions">
                        <div class="sub-title">🔄 Substituições</div>
                        <div class="sub-content">{recipe['substitutions']}</div>
                    </div>
'''
    
    # Adicionar armazenamento se existir
    if 'storage' in recipe:
        html += f'''                    <div class="recipe-storage">
                        <div class="storage-title">📦 Armazenamento</div>
                        <div class="storage-content">{recipe['storage']}</div>
                    </div>
'''
    
    html += '''                </div>
'''
    return html

# Gerar HTML completo
html = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>50 Receitas Antiglicêmicas - Guia Completo</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <h1>🍽️ 50 Receitas Antiglicêmicas</h1>
        <p class="subtitle">Controle Glicêmico • Energia Estável • Saciedade</p>
    </header>

    <div class="container">
        <nav class="nav-pills">
            <button class="nav-pill active" onclick="filterCategory('all')">Todas</button>
            <button class="nav-pill" onclick="filterCategory('breakfast')">Café da Manhã</button>
            <button class="nav-pill" onclick="filterCategory('lunch')">Almoços</button>
            <button class="nav-pill" onclick="filterCategory('dinner')">Jantares</button>
            <button class="nav-pill" onclick="filterCategory('snacks')">Lanches</button>
            <button class="nav-pill" onclick="filterCategory('desserts')">Doces</button>
        </nav>
'''

# Adicionar categorias (por enquanto só breakfast e lunch estão detalhados)
for cat_key, cat_data in recipes_all.items():
    html += f'''
        <div class="category-section" data-category="{cat_key}">
            <div class="category-header">
                <img src="{cat_data['image']}" alt="{cat_data['title']}" class="category-image">
                <div class="category-info">
                    <h2 class="category-title">{cat_data['title']}</h2>
                    <p class="category-description">{cat_data['description']}</p>
                </div>
            </div>
            <div class="recipe-grid">
'''
    
    for recipe in cat_data["recipes"]:
        html += generate_recipe_html(recipe)
    
    html += '''            </div>
        </div>
'''

# Fechar HTML
html += '''    </div>

    <button class="print-button" onclick="window.print()">🖨️ Gerar PDF</button>
    <button class="scroll-top" onclick="window.scrollTo({top: 0, behavior: 'smooth'})">↑</button>

    <script>
        function filterCategory(category) {
            const sections = document.querySelectorAll('.category-section');
            const buttons = document.querySelectorAll('.nav-pill');
            
            buttons.forEach(btn => btn.classList.remove('active'));
            event.target.classList.add('active');
            
            sections.forEach(section => {
                if (category === 'all' || section.dataset.category === category) {
                    section.style.display = 'block';
                } else {
                    section.style.display = 'none';
                }
            });
        }

        window.addEventListener('scroll', () => {
            const scrollTop = document.querySelector('.scroll-top');
            if (window.scrollY > 300) {
                scrollTop.classList.add('visible');
            } else {
                scrollTop.classList.remove('visible');
            }
        });
    </script>
</body>
</html>'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("✅ HTML MELHORADO gerado com receitas DETALHADAS!")
print("📊 Adicionado: Dificuldade, Calorias, Substituições, Armazenamento")
print("📁 Arquivo: index.html")
print("🌐 Abra no navegador para ver as melhorias!")
