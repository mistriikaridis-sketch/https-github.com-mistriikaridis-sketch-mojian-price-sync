set -u
D=/workspace/mojian-price-sync/snapshots/2026-12-08
mkdir -p $D/official
cd $D
date '+%F %T %Z'
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
f(){ curl -sSL --max-time 60 -A "$UA" -o "$2" -w "$1 %{http_code} %{size_download}\n" "$1" || echo "$1 FAIL"; }
f https://modelrec.net/api/pricing mojian-pricing.json
f https://help.aliyun.com/zh/model-studio/model-pricing aliyun-model-pricing.html
f https://docs.bigmodel.cn/cn/guide/start/pricing zhipu-pricing.html
f https://platform.minimax.cn/docs/pricing/overview minimax-cn-pricing.html
f https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ deepseek-pricing.html
f https://docs.volcengine.com/docs/ark/model-pricing?lang=zh volcengine-ark-pricing.html
f https://www.volcengine.com/docs/82379/1544106 volcengine-docs-82379-1544106-model-pricing.html
date '+%F %T %Z'
ls -la
