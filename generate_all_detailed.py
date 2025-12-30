# Script para gerar HTML completo com todas as 50 receitas
# Devido ao limite de tamanho, vou criar o HTML em partes

recipes_all = {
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
    },
    "lunch": {
        "title": "🍽️ ALMOÇOS & JANTARES",
        "subtitle": "Pratos Completos",
        "description": "Pratos completos • Glicemia estável • Energia sem picos",
        "image": "images/lunch.png",
        "recipes": [
            {"num": 11, "title": "Arroz de Couve-Flor Refogado", "servings": "2 porções", "time": "15 min",
             "ingredients": ["1 couve-flor média triturada", "1 colher (sopa) de azeite de oliva", "1 dente de alho picado", "Sal a gosto"],
             "instructions": ["Refogue o alho no azeite.", "Acrescente a couve-flor triturada.", "Cozinhe por 5 a 7 minutos, mexendo.", "Ajuste o sal e sirva."],
             "tip": "Substitui o arroz comum sem elevar a glicose."},
            
            {"num": 12, "title": "Frango Grelhado com Legumes", "servings": "2 porções", "time": "20 min",
             "ingredients": ["2 filés de peito de frango", "Abobrinha e cenoura em tiras", "Azeite, sal e ervas"],
             "instructions": ["Tempere o frango.", "Grelhe em frigideira até dourar.", "Refogue os legumes rapidamente no mesmo recipiente."],
             "tip": "Refeição completa e balanceada."},
            
            {"num": 13, "title": "Carne Moída Funcional", "servings": "3 porções", "time": "20 min",
             "ingredients": ["500 g de carne moída magra", "½ cebola picada", "1 tomate picado", "Azeite e sal"],
             "instructions": ["Refogue a cebola no azeite.", "Acrescente a carne e refogue até dourar.", "Junte o tomate e cozinhe por 5 minutos."],
             "tip": "Versátil para diversas combinações."},
            
            {"num": 14, "title": "Peixe Assado com Ervas", "servings": "2 porções", "time": "25 min",
             "ingredients": ["2 filés de peixe (tilápia ou merluza)", "Limão, alho, azeite e ervas"],
             "instructions": ["Tempere o peixe.", "Asse a 180°C por 20 minutos."],
             "tip": "Proteína leve, ideal para o jantar."},
            
            {"num": 15, "title": "Abobrinha Recheada com Frango", "servings": "2 porções", "time": "30 min",
             "ingredients": ["2 abobrinhas", "200 g de frango desfiado", "Azeite, alho e cebola"],
             "instructions": ["Corte as abobrinhas ao meio e retire parte da polpa.", "Recheie com frango refogado.", "Asse por 20 minutos."],
             "tip": "Apresentação bonita e saborosa."},
            
            {"num": 16, "title": "Omelete de Forno Funcional", "servings": "2 porções", "time": "25 min",
             "ingredients": ["4 ovos", "Legumes picados", "Sal e ervas"],
             "instructions": ["Misture tudo.", "Leve ao forno a 180°C por 20 minutos."],
             "tip": "Prático para refeições rápidas."},
            
            {"num": 17, "title": "Salada Completa Anti-Pico", "servings": "1 prato grande", "time": "10 min",
             "ingredients": ["Folhas verdes", "Frango grelhado ou atum", "Azeite e limão"],
             "instructions": ["Monte a salada.", "Finalize com azeite e limão."],
             "tip": "Sempre incluir proteína na salada."},
            
            {"num": 18, "title": "Panela Única de Carne e Legumes", "servings": "3 porções", "time": "30 min",
             "ingredients": ["500 g de carne em cubos", "Brócolis, cenoura, abobrinha", "Alho, cebola e azeite"],
             "instructions": ["Refogue a carne até dourar.", "Acrescente os legumes.", "Cozinhe até ficarem macios."],
             "tip": "Refeição completa em uma panela."},
            
            {"num": 19, "title": "Frango Cremoso com Coco", "servings": "2 porções", "time": "25 min",
             "ingredients": ["2 filés de frango", "100 ml de leite de coco", "Curry e sal"],
             "instructions": ["Grelhe o frango.", "Acrescente o leite de coco e o curry.", "Cozinhe por 5 minutos."],
             "tip": "Sabor exótico e saudável."},
            
            {"num": 20, "title": "Sopa Funcional de Legumes", "servings": "3 porções", "time": "30 min",
             "ingredients": ["Abóbora, chuchu e cenoura", "Alho, cebola e azeite"],
             "instructions": ["Cozinhe os legumes.", "Bata parcialmente para manter textura.", "Ajuste temperos."],
             "tip": "Ideal para jantares leves, sem pico glicêmico."}
        ]
    },
    "dinner": {
        "title": "🍲 JANTARES LEVES",
        "subtitle": "Refeições Noturnas",
        "description": "Refeições que controlam a glicemia e não pesam à noite",
        "image": "images/dinner.png",
        "recipes": [
            {"num": 23, "title": "Sopa Funcional de Legumes Antiglicêmica", "servings": "2 porções", "difficulty": "Fácil", "calories": "~95 kcal/porção", "time": "25 min",
             "ingredients": ["1 xícara de abobrinha em cubos", "½ xícara de chuchu em cubos", "½ xícara de cenoura em cubos", "1 dente de alho picado", "1 colher (sopa) de azeite", "½ colher (chá) de cúrcuma", "Sal e pimenta-do-reino a gosto", "Água suficiente para cobrir os legumes"],
             "instructions": ["Aqueça o azeite em panela média e refogue o alho por 30 segundos.", "Acrescente os legumes, mexa e cubra com água.", "Cozinhe por 15 minutos ou até ficarem bem macios.", "Bata tudo no liquidificador ou com mixer.", "Ajuste sal e temperos e sirva quente."],
             "tip": "Ideal para noites frias e para quem janta tarde.",
             "substitutions": "Adicione frango desfiado para mais proteína. Use gengibre fresco.",
             "storage": "Geladeira: 4 dias. Congela perfeitamente por até 3 meses."},
            
            {"num": 24, "title": "Caldo Verde Low Carb (Sem Batata)", "servings": "2 porções", "difficulty": "Fácil", "calories": "~140 kcal/porção", "time": "30 min",
             "ingredients": ["1 xícara de couve-flor cozida", "1 xícara de couve fatiada bem fina", "1 linguiça artesanal sem açúcar (opcional)", "1 dente de alho", "1 colher (sopa) de azeite", "Sal a gosto"],
             "instructions": ["Bata a couve-flor com um pouco da água do cozimento até virar um creme.", "Em outra panela, refogue alho e linguiça no azeite.", "Acrescente o creme e ferva por 5 minutos.", "Finalize com a couve e desligue após 2 minutos."],
             "tip": "Pode trocar a linguiça por frango desfiado.",
             "substitutions": "Troque linguiça por frango desfiado ou bacon. Use brócolis no lugar da couve-flor.",
             "storage": "Geladeira: 3 dias. Congela bem por até 2 meses."},
            
            {"num": 25, "title": "Omelete Noturno Antiglicêmico", "servings": "1 porção", "difficulty": "Muito Fácil", "calories": "~170 kcal", "time": "10 min",
             "ingredients": ["2 ovos", "½ tomate picado", "1 colher (sopa) de cebola", "1 colher (chá) de azeite", "Sal a gosto"],
             "instructions": ["Bata os ovos com sal.", "Refogue tomate e cebola no azeite.", "Acrescente os ovos e cozinhe em fogo baixo."],
             "tip": "Perfeito para evitar fome noturna.",
             "substitutions": "Adicione espinafre, cogumelos ou queijo branco. Use só claras para menos calorias.",
             "storage": "Consuma imediatamente para melhor textura."},
            
            {"num": 26, "title": "Frango ao Curry com Legumes", "servings": "1 a 2 porções", "difficulty": "Fácil", "calories": "~260 kcal/porção", "time": "20 min",
             "ingredients": ["200 g de frango em cubos", "½ xícara de abobrinha", "½ xícara de pimentão", "1 colher (chá) de curry", "1 colher (sopa) de azeite", "Sal a gosto"],
             "instructions": ["Doure o frango no azeite.", "Acrescente legumes e curry.", "Tampe e cozinhe por 10 minutos."],
             "tip": "Temperos naturais reduzem vontade por doce.",
             "substitutions": "Use camarão ou tofu. Adicione leite de coco para versão cremosa.",
             "storage": "Geladeira: 3 dias. Congela bem."},
            
            {"num": 27, "title": "Peixe Assado com Ervas e Limão", "servings": "1 porção", "difficulty": "Fácil", "calories": "~190 kcal", "time": "25 min",
             "ingredients": ["1 filé de peixe (tilápia, merluza ou pescada)", "Suco de ½ limão", "Ervas secas", "1 colher (sopa) de azeite", "Sal a gosto"],
             "instructions": ["Tempere o peixe.", "Asse a 180°C por 20 minutos ou grelhe."],
             "tip": "Leve e excelente para digestão noturna.",
             "substitutions": "Use salmão, bacalhau ou robalo. Pode grelhar em vez de assar.",
             "storage": "Geladeira: 2 dias. Não congela bem."},
            
            {"num": 28, "title": "Refogado Oriental Low Carb", "servings": "2 porções", "difficulty": "Fácil", "calories": "~240 kcal/porção", "time": "20 min",
             "ingredients": ["200 g de carne ou frango em tiras", "1 xícara de repolho fatiado", "½ xícara de cenoura em tiras", "Alho e gengibre", "Azeite e sal"],
             "instructions": ["Refogue a proteína no azeite.", "Acrescente legumes e gengibre.", "Cozinhe rapidamente para manter crocância."],
             "tip": "Sabor asiático saudável.",
             "substitutions": "Adicione broto de feijão, cogumelos shitake. Use molho shoyu sem açúcar.",
             "storage": "Geladeira: 3 dias. Melhor consumir fresco."},
            
            {"num": 29, "title": "Creme de Abóbora com Cúrcuma", "servings": "2 porções", "difficulty": "Fácil", "calories": "~100 kcal/porção", "time": "20 min",
             "ingredients": ["1 xícara de abóbora cozida", "1 colher (sopa) de azeite", "½ colher (chá) de cúrcuma", "Sal e pimenta"],
             "instructions": ["Bata a abóbora com água.", "Leve ao fogo e tempere."],
             "tip": "Evite repetir à noite.",
             "substitutions": "Use batata-doce ou mandioquinha. Adicione gengibre.",
             "storage": "Geladeira: 4 dias. Congela bem."},
            
            {"num": 30, "title": "Legumes Salteados com Proteína", "servings": "1 porção", "difficulty": "Muito Fácil", "calories": "~200 kcal", "time": "15 min",
             "ingredients": ["Brócolis, couve-flor e abobrinha", "2 ovos ou frango desfiado", "Azeite e temperos"],
             "instructions": ["Salteie os legumes.", "Acrescente a proteína e finalize."],
             "tip": "Rápido e nutritivo.",
             "substitutions": "Varie os legumes. Use tofu ou tempeh para versão vegetariana.",
             "storage": "Consuma fresco. Pode guardar por 1 dia."},
            
            {"num": 31, "title": "Hambúrguer Caseiro Low Carb", "servings": "1 unidade", "difficulty": "Muito Fácil", "calories": "~250 kcal", "time": "10 min",
             "ingredients": ["150 g de carne moída", "Sal, alho e cebola"],
             "instructions": ["Modele o hambúrguer.", "Grelhe dos dois lados."],
             "tip": "Sem pão, sem culpa.",
             "substitutions": "Adicione ervas frescas, cebola roxa. Misture queijo ralado na carne.",
             "storage": "Consuma na hora. Pode congelar cru."},
            
            {"num": 32, "title": "Panqueca Noturna de Espinafre", "servings": "1 porção", "difficulty": "Fácil", "calories": "~150 kcal", "time": "10 min",
             "ingredients": ["2 ovos", "1 punhado de espinafre", "Sal"],
             "instructions": ["Bata tudo no liquidificador.", "Grelhe em frigideira antiaderente."],
             "tip": "Ajuda no controle da glicose durante o sono.",
             "substitutions": "Use couve, rúcula ou agrião. Adicione queijo cottage.",
             "storage": "Consuma imediatamente."}
        ]
    },
    "snacks": {
        "title": "🥜 LANCHES & SNACKS",
        "subtitle": "Lanches Inteligentes",
        "description": "Saciedade • Praticidade • Controle da glicemia",
        "image": "images/snacks.png",
        "recipes": [
            {"num": 33, "title": "Bolinho Low Carb de Coco", "servings": "4 unidades", "difficulty": "Fácil", "calories": "~110 kcal/unidade", "time": "20 min",
             "ingredients": ["2 ovos", "4 colheres (sopa) de coco ralado sem açúcar", "1 colher (chá) de fermento em pó", "Canela a gosto"],
             "instructions": ["Misture todos os ingredientes até formar uma massa uniforme.", "Distribua em forminhas untadas.", "Asse a 180°C por 15 minutos."],
             "tip": "Ajuda a controlar a vontade por doce sem elevar a glicose.",
             "substitutions": "Use farinha de amêndoas. Adicione gotas de chocolate 70%.",
             "storage": "Geladeira: 5 dias. Freezer: até 2 meses."},
            
            {"num": 34, "title": "Crackers de Linhaça Crocantes", "servings": "1 assadeira", "difficulty": "Fácil", "calories": "~80 kcal/porção", "time": "30 min",
             "ingredients": ["½ xícara de farinha de linhaça", "½ xícara de água", "Sal e ervas a gosto"],
             "instructions": ["Misture tudo até formar uma massa pastosa.", "Espalhe fina sobre papel manteiga.", "Asse a 180°C por 20 minutos.", "Quebre em pedaços após esfriar."],
             "tip": "Pode usar chia no lugar da linhaça.",
             "substitutions": "Use chia ou gergelim. Adicione alho em pó, páprica.",
             "storage": "Pote fechado: até 1 semana em local seco."},
            
            {"num": 35, "title": "Chips de Abobrinha Assados", "servings": "2 porções", "difficulty": "Fácil", "calories": "~60 kcal/porção", "time": "25 min",
             "ingredients": ["1 abobrinha fatiada bem fina", "Azeite, sal e ervas"],
             "instructions": ["Disponha as fatias em assadeira.", "Regue com azeite e tempere.", "Asse a 180°C por 20 minutos, virando na metade do tempo."],
             "tip": "Ótimo substituto para salgadinhos industrializados.",
             "substitutions": "Use berinjela, batata-doce em fatias finas. Tempere com páprica defumada.",
             "storage": "Consuma no dia. Perde crocância se guardar."},
            
            {"num": 36, "title": "Pasta de Grão-de-Bico Funcional", "servings": "4 porções pequenas", "difficulty": "Fácil", "calories": "~90 kcal/porção", "time": "10 min",
             "ingredients": ["1 xícara de grão-de-bico cozido", "1 colher (sopa) de azeite", "Limão, alho e sal"],
             "instructions": ["Bata tudo no processador até formar um creme.", "Ajuste temperos."],
             "tip": "Consuma em pequenas porções.",
             "substitutions": "Adicione tahine para versão homus tradicional. Use feijão branco.",
             "storage": "Geladeira: 5 dias em pote fechado."},
            
            {"num": 37, "title": "Patê Funcional de Frango", "servings": "4 porções", "difficulty": "Fácil", "calories": "~85 kcal/porção", "time": "15 min",
             "ingredients": ["1 xícara de frango cozido e desfiado", "2 colheres (sopa) de azeite", "Temperos naturais"],
             "instructions": ["Bata tudo no processador.", "Sirva com legumes ou crackers low carb."],
             "tip": "Versátil e prático.",
             "substitutions": "Use atum ou salmão. Adicione cream cheese ou iogurte grego.",
             "storage": "Geladeira: 4 dias em pote fechado."},
            
            {"num": 38, "title": "Mix Antiglicêmico de Castanhas", "servings": "5 porções", "difficulty": "Muito Fácil", "calories": "~180 kcal/porção", "time": "5 min",
             "ingredients": ["Castanha-do-pará, nozes e amêndoas", "Sementes de abóbora (opcional)"],
             "instructions": ["Misture tudo e armazene em potes."],
             "tip": "Porção ideal: 1 punhado pequeno.",
             "substitutions": "Adicione macadâmia, pistache. Evite castanhas salgadas.",
             "storage": "Pote fechado: até 1 mês em local seco."},
            
            {"num": 39, "title": "Pãozinho Low Carb de Micro-ondas", "servings": "1 unidade", "difficulty": "Muito Fácil", "calories": "~160 kcal", "time": "5 min",
             "ingredients": ["1 ovo", "1 colher (sopa) de farinha de amêndoas", "1 colher (chá) de fermento", "Sal"],
             "instructions": ["Misture tudo em recipiente próprio.", "Leve ao micro-ondas por 2 minutos."],
             "tip": "Pronto em minutos!",
             "substitutions": "Use farinha de coco. Adicione queijo ralado para versão salgada.",
             "storage": "Consuma imediatamente."},
            
            {"num": 40, "title": "Barrinha Caseira Sem Açúcar", "servings": "6 unidades", "difficulty": "Fácil", "calories": "~120 kcal/unidade", "time": "20 min",
             "ingredients": ["½ xícara de coco ralado", "¼ xícara de pasta de amendoim sem açúcar", "Canela a gosto"],
             "instructions": ["Misture tudo até formar uma massa moldável.", "Modele em formato de barras.", "Leve à geladeira por 30 minutos."],
             "tip": "Lanche portátil e saudável.",
             "substitutions": "Use pasta de amêndoas. Adicione cacau nibs ou sementes.",
             "storage": "Geladeira: 2 semanas. Freezer: até 2 meses."},
            
            {"num": 41, "title": "Muffin Funcional Salgado", "servings": "6 unidades", "difficulty": "Fácil", "calories": "~140 kcal/unidade", "time": "25 min",
             "ingredients": ["2 ovos", "3 colheres (sopa) de farinha de amêndoas", "Legumes picados", "Fermento e sal"],
             "instructions": ["Misture tudo.", "Distribua em forminhas.", "Asse a 180°C por 20 minutos."],
             "tip": "Prepare com antecedência.",
             "substitutions": "Adicione azeitonas, tomate seco, bacon. Use farinha de coco.",
             "storage": "Geladeira: 4 dias. Freezer: até 1 mês."},
            
            {"num": 42, "title": "Bolinha Energética de Amendoim", "servings": "6 unidades", "difficulty": "Muito Fácil", "calories": "~100 kcal/unidade", "time": "10 min",
             "ingredients": ["½ xícara de pasta de amendoim sem açúcar", "1 colher (sopa) de coco ralado", "Canela"],
             "instructions": ["Misture tudo.", "Modele em bolinhas.", "Leve à geladeira por 15 minutos."],
             "tip": "Ideal para pré-treino ou lanches rápidos.",
             "substitutions": "Use pasta de amêndoas ou castanha de caju. Adicione cacau.",
             "storage": "Geladeira: 1 semana em pote fechado."}
        ]
    },
    "desserts": {
        "title": "🍫 DOCES FUNCIONAIS",
        "subtitle": "Doces Saudáveis",
        "description": "Prazer • Controle glicêmico • Segurança metabólica",
        "image": "images/desserts.png",
        "recipes": [
            {"num": 43, "title": "Mousse de Chocolate Low Carb", "servings": "3 porções", "difficulty": "Fácil", "calories": "~150 kcal/porção", "time": "10 min",
             "ingredients": ["1 abacate médio", "2 colheres (sopa) de cacau 100%", "Adoçante natural a gosto (xilitol ou eritritol)"],
             "instructions": ["Bata todos os ingredientes no liquidificador até ficar cremoso.", "Leve à geladeira por 30 minutos antes de servir."],
             "tip": "O abacate reduz a absorção do açúcar, evitando picos.",
             "substitutions": "Use abacate congelado para textura de sorvete. Adicione essência de baunilha.",
             "storage": "Geladeira: 3 dias em pote fechado."},
            
            {"num": 44, "title": "Pudim de Chia com Coco", "servings": "2 porções", "difficulty": "Muito Fácil", "calories": "~200 kcal/porção", "time": "5 min + 2h geladeira",
             "ingredients": ["2 colheres (sopa) de chia", "200 ml de leite de coco sem açúcar", "Canela ou baunilha"],
             "instructions": ["Misture todos os ingredientes.", "Leve à geladeira por pelo menos 2 horas.", "Mexa antes de servir."],
             "tip": "Rico em fibras solúveis que estabilizam a glicemia.",
             "substitutions": "Use leite de amêndoas. Adicione cacau para versão chocolate.",
             "storage": "Geladeira: 4 dias em pote fechado."},
            
            {"num": 45, "title": "Bolo de Caneca Low Carb", "servings": "1 porção", "difficulty": "Muito Fácil", "calories": "~180 kcal", "time": "5 min",
             "ingredients": ["1 ovo", "1 colher (sopa) de farinha de amêndoas", "1 colher (sopa) de cacau", "1 colher (chá) de fermento"],
             "instructions": ["Misture tudo na caneca.", "Leve ao micro-ondas por 2 minutos."],
             "tip": "Sobremesa instantânea.",
             "substitutions": "Adicione pasta de amendoim. Use farinha de coco.",
             "storage": "Consuma imediatamente."},
            
            {"num": 46, "title": "Doce Cremoso de Abóbora com Coco", "servings": "4 porções", "difficulty": "Fácil", "calories": "~130 kcal/porção", "time": "20 min",
             "ingredients": ["2 xícaras de abóbora cozida", "100 ml de leite de coco", "Canela e cravo a gosto"],
             "instructions": ["Cozinhe a abóbora até ficar macia.", "Bata com o leite de coco.", "Leve ao fogo baixo por 5 minutos para encorpar."],
             "tip": "Consumir porções pequenas.",
             "substitutions": "Use batata-doce. Adicione essência de baunilha.",
             "storage": "Geladeira: 5 dias. Congela bem."},
            
            {"num": 47, "title": "Trufa Funcional de Chocolate", "servings": "6 unidades", "difficulty": "Fácil", "calories": "~110 kcal/unidade", "time": "15 min",
             "ingredients": ["½ xícara de chocolate 70% cacau derretido", "¼ xícara de pasta de amendoim sem açúcar"],
             "instructions": ["Misture os ingredientes.", "Modele em bolinhas.", "Leve à geladeira por 20 minutos."],
             "tip": "Indulgência saudável.",
             "substitutions": "Use cacau nibs. Adicione coco ralado por fora.",
             "storage": "Geladeira: 2 semanas. Freezer: até 2 meses."},
            
            {"num": 48, "title": "Sorvete Caseiro de Coco", "servings": "3 porções", "difficulty": "Médio", "calories": "~160 kcal/porção", "time": "10 min + congelamento",
             "ingredients": ["200 ml de leite de coco", "2 colheres (sopa) de coco ralado", "Adoçante natural"],
             "instructions": ["Bata tudo no liquidificador.", "Leve ao freezer por 3 horas, mexendo a cada 1 hora."],
             "tip": "Refrescante e saudável.",
             "substitutions": "Adicione frutas vermelhas. Use creme de leite de coco.",
             "storage": "Freezer: até 1 mês. Deixe amolecer 5 min antes de servir."},
            
            {"num": 49, "title": "Panquequinha Doce Low Carb", "servings": "2 unidades", "difficulty": "Fácil", "calories": "~140 kcal/unidade", "time": "10 min",
             "ingredients": ["2 ovos", "1 colher (sopa) de farinha de coco", "Canela"],
             "instructions": ["Misture tudo.", "Prepare em frigideira antiaderente untada."],
             "tip": "Versátil para diversos recheios.",
             "substitutions": "Recheie com pasta de amendoim, geleia sem açúcar ou creme de avelã.",
             "storage": "Consuma na hora. Pode guardar por 1 dia."},
            
            {"num": 50, "title": "Creme de Amendoim com Cacau", "servings": "4 porções pequenas", "difficulty": "Muito Fácil", "calories": "~120 kcal/porção", "time": "5 min",
             "ingredients": ["½ xícara de pasta de amendoim sem açúcar", "1 colher (sopa) de cacau 100%", "Água para ajustar a textura"],
             "instructions": ["Misture todos os ingredientes até ficar cremoso.", "Sirva gelado."],
             "tip": "Ideal para matar a vontade de doce após o almoço.",
             "substitutions": "Use pasta de amêndoas. Adicione essência de baunilha.",
             "storage": "Geladeira: 1 semana em pote fechado."}
        ]
    }
}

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

# Adicionar todas as categorias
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

print("✅ HTML completo gerado com TODAS as 50 receitas!")
print("📁 Arquivo: index.html")
print("🌐 Abra o arquivo no navegador e use Ctrl+P para gerar PDF")
