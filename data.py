import pandas as pd
import numpy as np

data = {
    'User Id': np.arange(15600000, 15600400),
    'Kelamin': ['Laki-laki', 'Laki-laki', 'Perempuan', 'Perempuan', 'Laki-laki'] * 80,
    'Usia': np.random.randint(18, 60, 400),
    'Estimasi Gaji': np.random.randint(15000, 150000, 400),
    'Beli': np.random.randint(0, 2, 400) # 0 = Tidak Beli, 1 = Beli
}

df = pd.DataFrame(data)
df.to_csv('tugas6/data_nasabah_mobil.csv', index=False)
print("File 'data_nasabah_mobil.csv' berhasil dibuat!")
print(df.head())