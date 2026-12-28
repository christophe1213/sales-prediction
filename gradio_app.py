import gradio as gr
import spaces

from app.exemples import charger_exemple
from app.prevision import predire
from app.ressources import charger_ressources
from app.schemas import Requete
import json

charger_ressources()  # modele et tables de reference, une seule fois


@spaces.GPU  # exige par ZeroGPU
def prevoir(texte):
    try:
        requete = Requete.model_validate_json(texte)
        return predire(requete).model_dump(mode="json")
    except ValueError as e:  # JSON incorrect ou regle metier non respectee
        raise gr.Error(str(e))


demo = gr.Interface(
    fn=prevoir,
    inputs=gr.Textbox(label="Requete (JSON)", lines=20,
                      value=json.dumps(charger_exemple(), indent=2)),
    outputs=gr.JSON(label="Prevision"),
    title="Prediction de ventes (Favorita)",
)

demo.launch()
