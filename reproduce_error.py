import xarray as xr

# URL of the test file mentioned in the PR description
url = "https://observations.ipsl.fr/thredds/dodsC/EUREC4A/PRODUCTS/testdata/netcdf_testfiles/test_NC_BYTE_neg.nc"

# Try opening with netcdf4 engine
print("netcdf4 engine:")
ds_netcdf4 = xr.open_dataset(url, engine="netcdf4")
print(ds_netcdf4.test.values)

# Try opening with pydap engine
print("\npydap engine:")
ds_pydap = xr.open_dataset(url, engine="pydap")
print(ds_pydap.test.values)
