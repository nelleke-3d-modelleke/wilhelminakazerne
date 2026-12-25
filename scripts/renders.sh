#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "geheel 85,34 -.05 1700x1150" "recht 80,36 -.05 1800x950" "ingang 85,35 0 1500x1200" "midden 85,34 -.05 1500x1200" "dakkapel 85,34 -.05 1500x1150" "vleugel 82,36 -.05 1500x1200" "topgevel 85,34 -.05 1500x1150" "zijgevel 110,38 0 1600x1150" "achter 200,50 0 1600x1150" "galerij 205,52 .05 1500x1200" "lucht 88,42 -.1 1700x1250" "dak 95,40 -.1 1600x1150" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
