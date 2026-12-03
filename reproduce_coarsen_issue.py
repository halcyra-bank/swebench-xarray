import xarray as xr
import numpy as np

# Reproduce the example from the PR description
da = xr.DataArray(np.arange(24), dims=["time"])
da = da.assign_coords(day=365 * da)
ds = da.to_dataset(name="T")

print("Original Dataset:")
print(ds)

print("\nCoarsened Dataset:")
coarsened_ds = ds.coarsen(time=12).construct(time=("year", "month"))
print(coarsened_ds)

# Check if 'day' coordinate is preserved
print("\nCoordinates in coarsened dataset:")
print(coarsened_ds.coords)
