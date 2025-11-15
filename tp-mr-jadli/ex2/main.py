import template_engine

def run_render():
    template = 'template_exp.txt'
    output = 'salutation.txt'
    
    contexte = {
        "username": "Alex",
        "date": "15 Novembre 2025"
        # "team_name" est manquant intentionnellement
    }
    
    template_engine.render_template(template, output, contexte)

if __name__ == "__main__":
    run_render()