"""Download raster reference images on a network-enabled runner; no SVG fallback."""
import argparse, hashlib, io, json, pathlib, urllib.request
from PIL import Image, ImageOps

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--manifest", required=True)
    p.add_argument("--out", default="editorial/raster-cache")
    args=p.parse_args()
    out=pathlib.Path(args.out); out.mkdir(parents=True, exist_ok=True)
    records=[]
    for item in json.loads(pathlib.Path(args.manifest).read_text()):
        name=item["name"]
        if not name.replace("-","").replace("_","").isalnum(): raise ValueError("Invalid name")
        if not item["url"].startswith("https://"): raise ValueError("HTTPS required")
        try:
            req=urllib.request.Request(item["url"],headers={"User-Agent":"Tamesis editorial reference fetch/1.0"})
            with urllib.request.urlopen(req,timeout=30) as response:
                raw=response.read(15_000_001)
            if len(raw)>15_000_000: raise ValueError("Image too large")
            with Image.open(io.BytesIO(raw)) as im:
                if im.format not in {"JPEG","PNG","WEBP"}: raise ValueError("Not a supported raster")
                im.load()
                im=ImageOps.exif_transpose(im).convert("RGB")
                im.thumbnail((1600,1600))
                target=out/(name+".jpg")
                # Re-encode without EXIF; keep source and credit in manifest.
                im.save(target,quality=92,optimize=True)
            records.append({**item,"file":target.name,"sha256":hashlib.sha256(target.read_bytes()).hexdigest(),"original_sha256":hashlib.sha256(raw).hexdigest()})
        except Exception as exc:
            print(f"FAILED {name}: {exc}", flush=True)
            continue
    if not records: raise RuntimeError("No raster images downloaded")
    (out/"provenance.json").write_text(json.dumps(records,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
