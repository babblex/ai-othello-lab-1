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
def ALPHA_BETA_SEARCH(state): 
    # At the root we iterate possible moves to choose the best one 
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
    if CUTOFF_TEST(state, depth):
        return EVAL(state)
    v = -infinity
    for a in ACTIONS(state):
        v = max(v, MIN_VALUE(RESULT(state, a), alpha, beta, depth + 1))
        if v >= beta:
            return v # Beta-pruning
        alpha = max(alpha, v)
    return v

def MIN_VALUE(state, alpha, beta, depth):
    if CUTOFF_TEST(state, depth):
        return EVAL(state)
    v = infinity
    for a in ACTIONS(state):
        v = min(v, MAX_VALUE(RESULT(state, a), alpha, beta, depth + 1))
        if v <= alpha:
            return v # Alfa-pruning
        beta = min(beta, v)
    return v