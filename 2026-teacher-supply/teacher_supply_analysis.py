
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from scipy import stats
import sys

def main():
    print("=== 教員需給予測分析スクリプト ===")

    # 1. データの準備 (float型で定義)
    years_past = np.array([1979, 1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2023, 2024, 2025], dtype=float)
    bairitsu_past = np.array([7.3, 3.4, 2.9, 3.5, 6.3, 4.6, 3.9, 3.9, 2.7, 2.2, 2.1, 2.0], dtype=float)
    saiyosha_past = np.array([11419, 18613, 13361, 9842, 7791, 10990, 13018, 12595, 11415, 16565, 16723, 17078], dtype=float)
    jukensha_past = np.array([83353, 63054, 38674, 34422, 49071, 50525, 50852, 49461, 30860, 35992, 35056, 34434], dtype=float)

    # 2. モデル定義
    def exponential_decay(x, a, b, c):
        return a * np.exp(-b * (x - 1979)) + c

    def logistic_growth(x, L, k, x0):
        return L / (1 + np.exp(-k * (x - x0)))

    # 3. フィッティング
    # 倍率モデル
    try:
        popt_bairitsu, _ = curve_fit(exponential_decay, years_past, bairitsu_past, p0=[5, 0.01, 2], maxfev=10000)
    except:
        popt_bairitsu = [5, 0.01, 2]

    # 採用者数モデル (直近10年)
    recent_idx = -10
    try:
        popt_saiyo, _ = curve_fit(logistic_growth, years_past[recent_idx:], saiyosha_past[recent_idx:], p0=[20000, 0.1, 2015], maxfev=10000)
    except:
        popt_saiyo = [20000, 0.1, 2015]

    # 受験者数モデル (線形回帰, 2010年以降)
    mask_2010 = years_past >= 2010
    slope_juken, intercept_juken, r_val, _, _ = stats.linregress(years_past[mask_2010], jukensha_past[mask_2010])

    print(f"受験者数モデル R2: {r_val**2:.3f}")

    # 4. 予測 (2026-2045)
    years_future = np.arange(2026, 2046, 1, dtype=float)

    # 各モデルで計算
    saiyo_pred = logistic_growth(years_future, *popt_saiyo)
    juken_pred = slope_juken * years_future + intercept_juken
    juken_pred = np.maximum(juken_pred, 0) # 負数防止

    # 倍率算出
    ratio_pred_calc = juken_pred / saiyo_pred

    # 5. データ結合と保存
    years_all = np.concatenate([years_past, years_future])

    # 結合用配列作成 (NaN埋め)
    def extend_data(past_data, future_len):
        future_nan = np.full(future_len, np.nan)
        return np.concatenate([past_data, future_nan])

    def extend_pred(past_len, pred_data):
        past_nan = np.full(past_len, np.nan)
        return np.concatenate([past_nan, pred_data])

    df = pd.DataFrame({
        'year': years_all,
        'applicants_actual': extend_data(jukensha_past, len(years_future)),
        'applicants_pred': extend_pred(len(years_past), juken_pred),
        'hires_actual': extend_data(saiyosha_past, len(years_future)),
        'hires_pred': extend_pred(len(years_past), saiyo_pred),
        'ratio_actual': extend_data(bairitsu_past, len(years_future)),
        'ratio_pred': extend_pred(len(years_past), ratio_pred_calc)
    })

    filename = 'teacher_supply_forecast.csv'
    df.to_csv(filename, index=False)
    print(f"File saved: {filename}")
    print(df.tail())

if __name__ == '__main__':
    main()
