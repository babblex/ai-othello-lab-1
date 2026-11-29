# ai-othello-lab-1

Förstå vad filerna ska göra
Fil                    	Ansvar
app.py	                Flask-server som kopplar webbsidan till Python
game.py	                4×4-bräde, spelregler och drag
ai.py	                Minimax, Alpha-Beta och heuristik
index.html          	Webbsidans innehåll och spelbräde
style.css	            Färger, layout och utseende
script.js	            Hantera klick och kommunikation med Flask

Pseudo code for alpha beta pruning:
def ALPHA\_BETA\_SEARCH(state): 
    # Vid roten itererar vi över möjliga drag för att välja det bästa 
    v = -infinity 
    best_action = None
    alpha = -infinity 
    beta = infinity 
    
    for a in ACTIONS(state):
        val = MIN_VALUE(RESULT(state, a), alpha, beta, depth=1)
       if val > v:
        v = val 
        best_action = a
       alpha = max(alpha, v)
    return best_action

def MAX_VALUE(state, alpha, beta, depth):