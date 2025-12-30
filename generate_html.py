import json

# Dados das receitas organizados por categoria
recipes_data = {
    "breakfast": {
        "title": "🍳 CAFÉ DA MANHÃ",
        "subtitle": "Controle Glicêmico",
        "description": "Começar o dia sem pico glicêmico • Energia estável • Saciedade",
        "image": "images/breakfast.png",
        "recipes": [
            {"num": 1, "title": "Pão de Frigideira Low Carb", "servings": "1 unidade", "time": "10 min",
             "ingredients": ["1 ovo", "1 colher (sopa) de farinha de amêndoas", "1 colher (chá) de fermento químico", "1 pitada de sal"],
             "instructions": ["Misture todos os ingredientes até formar uma massa homogênea.", "Despeje em frigideira antiaderente untada.", "Cozinhe em fogo baixo por 3 a 4 minutos de cada lado."],
             "tip": "Excelente substituto do pão tradicional, sem elevar a glicose."},
            
            {"num": 2, "title": "Panqueca de Banana Low Carb", "servings": "2 unidades", "time": "10 min",
             "ingredients": ["1 banana pequena bem madura", "2 ovos", "Canela a gosto"],
             "instructions": ["Amasse a banana e misture com os ovos.", "Acrescente a canela.", "Grelhe em frigideira antiaderente em fogo baixo."],
             "tip": "Ideal consumir com proteína (ovo, pasta de amendoim) para evitar pico."},
            
            {"num": 3, "title": "Mingau de Chia com Coco", "servings": "1 porção", "time": "5 min + descanso",
             "ingredients": ["2 colheres (sopa) de chia", "200 ml de leite de coco sem açúcar", "Canela ou baunilha"],
             "instructions": ["Misture tudo em um recipiente.", "Leve à geladeira por no mínimo 2 horas.", "Mexa antes de consumir."],
             "tip": "Alta fibra → absorção lenta de carboidratos."},
            
            {"num": 4, "title": "Omelete Funcional Matinal", "servings": "1 porção", "time": "8 min",
             "ingredients": ["2 ovos", "1 colher (sopa) de cebola picada", "1 colher (sopa) de tomate", "Sal e ervas a gosto"],
             "instructions": ["Bata os ovos.", "Acrescente os legumes.", "Prepare em frigideira antiaderente."],
             "tip": "Combinação perfeita de proteína + gordura boa."},
            
            {"num": 5, "title": "Crepioca Low Carb Adaptada", "servings": "1 unidade", "time": "5 min",
             "ingredients": ["1 ovo", "1 colher (sopa) de farinha de coco", "Sal a gosto"],
             "instructions": ["Misture bem os ingredientes.", "Grelhe em frigideira untada, fogo baixo."],
             "tip": "Versão low carb da crepioca tradicional."},
            
            {"num": 6, "title": "Iogurte Funcional com Sementes", "servings": "1 porção", "time": "3 min",
             "ingredients": ["1 pote de iogurte natural sem açúcar", "1 colher (sopa) de chia ou linhaça", "Canela"],
             "instructions": ["Misture tudo e consuma imediatamente."],
             "tip": "Ajuda no controle do apetite ao longo da manhã."},
            
            {"num": 7, "title": "Muffin Salgado Low Carb", "servings": "2 unidades", "time": "20 min",
             "ingredients": ["2 ovos", "2 colheres (sopa) de farinha de amêndoas", "1 colher (chá) de fermento", "Sal e legumes picados"],
             "instructions": ["Misture todos os ingredientes.", "Despeje em forminhas.", "Asse a 180°C por 15 minutos."],
             "tip": "Ótimo para preparar com antecedência."},
            
            {"num": 8, "title": "Vitamina Verde Anti-Pico", "servings": "1 copo", "time": "5 min",
             "ingredients": ["200 ml de água ou leite vegetal", "1 punhado de folhas verdes (couve ou espinafre)", "½ maçã verde", "Gengibre a gosto"],
             "instructions": ["Bata tudo no liquidificador.", "Consuma sem coar."],
             "tip": "Sempre manter a fibra para reduzir impacto glicêmico."},
            
            {"num": 9, "title": "Bolinho de Coco Low Carb", "servings": "3 unidades", "time": "15 min",
             "ingredients": ["2 ovos", "2 colheres (sopa) de coco ralado sem açúcar", "1 colher (chá) de fermento"],
             "instructions": ["Misture tudo.", "Asse em forminhas por 12 minutos a 180°C."],
             "tip": "Perfeito para o lanche da manhã."},
            
            {"num": 10, "title": "Café Funcional com Gordura Boa", "servings": "1 xícara", "time": "3 min",
             "ingredients": ["Café sem açúcar", "1 colher (chá) de óleo de coco ou manteiga ghee"],
             "instructions": ["Bata o café quente com a gordura escolhida.", "Consuma logo após."],
             "tip": "Mais saciedade e menos compulsão por doce."}
        ]
    }
}

# Gerar HTML
html = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>50 Receitas Antiglicêmicas</title>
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

# Adicionar categoria breakfast
cat = recipes_data["breakfast"]
html += f'''
        <div class="category-section" data-category="breakfast">
            <div class="category-header">
                <img src="{cat['image']}" alt="{cat['title']}" class="category-image">
                <div class="category-info">
                    <h2 class="category-title">{cat['title']}</h2>
                    <p class="category-description">{cat['description']}</p>
                </div>
            </div>
            <div class="recipe-grid">
'''

for recipe in cat["recipes"]:
    html += f'''
                <div class="recipe-card">
                    <div class="recipe-number">{recipe['num']}</div>
                    <h3 class="recipe-title">{recipe['title']}</h3>
                    <div class="recipe-meta">
                        <span class="meta-badge">🍽️ {recipe['servings']}</span>
                        <span class="meta-badge">⏱️ {recipe['time']}</span>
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
    for inst in recipe["instructions"]:
        html += f'                            <li>{inst}</li>\n'
    
    html += f'''                        </ul>
                    </div>
                    <div class="recipe-tip">
                        <div class="tip-title">💡 Dica Glicêmica</div>
                        <div class="tip-content">{recipe['tip']}</div>
                    </div>
                </div>
'''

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

print("HTML gerado com sucesso!")
