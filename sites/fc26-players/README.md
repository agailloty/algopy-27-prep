# FC26 Scouting (Netlify : [fc26players.netlify.app](https://fc26players.netlify.app/))

Les pages HTML sont générées au moment du build dans `dist/` (non versionné) depuis `data/fc26_top500.csv` via `build.py`.

## Déployer sur Netlify

Dans les paramètres du site Netlify (**Build & deploy → Build settings**) :
- **Base directory** : `sites/fc26-players`
- Netlify détecte automatiquement `netlify.toml` (`command = "python3 build.py"`, `publish = "dist"`).

## Tester localement

```bash
python3 sites/fc26-players/build.py
python3 -m http.server 8002 --directory sites/fc26-players/dist
```
