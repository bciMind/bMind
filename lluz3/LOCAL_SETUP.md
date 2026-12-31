# Local setup · bMind public staging

The ZIP is a private review package. Place the updated ZIP in `/mnt/data_linux/IT/bmind-public-push/_ignore/` before running this block. It extracts `lluz3/`, removes the retired verbatim note, checks the seed data, rebuilds the MeTTa file, and converts the selected Lulu artwork. It does not stage, commit, or push Git changes.

```bash
cd /mnt/data_linux/IT/bmind-public-push

# Keep the review archive out of Git and unpack the current package.
grep -qxF '/_ignore/' .gitignore 2>/dev/null || echo '/_ignore/' >> .gitignore
unzip -o _ignore/LLuz3_seed_review_20261231_v02.zip
rm -f lluz3/notes/2027_cuarto_por_pensar.md
rmdir lluz3/notes 2>/dev/null || true

# Validate the JSONL seeds and regenerate the local MeTTa query file.
python3 -m unittest discover -s lluz3/tests -v
python3 lluz3/poc/export_graph_metta.py

# Run MeTTa if Hyperon is installed in your environment.
if command -v metta-py >/dev/null 2>&1; then
  metta-py lluz3/poc/graph_seed.metta
else
  echo 'metta-py is not installed; the seed tests above need only Python.'
fi

# Build the Lulu header image at JPEG quality 13 (this is a quality setting, not a file-size target).
mkdir -p assets
magick /home/z/Pictures/wallpapers/lunar/luna-bibliotheca.png \
  -strip -quality 13 assets/lulu-bibliotheca-q13.jpg

# Replace the current 8-byte title README with this compact project header.
cat > README.md <<'README'
# bMind

![Lulu · Bibliotheca](assets/lulu-bibliotheca-q13.jpg)

[License · Luna Non-Commons License v1.2](LICENSE.md)
README

# Check that the archive stays ignored and inspect the local changes.
git check-ignore -v _ignore/LLuz3_seed_review_20261231_v02.zip
git status --short --branch
```

If `code` is unavailable, open VS Code from the desktop menu and choose **File → Open Folder…**, then select `/mnt/data_linux/IT/bmind-public-push`. This keeps the editor choice separate from the project commands.
