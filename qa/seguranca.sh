#!/usr/bin/env bash
# Segurança por fora (sem login): confere as proteções do robô e que nada sensível abre sem senha.
set -u
ROBO=${ROBO:-https://madrugo-robo.onrender.com}
falhou=0
ok(){ echo "OK    $1"; }; ruim(){ echo "FALHA $1"; falhou=1; }
curl -s -o /dev/null --max-time 90 "$ROBO/saude" || true   # acorda o Render (plano grátis dorme)
H=$(curl -sI --max-time 60 "$ROBO/saude")
for h in "x-content-type-options: nosniff" "x-frame-options: DENY" "referrer-policy: no-referrer" "strict-transport-security:" "content-security-policy:"; do
  echo "$H" | grep -qi "^$h" && ok "cabeçalho $h" || ruim "cabeçalho $h ausente"
done
echo "$H" | grep -qi "^x-powered-by" && ruim "servidor anuncia x-powered-by" || ok "sem x-powered-by"
c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 60 "$ROBO/admin"); [[ "$c" == 401 || "$c" == 404 ]] && ok "/admin fechado ($c)" || ruim "/admin abriu sem senha ($c)"
c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 60 "$ROBO/admin/backup"); [[ "$c" == 401 || "$c" == 404 ]] && ok "/admin/backup fechado ($c)" || ruim "/admin/backup abriu sem senha ($c)"
c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 60 "$ROBO/api/estado"); [[ "$c" == 401 ]] && ok "/api/estado pede sessão" || ruim "/api/estado sem sessão deu $c"
c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 60 -X POST "$ROBO/webhook" -d '{}'); [[ "$c" == 401 ]] && ok "webhook recusa sem assinatura da Meta" || ruim "webhook aceitou sem assinatura ($c)"
for u in https://app.madrugo.com.br/ https://madrugo.com.br/; do
  curl -s --max-time 60 "$u" | grep -q 'Content-Security-Policy' && ok "CSP em $u" || ruim "sem CSP em $u"
done
curl -s --max-time 60 https://app.madrugo.com.br/ | grep -qE 'Wilbert|Galdino|Cherubini' && ruim "dado real no app público" || ok "app público sem dado real"
exit $falhou
