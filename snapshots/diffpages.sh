cd /workspace/mojian-price-sync/snapshots
for f in /tmp/ali-07.txt /tmp/zp-07.txt /tmp/mm-07.txt /tmp/volc-07.txt; do awk 'length($0)<400' $f > \${f%.txt}s.txt; done
for f in 2026-12-08/aliyun-model-pricing.txt 2026-12-08/zhipu-pricing.txt 2026-12-08/minimax-cn-pricing.txt 2026-12-08/volcengine-ark-pricing.txt; do awk 'length($0)<400' $f > /tmp/\$(basename $f .txt)-08s.txt; done
ls -la /tmp/*s.txt
echo "===== ALI ====="; diff -w /tmp/ali-07s.txt /tmp/aliyun-model-pricing-08s.txt | cut -c1-200 | head -250
