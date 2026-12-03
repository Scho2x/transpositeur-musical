# Transpositeur

Outil de mix en un seul fichier HTML : change la tonalité d'un morceau sans toucher au tempo, et vérifie si deux morceaux s'enchaînent. Fonctionne hors ligne sur Mac et PC (Chrome, Edge, Safari, Firefox). Aucun fichier n'est envoyé sur internet.

## Utilisation

Télécharge `index.html` et ouvre-le en double-cliquant dessus.

- **Entrée :** .wav ou .mp3 (glisser-déposer ou clic).
- **Transposition par tonalité :** tonalité d'origine (détectée automatiquement) et tonalité visée, notation Camelot ; sens le plus court, vers le haut ou vers le bas.
- **Transposition manuelle :** −12 à +12 demi-tons, réglage fin en cents.
- **Octave :** −2 à +2, en plus de la transposition.
- **Écoute A/B :** original et transposé, au même endroit du morceau.
- **Export :** WAV 16 ou 24 bits, MP3 192, 256 ou 320 kbit/s, avec protection contre la saturation.
- **Compatibilité :** morceau 1 et morceau 2, tonalité et BPM détectés, verdict (compatible, adaptable, incompatible), transposition et réglage de tempo conseillés.

- **Préparation FL Studio :** tu indiques la tonalité et le tempo du projet (ou tu les détectes depuis un morceau), puis tu déposes des samples ou un dossier entier. Le tableau donne pour chaque fichier la tonalité, le BPM, la valeur à régler dans le pitch du clip FL (en demi-tons), l'écart de tempo et un verdict. Tu peux exporter le tableau en .csv et récupérer en .zip des copies renommées avec tonalité et BPM (`loop_Am_124bpm.wav`). FL Studio fait ensuite la transposition lui-même, sans perte et sans rien figer.

## Limites

- La détection de tonalité et de BPM est une estimation. Elle peut se tromper sur des morceaux très percussifs ou qui modulent, et le BPM peut sortir doublé ou divisé par deux. Vérifie à l'oreille.
- Au-delà de ±3 ou 4 demi-tons, et surtout en changeant d'octave, le timbre change nettement.
- Un morceau de 5 minutes en stéréo demande environ 15 secondes de calcul.

## Technique

- Transposition : vocodeur de phase (FFT 4096, verrouillage de phase sur les pics) puis rééchantillonnage, traité dans un Web Worker.
- Tonalité : chromagramme et profils de Krumhansl.
- BPM : flux spectral et autocorrélation.
- Encodage MP3 : [lamejs](https://github.com/zhuker/lamejs) (LGPL), intégré dans le fichier.

## Développement

`src/template.html` est la source. `build.py` y injecte `vendor/lame.min.js` et génère `index.html` :

```
python3 build.py
cd tests && node test.js          # justesse de la transposition, tonalité
python3 mkwav.py && python3 compat_test.py && python3 fl_test.py   # tests navigateur (Playwright)
```

## Licence

lamejs est sous LGPL (voir `vendor/lamejs-LICENSE`).
