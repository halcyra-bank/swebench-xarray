import xarray

# Create test dataset
ds = xarray.Dataset(
    coords={'x': ['foo'], 'y': ('x', ['bar'])},
    data_vars={'z': ('x', ['baz'])}
)

print("\nOriginal dataset:")
print(ds)

print("\nShallow copy:")
print(ds.copy())

print("\nDeep copy:")
print(ds.copy(deep=True))

print("\nOriginal DataArray:")
print(ds.z)

print("\nDataArray shallow copy:")
print(ds.z.copy())

print("\nDataArray deep copy:")
print(ds.z.copy(deep=True))