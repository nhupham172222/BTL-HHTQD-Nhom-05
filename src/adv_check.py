"""Kiểm tra thanh khoản Q4/2026 (câu hỏi 6): lệnh chuyển từ 1/N sang từng phương án so với ADV20.
Chạy từ thư mục gốc repo:  python -I src/adv_check.py
Đầu vào: outputs/weights_Q4_2026.csv, data/raw/px_<MÃ>.csv (cột volume). Ngày quyết định 2026-09-30."""
import pandas as pd, math
w = pd.read_csv('outputs/weights_Q4_2026.csv', encoding='utf-8-sig')
sh = w.pivot(index='ticker', columns='chien_luoc', values='shares')
adv = {}
for t in sh.index:
    d = pd.read_csv(f'data/raw/px_{t}.csv'); d['time'] = pd.to_datetime(d.time.str[:10])
    adv[t] = d[d.time <= '2026-09-30'].tail(20).volume.mean()
adv = pd.Series(adv)
out = pd.DataFrame({'adv20': adv, 'giu_1N_pct_adv': sh['equal_weight'] / adv * 100})
for s in ['min_variance', 'max_sharpe', 'risk_parity']:
    out[s + '_pct_adv'] = (sh[s] - sh['equal_weight']).abs() / adv * 100
out.round(2).to_csv('outputs/adv_check.csv', encoding='utf-8-sig')
for s in ['min_variance', 'max_sharpe', 'risk_parity']:
    c = out[s + '_pct_adv']; print(s, 'so ma >5% ADV:', int((c > 5).sum()), '| lon nhat:', c.idxmax(), round(c.max(), 1), '% | so phien toi thieu:', math.ceil(c.max() / 5))
