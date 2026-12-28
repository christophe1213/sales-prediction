import json

import gradio as gr
import spaces

from app.exemples import charger_exemple
from app.prevision import predire
from app.ressources import ETAT, charger_ressources
from app.schemas import Requete

charger_ressources()  # modele et tables de reference, une seule fois
exemple = charger_exemple()
familles = list(ETAT["categories"]["family"])


@spaces.GPU  # exige par ZeroGPU
def prevoir(store_nbr, family, date_debut, nb_jours, promotions, historique):
    try:
        # promotions : "63, 26, 32" ; champ vide = pas de promotions
        promos = [float(p) for p in promotions.split(",")] if promotions.strip() else None
        requete = Requete(
            store_nbr=store_nbr,
            family=family,
            date_debut=date_debut.strip(),
            nb_jours=nb_jours,
            promotions=promos,
            historique=json.loads(historique),
        )
        return predire(requete).model_dump(mode="json")
    except (ValueError, TypeError) as e:  # saisie incorrecte ou regle non respectee
        raise gr.Error(str(e))


demo = gr.Interface(
    fn=prevoir,
    inputs=[
        gr.Number(label="Magasin", value=exemple["store_nbr"], precision=0),
        gr.Dropdown(label="Famille de produits", choices=familles,
                    value=exemple["family"]),
        gr.Textbox(label="Date de debut (AAAA-MM-JJ)", value=exemple["date_debut"]),
        gr.Number(label="Nombre de jours", value=exemple["nb_jours"], precision=0),
        gr.Textbox(label="Promotions (separees par des virgules)",
                   value=", ".join(f"{p:g}" for p in exemple.get("promotions") or [])),
        gr.Code(label="Historique des ventes (JSON)", language="json", lines=12,
                max_lines=20, value=json.dumps(exemple["historique"], indent=2)),
    ],
    outputs=gr.JSON(label="Prevision"),
    title="Prediction de ventes (Favorita)",
    api_name="predict",
)

demo.launch()