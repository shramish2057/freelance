set -e
cd "$(dirname "$0")"
node build.mjs
SITE_LANG=de node build.mjs
rm -f netlify-site/dist/img/snow.jpg
