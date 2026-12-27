# EconIndicators (Netlify : [eco-indicators.netlify.app](https://eco-indicators.netlify.app/))

Les pages HTML sont générées au moment du build dans `dist/` (non versionné) depuis `data/indicators.csv` via `build.py`.

## Déployer sur Netlify

Dans les paramètres du site Netlify (**Build & deploy → Build settings**) :
- **Base directory** : `sites/econ-indicators`
- Netlify détecte automatiquement `netlify.toml` (`command = "python3 build.py"`, `publish = "dist"`).

## Tester localement

```bash
python3 sites/econ-indicators/build.py
python3 -m http.server 8001 --directory sites/econ-indicators/dist
```
