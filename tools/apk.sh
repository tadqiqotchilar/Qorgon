#!/usr/bin/env bash
# Telefon uchun APK yig'adi: bash tools/apk.sh   ->   apk/Qorgon-<versiya>.apk
# Yangi versiya chiqarishdan oldin package.json dagi "version" ni oshiring.
# Imzo kaliti: ~/.android/qorgon/. U yo'qolsa, o'rnatilgan o'yinni yangilab bo'lmaydi, nusxasini saqlang.
set -euo pipefail
cd "$(dirname "$0")/.."
export JAVA_HOME="${JAVA_HOME:-C:/Program Files/Android/Android Studio/jbr}" ANDROID_HOME="${ANDROID_HOME:-$LOCALAPPDATA/Android/Sdk}"
K="$HOME/.android/qorgon"
if [ ! -f "$K/kalit.properties" ]; then
  [ ! -e "$K/qorgon.jks" ] || { echo "$K/qorgon.jks bor, lekin kalit.properties yo'q. Zaxiradan tiklang."; exit 1; }
  mkdir -p "$K"; P=$(node -p "require('crypto').randomBytes(24).toString('hex')")
  P="$P" "$JAVA_HOME/bin/keytool" -genkeypair -keystore "$K/qorgon.jks" -alias qorgon -keyalg RSA -keysize 4096 -validity 18250 -dname "CN=Qorgon" -storepass:env P -keypass:env P
  printf 'fayl=qorgon.jks\nnom=qorgon\nparol=%s\n' "$P" > "$K/kalit.properties"
  echo "Yangi imzo kaliti yaratildi: $K"
fi
export QORGON_KALIT; QORGON_KALIT=$(cygpath -m "$K/kalit.properties" 2>/dev/null || echo "$K/kalit.properties")
npm run build
(cd android && ./gradlew --console=plain -q assembleRelease)
v=$(node -p "require('./package.json').version"); mkdir -p apk
cp android/app/build/outputs/apk/release/app-release.apk "apk/Qorgon-$v.apk"
echo "Tayyor: apk/Qorgon-$v.apk ($(du -h "apk/Qorgon-$v.apk" | cut -f1))"
