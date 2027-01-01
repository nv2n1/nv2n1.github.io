---
title: "r3.out.netcdf(1)"
name: "r3-out-netcdf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-out-netcdf/"
description: "r3.out.netcdf – Export a 3D raster map as netCDF file."
---

<p><i></i><b>r3.out.netcdf</b> - Export a 3D raster map as netCDF file.</p> <h2>KEYWORDS</h2>
<p>raster3d, export, output, netCDF, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.out.netcdf r3.out.netcdf --help r3.out.netcdf [-pm] input=name output=name [null=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Export projection information as wkt and proj4 parameter</dd> 
<dt><b>-m</b></dt> 
<dd>Use 3D raster mask (if exists) with input map</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input 3D raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for netCDF output file</dd> 
<dt><b>null</b>=<i>float</i></dt> 
<dd>The value to be used for null values, default is the netCDF standard</dd>
</dl><h2>DESCRIPTION</h2>
<p>The module <i>r3.out.netcdf</i> exports a 3D raster map as netCDF file. Maps are valid 3D raster maps in the current mapset search path. The <i>output</i> parameter is the name of a netCDF file that will be written in the current working directory. The module is sensitive to mapset region settings (set with <i>g.region</i>) and the vertical unit settings of the 3D raster map. The vertical unit can be set with r3.support.</p> <h2>NOTES</h2>
<p>The resulting netCDF file will have time as third dimension in case a temporal vertical unit is specified for the input map, otherwise the third dimension is assumed as spatial. If the 3D raster map has a time stamp with absolute time, the start time will be used as starting point for the netCDF time series. If the absolute time stamp is missing the date &quot;Jan. 01. 1900 00:00:00&quot; will be used as default. In case of relative time stamp no start time is set in the netCDF file. The number of depths of the 3D raster map are the number of time slices in the netCDF file. You can use <i>t.rast.to.rast3</i> to convert a space time raster dataset into a 3D raster map representing a space time voxel cube, then export the raster time series as netCDF file.</p>
<p>Spatial coordinates are exported as cell centered coordinates. The projection can be optionally stored in the metadata as <i>crs</i> attributes . The netCDF projection metadata storage follows the spatial_ref GDAL/netCDF suggestion here and the netCDF CF 1.6 convention here using WKT projection information. Additional a PROJ string is stored in the <i>crs</i> attribute section. The export of projection parameters is suppressed when the XY-projection is set.</p>
<p>The range of the 3D raster map is set in the netCDF output file. Optionally a the netCDF missing value and _FillValue can be set using the <i>null</i> option. As default the netCDF floating point _FillValues are used to fill empty cell.</p>
<p>The netCDF library must be installed on the system and activated at configuration time to compile this module.</p> <h2>EXAMPLES</h2>
<pre>g.region s=-90 n=90 w=-180 e=180 b=0 t=5 res=10 res3=10 tbres=1 -p3
#####################################################################
# We create a simple volume map with floating point values
#####################################################################
r3.mapcalc --o expr=&quot;volume_float = float(col() + row() + depth())&quot;
r3.info volume_float
 +----------------------------------------------------------------------------+
 | Layer:    volume_float                   Date: Thu Jun 14 08:40:56 2012    |
 | Mapset:   PERMANENT                      Login of Creator: soeren          |
 | Project:  TestLL                                                           |
 | DataBase: /1/soeren/grassdata                                              |
 | Title:    volume_float                                                     |
 | Units:    none                                                             |
 | Vertical unit: units                                                       |
 | Timestamp: none                                                            |
 |----------------------------------------------------------------------------|
 |                                                                            |
 |   Type of Map:  3d cell              Number of Categories: 0               |
 |   Data Type:    FCELL                                                      |
 |   Rows:         18                                                         |
 |   Columns:      36                                                         |
 |   Depths:       5                                                          |
 |   Total Cells:  3240                                                       |
 |   Total size:           10114 Bytes                                        |
 |   Number of tiles:      1                                                  |
 |   Mean tile size:       10114 Bytes                                        |
 |   Tile size in memory:  12960 Bytes                                        |
 |   Number of tiles in x, y and  z:   1, 1, 1                                |
 |   Dimension of a tile in x, y, z:   36, 18, 5                              |
 |                                                                            |
 |        Projection: Latitude-Longitude (zone 0)                             |
 |            N:        90N    S:        90S   Res:    10                     |
 |            E:       180E    W:       180W   Res:    10                     |
 |            T:          5    B:          0   Res:     1                     |
 |   Range of data:   min =          3 max =         59                       |
 |                                                                            |
 |   Data Source:                                                             |
 |                                                                            |
 |                                                                            |
 |                                                                            |
 |   Data Description:                                                        |
 |    generated by r3.mapcalc                                                 |
 |                                                                            |
 |   Comments:                                                                |
 |    r3.mapcalc expression=&quot;volume_float = float(col() + row() + depth())&quot;   |
 |                                                                            |
 +----------------------------------------------------------------------------+
#####################################################################
# We use the netCDF ncdump tool to have a look at the header
# and coordinates of the exported netCDF file
#####################################################################
r3.out.netcdf --o input=volume_float output=test_float.nc
ncdump -c test_float.nc
netcdf test_float {
dimensions:
        longitude = 36 ;
        latitude = 18 ;
        z = 5 ;
variables:
        float longitude(longitude) ;
                longitude:units = &quot;degrees_east&quot; ;
                longitude:long_name = &quot;Longitude values&quot; ;
                longitude:standard_name = &quot;longitude&quot; ;
                longitude:axis = &quot;X&quot; ;
        float latitude(latitude) ;
                latitude:units = &quot;degrees_north&quot; ;
                latitude:long_name = &quot;Latitude values&quot; ;
                latitude:standard_name = &quot;latitude&quot; ;
                latitude:axis = &quot;Y&quot; ;
        float z(z) ;
                z:units = &quot;meter&quot; ;
                z:long_name = &quot;z coordinate of projection&quot; ;
                z:standard_name = &quot;projection_z_coordinate&quot; ;
                z:positive = &quot;up&quot; ;
                z:axis = &quot;Z&quot; ;
        float volume_float(z, latitude, longitude) ;
                volume_float:valid_min = 3.f ;
                volume_float:valid_max = 59.f ;
// global attributes:
                :Conventions = &quot;CF-1.5&quot; ;
                :history = &quot;GRASS GIS netCDF export of r3.out.netcdf&quot; ;
data:
 longitude = -175, -165, -155, -145, -135, -125, -115, -105, -95, -85, -75,
    -65, -55, -45, -35, -25, -15, -5, 5, 15, 25, 35, 45, 55, 65, 75, 85, 95,
    105, 115, 125, 135, 145, 155, 165, 175 ;
 latitude = 85, 75, 65, 55, 45, 35, 25, 15, 5, -5, -15, -25, -35, -45, -55,
    -65, -75, -85 ;
 z = 0.5, 1.5, 2.5, 3.5, 4.5 ;
}
#####################################################################
# Exporting the projection specific settings and a null value
#####################################################################
r3.out.netcdf --o -p null=-1 input=volume_float output=test_float.nc
ncdump -c test_float.nc
netcdf test_float {
dimensions:
        longitude = 36 ;
        latitude = 18 ;
        z = 5 ;
variables:
        char crs ;
                crs:crs_wkt = &quot;GEOGCS[\&quot;wgs84\&quot;,DATUM[\&quot;WGS_1984\&quot;,SPHEROID[\&quot;WGS_1984\&quot;,6378137,298.257223563]],PRIMEM[\&quot;Greenwich\&quot;,0],UNIT[\&quot;degree\&quot;,0.0174532925199433]]&quot; ;
                crs:spatial_ref = &quot;GEOGCS[\&quot;wgs84\&quot;,DATUM[\&quot;WGS_1984\&quot;,SPHEROID[\&quot;WGS_1984\&quot;,6378137,298.257223563]],PRIMEM[\&quot;Greenwich\&quot;,0],UNIT[\&quot;degree\&quot;,0.0174532925199433]]&quot; ;
                crs:crs_proj4 = &quot; +proj=longlat +no_defs +a=6378137 +rf=298.257223563 +towgs84=0.000,0.000,0.000&quot; ;
        float longitude(longitude) ;
                longitude:units = &quot;degrees_east&quot; ;
                longitude:long_name = &quot;Longitude values&quot; ;
                longitude:standard_name = &quot;longitude&quot; ;
                longitude:axis = &quot;X&quot; ;
        float latitude(latitude) ;
                latitude:units = &quot;degrees_north&quot; ;
                latitude:long_name = &quot;Latitude values&quot; ;
                latitude:standard_name = &quot;latitude&quot; ;
                latitude:axis = &quot;Y&quot; ;
        float z(z) ;
                z:units = &quot;meter&quot; ;
                z:long_name = &quot;z coordinate of projection&quot; ;
                z:standard_name = &quot;projection_z_coordinate&quot; ;
                z:positive = &quot;up&quot; ;
                z:axis = &quot;Z&quot; ;
        float volume_float(z, latitude, longitude) ;
                volume_float:valid_min = 3.f ;
                volume_float:valid_max = 59.f ;
                volume_float:missing_value = -1.f ;
                volume_float:_FillValue = -1.f ;
                volume_float:grid_mapping = &quot;crs&quot; ;
// global attributes:
                :Conventions = &quot;CF-1.5&quot; ;
                :history = &quot;GRASS GIS netCDF export of r3.out.netcdf&quot; ;
data:
 longitude = -175, -165, -155, -145, -135, -125, -115, -105, -95, -85, -75,
    -65, -55, -45, -35, -25, -15, -5, 5, 15, 25, 35, 45, 55, 65, 75, 85, 95,
    105, 115, 125, 135, 145, 155, 165, 175 ;
 latitude = 85, 75, 65, 55, 45, 35, 25, 15, 5, -5, -15, -25, -35, -45, -55,
    -65, -75, -85 ;
 z = 0.5, 1.5, 2.5, 3.5, 4.5 ;
}
#####################################################################
# Assigning time as vertical unit and setting an absolute time stamp
#####################################################################
r3.timestamp map=volume_float date=’1 Jan 2001/5 Jan 2001’
r3.support map=volume_float vunit=&quot;days&quot;
r3.out.netcdf --o -p null=-1 input=volume_float output=test_float.nc
ncdump -c test_float.nc
netcdf test_float {
dimensions:
        longitude = 36 ;
        latitude = 18 ;
        time = 5 ;
variables:
        char crs ;
                crs:crs_wkt = &quot;GEOGCS[\&quot;wgs84\&quot;,DATUM[\&quot;WGS_1984\&quot;,SPHEROID[\&quot;WGS_1984\&quot;,6378137,298.257223563]],PRIMEM[\&quot;Greenwich\&quot;,0],UNIT[\&quot;degree\&quot;,0.0174532925199433]]&quot; ;
                crs:spatial_ref = &quot;GEOGCS[\&quot;wgs84\&quot;,DATUM[\&quot;WGS_1984\&quot;,SPHEROID[\&quot;WGS_1984\&quot;,6378137,298.257223563]],PRIMEM[\&quot;Greenwich\&quot;,0],UNIT[\&quot;degree\&quot;,0.0174532925199433]]&quot; ;
                crs:crs_proj4 = &quot; +proj=longlat +no_defs +a=6378137 +rf=298.257223563 +towgs84=0.000,0.000,0.000&quot; ;
        float longitude(longitude) ;
                longitude:units = &quot;degrees_east&quot; ;
                longitude:long_name = &quot;Longitude values&quot; ;
                longitude:standard_name = &quot;longitude&quot; ;
                longitude:axis = &quot;X&quot; ;
        float latitude(latitude) ;
                latitude:units = &quot;degrees_north&quot; ;
                latitude:long_name = &quot;Latitude values&quot; ;
                latitude:standard_name = &quot;latitude&quot; ;
                latitude:axis = &quot;Y&quot; ;
        int time(time) ;
                time:units = &quot;days since 2001-01-01 00:00:00&quot; ;
                time:long_name = &quot;Time in days&quot; ;
                time:calendar = &quot;gregorian&quot; ;
                time:positive = &quot;up&quot; ;
                time:axis = &quot;T&quot; ;
        float volume_float(time, latitude, longitude) ;
                volume_float:valid_min = 3.f ;
                volume_float:valid_max = 59.f ;
                volume_float:missing_value = -1.f ;
                volume_float:_FillValue = -1.f ;
                volume_float:grid_mapping = &quot;crs&quot; ;
// global attributes:
                :Conventions = &quot;CF-1.5&quot; ;
                :history = &quot;GRASS GIS netCDF export of r3.out.netcdf&quot; ;
data:
 longitude = -175, -165, -155, -145, -135, -125, -115, -105, -95, -85, -75,
    -65, -55, -45, -35, -25, -15, -5, 5, 15, 25, 35, 45, 55, 65, 75, 85, 95,
    105, 115, 125, 135, 145, 155, 165, 175 ;
 latitude = 85, 75, 65, 55, 45, 35, 25, 15, 5, -5, -15, -25, -35, -45, -55,
    -65, -75, -85 ;
 time = 0, 1, 2, 3, 4 ;
}
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.to.rast3,</i> <i>r3.in.ascii,</i> <i>g.region</i> <i></i></p> <h2>AUTHORS</h2>
<p>Sören Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.out.netcdf source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
