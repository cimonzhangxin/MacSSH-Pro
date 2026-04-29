#!/bin/bash
set -e

echo "🔨 Building MacSSH-Pro..."

rm -rf build dist "MacSSH-Pro.dmg"

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
pip install py2app

python3 setup.py py2app

echo "📦 Creating DMG file..."

mkdir -p dmg_temp
cp -r "dist/MacSSH-Pro.app" dmg_temp/

hdiutil create -volname "MacSSH-Pro" \
    -srcfolder dmg_temp \
    -ov -format UDZO \
    "MacSSH-Pro.dmg"

rm -rf dmg_temp

echo "✅ DMG created successfully!"
echo "📁 Location: MacSSH-Pro.dmg"
deactivate
