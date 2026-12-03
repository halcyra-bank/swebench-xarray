import xarray as xr
import numpy as np

ds = xr.Dataset(coords={'a': np.array([0], dtype='i4')})
result = ds['a'].values.dtype == ds.stack(b=('a',))['a'].values.dtype
print(f"Dtype unchanged after stacking: {result}")
