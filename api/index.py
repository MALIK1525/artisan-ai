from __future__ import annotations
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
app = FastAPI(title="ARTISAN AI", description="Evidence-grounded historical art simulation")
app.mount("/assets", StaticFiles(directory=WEB), name="assets")

ARTISTS = [
 {"id":"vangogh","name":"Vincent van Gogh","years":"1853-1890","movement":"Post-Impressionism",
  "summary":"Dutch painter known for expressive colour and visible, directional brushwork.",
  "source":"https://www.vangoghmuseum.nl/en"},
 {"id":"vermeer","name":"Johannes Vermeer","years":"1632-1675","movement":"Dutch Golden Age",
  "summary":"Delft painter noted for interiors, daylight and meticulous handling of light.",
  "source":"https://www.mauritshuis.nl/en"},
 {"id":"hokusai","name":"Katsushika Hokusai","years":"1760-1849","movement":"Ukiyo-e",
  "summary":"Japanese artist and printmaker known for The Great Wave off Kanagawa.",
  "source":"https://www.metmuseum.org/art/collection"},
]
TECHNIQUES = {
 "vangogh":[{"step":1,"name":"Ground","detail":"Prepare a sized canvas with a light ground."},
            {"step":2,"name":"Underpainting","detail":"Block large colour relationships, not detail."},
            {"step":3,"name":"Impasto strokes","detail":"Apply short, directional strokes with a loaded brush."},
            {"step":4,"name":"Accents","detail":"Add lighter notes last, preserving stroke direction."}],
 "vermeer":[{"step":1,"name":"Panel ground","detail":"Smooth pale ground on a prepared panel."},
            {"step":2,"name":"Dead colour","detail":"Establish values before final colour."},
            {"step":3,"name":"Glazes","detail":"Build translucent layers to model light."},
            {"step":4,"name":"Pointille highlights","detail":"Small dots of high light on surfaces."}],
 "hokusai":[{"step":1,"name":"Drawing","detail":"Fine linear underdrawing on paper."},
            {"step":2,"name":"Key block","detail":"Carve the main outlines into a wood block."},
            {"step":3,"name":"Colour blocks","detail":"Register separate blocks for flat colour areas."},
            {"step":4,"name":"Impression","detail":"Print in order, allowing each layer to dry."}],
}
PIGMENTS = [
 {"name":"Ultramarine","composition":"Sodium aluminosilicate with sulphur","note":"Historic lapis-derived blue; modern synthetic equivalent."},
 {"name":"Lead white","composition":"Basic lead carbonate","note":"Opaque white, historically common in oil grounds."},
 {"name":"Vermilion","composition":"Mercury sulphide","note":"Brilliant red; toxic, handling requires care."},
 {"name":"Yellow ochre","composition":"Iron oxide hydrate","note":"Stable earth pigment used across traditions."},
]
class SimulateRequest(BaseModel):
    artist: str
    strokes: int = 24

@app.get("/")
def home():
    return FileResponse(WEB / "index.html")

@app.get("/api/artists")
def artists():
    return ARTISTS

@app.get("/api/techniques/{artist_id}")
def techniques(artist_id: str):
    if artist_id not in TECHNIQUES:
        raise HTTPException(404, "Unknown artist")
    return TECHNIQUES[artist_id]

@app.get("/api/pigments")
def pigments():
    return PIGMENTS

@app.get("/api/evidence")
def evidence():
    return [{"claim":"Brushwork and materials are documented in museum collection notes.",
             "evidence_class":"DOCUMENTED_FACT","source":"Museum collection catalogues (see artist sources)"},
            {"claim":"The stroke animation is a simulation, not a reconstruction of a specific work.",
             "evidence_class":"AI_ESTIMATE","source":None}]

@app.post("/api/simulate")
def simulate(req: SimulateRequest):
    if req.artist not in TECHNIQUES:
        raise HTTPException(404, "Unknown artist")
    n = max(1, min(req.strokes, 200))
    plan=[]
    for i in range(n):
        phase = i % max(1,len(TECHNIQUES[req.artist]))
        plan.append({"i":i,"x":(i*37)%360+20,"y":(i*61)%260+20,
                     "angle":(i*29+phase*17)%360,"phase":phase})
    return {"artist":req.artist,"label":"AI_ESTIMATE - simulated brush motion, not a historical reconstruction","strokes":plan}
