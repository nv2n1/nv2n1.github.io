---
title: "g.region(1)"
name: "g-region"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-region/"
description: "g.region – Manages the boundary definitions for the geographic region."
---

<p><i></i><b>g.region</b> - Manages the boundary definitions for the geographic region.</p> <h2>KEYWORDS</h2>
<p>general, settings, computational region, extent, resolution, level1</p> <h2>SYNOPSIS</h2>
<p>g.region g.region --help g.region [-dsplectwmn3bgfauo] [region=name] [raster=name[,name,...]] [raster_3d=name] [vector=name[,name,...]] [n=value] [s=value] [e=value] [w=value] [t=value] [b=value] [rows=value] [cols=value] [res=value] [res3=value] [nsres=value] [ewres=value] [nsres3=value] [ewres3=value] [tbres=value] [zoom=name] [align=name] [grow=value] [save=name] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Set from default region</dd> 
<dt><b>-s</b></dt> 
<dd>Save as default region <br/> Only possible from the PERMANENT mapset</dd> 
<dt><b>-p</b></dt> 
<dd>Print the current region</dd> 
<dt><b>-l</b></dt> 
<dd>Print the current region in lat/long using the current ellipsoid/datum</dd> 
<dt><b>-e</b></dt> 
<dd>Print the current region extent</dd> 
<dt><b>-c</b></dt> 
<dd>Print the current region map center coordinates</dd> 
<dt><b>-t</b></dt> 
<dd>Print the current region in GMT style</dd> 
<dt><b>-w</b></dt> 
<dd>Print the current region in WMS style</dd> 
<dt><b>-m</b></dt> 
<dd>Print region resolution in meters (geodesic)</dd> 
<dt><b>-n</b></dt> 
<dd>Print the convergence angle (degrees CCW) <br/> The difference between the projection’s grid north and true north, measured at the center coordinates of the current region.</dd> 
<dt><b>-3</b></dt> 
<dd>Print also 3D settings</dd> 
<dt><b>-b</b></dt> 
<dd>Print the maximum bounding box in lat/long on WGS84</dd> 
<dt><b>-g</b></dt> 
<dd>Print in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>-f</b></dt> 
<dd>Print in one line (flat) in shell script style (ignores format parameter)</dd> 
<dt><b>-a</b></dt> 
<dd>Align region to resolution (default = align to bounds, works only for 2D resolution)</dd> 
<dt><b>-u</b></dt> 
<dd>Do not update the current region</dd> 
<dt><b>-o</b></dt> 
<dd>Force update of the current region</dd> 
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
<dt><b>region</b>=<i>name</i></dt> 
<dd>Set current region from named region</dd> 
<dt><b>raster</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Set region to match raster map(s)</dd> 
<dt><b>raster_3d</b>=<i>name</i></dt> 
<dd>Set region to match 3D raster map(s) (both 2D and 3D values)</dd> 
<dt><b>vector</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Set region to match vector map(s)</dd> 
<dt><b>n</b>=<i>value</i></dt> 
<dd>Value for the northern edge</dd> 
<dt><b>s</b>=<i>value</i></dt> 
<dd>Value for the southern edge</dd> 
<dt><b>e</b>=<i>value</i></dt> 
<dd>Value for the eastern edge</dd> 
<dt><b>w</b>=<i>value</i></dt> 
<dd>Value for the western edge</dd> 
<dt><b>t</b>=<i>value</i></dt> 
<dd>Value for the top edge</dd> 
<dt><b>b</b>=<i>value</i></dt> 
<dd>Value for the bottom edge</dd> 
<dt><b>rows</b>=<i>value</i></dt> 
<dd>Number of rows in the new region</dd> 
<dt><b>cols</b>=<i>value</i></dt> 
<dd>Number of columns in the new region</dd> 
<dt><b>res</b>=<i>value</i></dt> 
<dd>2D grid resolution (north-south and east-west)</dd> 
<dt><b>res3</b>=<i>value</i></dt> 
<dd>3D grid resolution (north-south, east-west and top-bottom)</dd> 
<dt><b>nsres</b>=<i>value</i></dt> 
<dd>North-south 2D grid resolution</dd> 
<dt><b>ewres</b>=<i>value</i></dt> 
<dd>East-west 2D grid resolution</dd> 
<dt><b>nsres3</b>=<i>value</i></dt> 
<dd>North-south 3D grid resolution</dd> 
<dt><b>ewres3</b>=<i>value</i></dt> 
<dd>East-west 3D grid resolution</dd> 
<dt><b>tbres</b>=<i>value</i></dt> 
<dd>Top-bottom 3D grid resolution</dd> 
<dt><b>zoom</b>=<i>name</i></dt> 
<dd>Shrink region until it meets non-NULL data from this raster map</dd> 
<dt><b>align</b>=<i>name</i></dt> 
<dd>Adjust region cells to cleanly align with this raster map</dd> 
<dt><b>grow</b>=<i>value</i></dt> 
<dd>Number of cells to add to each side of the current region extent <br/> A negative number shrinks the current region extent</dd> 
<dt><b>save</b>=<i>name</i></dt> 
<dd>Save current region settings in named region file</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>shell</b>: shell script style output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>g.region</i> module allows the user to manage the settings of the current geographic region. These regional boundaries can be set by the user directly and/or set from a region definition file (stored under the windows directory in the user’s current mapset). The user can create, modify, and store as many geographic region definitions as desired for any given mapset. However, only one of these geographic region definitions will be current at any given moment, for a specified mapset; i.e., GRASS programs that respect the geographic region settings will use the current geographic region settings.</p> <h2>DEFINITIONS</h2>
<dl> 
<dt><b>Region:</b> </dt> 
<dd>In GRASS, a <i>region</i> refers to a geographic area with some defined boundaries, based on a specific map coordinate system and map projection. Each region also has associated with it the specific east-west and north-south resolutions of its smallest units (rectangular units called &quot;cells&quot;).</dd>
</dl>
<p>The region’s boundaries are given as the northernmost, southernmost, easternmost, and westernmost points that define its extent (cell edges). The north and south boundaries are commonly called <i>northings</i>, while the east and west boundaries are called <i>eastings</i>.</p>
<p>The region’s cell resolution defines the size of the smallest piece of data recognized (imported, analyzed, displayed, stored, etc.) by GRASS modules affected by the current region settings. The north-south and east-west cell resolutions need not be the same, thus allowing non-square data cells to exist.</p>
<p>Typically all raster and display modules are affected by the current region settings, but not vector modules. Some special modules diverge from this rule, for example raster import modules and <i>v.in.region</i>.</p>
<dl> 
<dt><b>Default Region:</b> </dt> 
<dd>Each GRASS project (previously called location) has a fixed geographic region, called the default geographic region (stored in the region file DEFAULT_WIND under the special mapset PERMANENT), that defines the extent of the data base. While this provides a starting point for defining new geographic regions, user-defined geographic regions need not fall within this geographic region. The current region can be reset to the default region with the <b>-d</b> flag. The default region is initially set when the project is first created and can be reset using the <b>-s</b> flag.</dd> 
<dt><b>Current Region:</b> </dt> 
<dd>Each mapset has a current geographic region. This region defines the geographic area in which all GRASS displays and raster analyses will be done. Raster data will be resampled, if necessary, to meet the cell resolutions of the current geographic region setting.</dd> 
<dt><b>Saved Regions:</b> </dt> 
<dd>Each GRASS MAPSET may contain any number of pre-defined, and named, geographic regions. These region definitions are stored in the user’s current mapset location under the windows directory (also referred to as the user’s saved region definitions). Any of these pre-defined geographic regions may be selected, by name, to become the current geographic region. Users may also access saved region definitions stored under other mapsets in the current project, if these mapsets are included in the user’s mapset search path or the ’@’ operator is used (region_name@mapset).</dd>
</dl> <h2>NOTES</h2>
<p>After all updates have been applied, the current region’s southern and western boundaries are (silently) adjusted so that the north/south distance is a multiple of the north/south resolution and that the east/west distance is a multiple of the east/west resolution.</p>
<p>With the <b>-a</b> flag all four boundaries are adjusted to be even multiples of the resolution, aligning the region to the resolution supplied by the user. The default is to align the region resolution to match the region boundaries.</p>
<p>The <b>-m</b> flag will report the region resolution in meters. The resolution is calculated by averaging the resolution at the region boundaries. This resolution is calculated by dividing the geodesic distance in meters at the boundary by the number of rows or columns. For example the east / west resolution (ewres) is determined from an average of the geodesic distances at the North and South boundaries divided by the number of columns.</p>
<p>The <b>-p</b> (or <b>-g</b>) option is recognized last. This means that all changes are applied to the region settings before printing occurs.</p>
<p>The <b>-g</b> flag prints the current region settings in shell script style. This format can be given back to <i>g.region</i> on its command line. This may also be used to save region settings as shell environment variables with the UNIX eval command, &quot;eval `g.region -g`&quot;.</p>
<p>With <b>-u</b> flag current region is not updated even if one or more options for changing region is used (<b>res=</b>, <b>raster=</b>, etc). This can be used for example to print modified region values for further use without actually modifying the current region. Similarly, <b>-o</b> flag forces to update current region file even when e.g., only printing was specified. Flag <b>-o</b> was added in GRASS version 8 to simulate <i>g.region</i> behavior in prior versions when current region file was always updated unless <b>-u</b> was specified.</p> <h3>Additional parameter information:</h3>
<dl> 
<dt><b>zoom=</b><i>name</i> </dt> 
<dd>Shrink current region settings to the smallest region encompassing all non-NULL data in the named raster map layer that fall inside the user’s current region. In this way you can tightly zoom in on isolated clumps within a bigger map.</dd>
</dl>
<p>If the user also includes the <b>raster=</b><i>name</i> option on the command line, <b>zoom=</b><i>name</i> will set the current region settings to the smallest region encompassing all non-NULL data in the named <b>zoom</b> map that fall inside the region stated in the cell header for the named <b>raster</b> map.</p>
<dl> 
<dt><b>align=</b><i>name</i> </dt> 
<dd>Set the current resolution equal to that of the named raster map, and align the current region to a row and column edge in the named map. Alignment only moves the existing region edges outward to the edges of the next nearest cell in the named raster map - not to the named map’s edges. To perform the latter function, use the <b>raster=</b><i>name</i> option.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Printing extent and raster resolution in 2D and 3D</h3>
<dl> 
<dt> g.region -p </dt> 
<dd>This will print the current region in the format: <br/> <pre>projection: 1 (UTM)
zone:       13
datum:      nad27
ellipsoid:  clark66
north:      4928000
south:      4914000
west:       590000
east:       609000
nsres:      20
ewres:      20
rows:       700
cols:       950
    </pre> </dd> 
<dt> g.region -p3 </dt> 
<dd>This will print the current region and the 3D region (used for voxels) in the format: <br/> <pre>projection: 1 (UTM)
zone:       13
datum:      nad27
ellipsoid:  clark66
north:      4928000
south:      4914000
west:       590000
east:       609000
top:        1.00000000
bottom:     0.00000000
nsres:      20
nsres3:     20
ewres:      20
ewres3:     20
tbres:      1
rows:       700
rows3:      700
cols:       950
cols3:      950
depths:     1
    </pre> </dd> 
<dt> g.region -g </dt> 
<dd>The <b>-g</b> option prints the region in the following script style (key=value) format: <br/> <pre>n=4928000
s=4914000
w=590000
e=609000
nsres=20
ewres=20
rows=700
cols=950
    </pre> </dd> 
<dt> g.region -bg </dt> 
<dd>The <b>-bg</b> option prints the region in the following script style (key=value) format plus the boundary box in latitude-longitude/WGS84: <br/> <pre>n=4928000
s=4914000
w=590000
e=609000
nsres=20
ewres=20
rows=700
cols=950
LL_W=-103.87080682
LL_E=-103.62942884
LL_N=44.50164277
LL_S=44.37302019
    </pre> </dd> 
<dt> g.region -l </dt> 
<dd>The <b>-l</b> option prints the region in the following format: <br/> <pre>long: -103.86789484 lat: 44.50165890 (north/west corner)
long: -103.62895703 lat: 44.49904013 (north/east corner)
long: -103.63190061 lat: 44.37303558 (south/east corner)
long: -103.87032572 lat: 44.37564292 (south/west corner)
rows:       700
cols:       950
Center longitude: 103:44:59.170374W [-103.74977]
Center latitude:  44:26:14.439781N [44.43734]
    </pre> </dd> 
<dt> g.region -pm </dt> 
<dd>This will print the current region in the format (latitude-longitude project): <br/> <pre>projection: 3 (Latitude-Longitude)
zone:       0
ellipsoid:  wgs84
north:      90N
south:      40N
west:       20W
east:       20E
nsres:      928.73944902
ewres:      352.74269109
rows:       6000
cols:       4800
    </pre> Note that the resolution is here reported in meters, not decimal degrees.</dd>
</dl> <h3>Changing extent and raster resolution using values</h3>
<dl> 
<dt> g.region n=7360100 e=699000 </dt> 
<dd>will reset the northing and easting for the current region, but leave the south edge, west edge, and the region cell resolutions unchanged.</dd> 
<dt> g.region n=51:36:05N e=10:10:05E s=51:29:55N w=9:59:55E res=0:00:01 </dt> 
<dd>will reset the northing, easting, southing, westing and resolution for the current region, here in DMS latitude-longitude style (decimal degrees and degrees with decimal minutes can also be used).</dd> 
<dt> g.region -dp s=698000 </dt> 
<dd>will set the current region from the default region for the GRASS project, reset the south edge to 698000, and then print the result.</dd> 
<dt> g.region n=n+1000 w=w-500 </dt> 
<dd>The n=<i>value</i> may also be specified as a function of its current value: n=n+<i>value</i> increases the current northing, while n=n-<i>value</i> decreases it. This is also true for s=<i>value</i>, e=<i>value</i>, and w=<i>value</i>. In this example the current region’s northern boundary is extended by 1000 units and the current region’s western boundary is decreased by 500 units.</dd> 
<dt> g.region n=s+1000 e=w+1000 </dt> 
<dd>This form allows the user to set the region boundary values relative to one another. Here, the northern boundary coordinate is set equal to 1000 units larger than the southern boundary’s coordinate value, and the eastern boundary’s coordinate value is set equal to 1000 units larger than the western boundary’s coordinate value. The corresponding forms s=n-<i>value</i> and</dd>
</dl>
<p>w=e-<i>value</i> may be used to set the values of the region’s southern and western boundaries, relative to the northern and eastern boundary values.</p> <h3>Changing extent and raster resolution using maps</h3>
<dl> 
<dt> g.region raster=soils </dt> 
<dd>This form will make the current region settings exactly the same as those given in the cell header file for the raster map layer <i>soils</i>.</dd> 
<dt> g.region raster=soils zoom=soils </dt> 
<dd>This form will first look up the cell header file for the raster map layer <i>soils</i>, use this as the current region setting, and then shrink the region down to the smallest region which still encompasses all non-NULL data in the map layer <i>soils</i>. Note that if the parameter <i>raster=soils</i> were not specified, the zoom would shrink to encompass all non-NULL data values in the soils map that were located within the <i>current region</i> settings.</dd> 
<dt> g.region -up raster=soils </dt> 
<dd>The <b>-u</b> option suppresses the re-setting of the current region definition. This can be useful when it is desired to only extract region information. In this case, the cell header file for the soils map layer is printed without changing the current region settings.</dd> 
<dt> g.region -up zoom=soils save=soils </dt> 
<dd>This will zoom into the smallest region which encompasses all non-NULL soils data values, and save the new region settings in a file to be called <i>soils</i> and stored under the windows directory in the user’s current mapset. The current region settings are not changed.</dd>
</dl> <h3>Changing extent and raster resolution in 3D</h3>
<dl> 
<dt> g.region b=0 t=3000 tbres=200 res3=100 g.region -p3 </dt> 
<dd>This will define the 3D region for voxel computations. In this example a volume with bottom (0m) to top (3000m) at horizontal resolution (100m) and vertical resolution (200m) is defined.</dd>
</dl> <h3>Using g.region in a shell in combination with OGR</h3>
<p>Extracting a spatial subset of the external vector map soils.shp into new external vector map soils_cut.shp using the OGR <i>ogr2ogr</i> tool: <br/>
</p>
<pre>eval `g.region -g`
ogr2ogr -spat $w $s $e $n soils_cut.shp soils.shp
</pre>
<p>This requires that the project and the SHAPE file CRS’ match.</p> <h3>Using g.region in a shell in combination with GDAL</h3>
<p>Extracting a spatial subset of the external raster map p016r035_7t20020524_z17_nn30.tif into new external raster map p016r035_7t20020524_nc_spm_wake_nn30.tif using the GDAL <i>gdalwarp</i> tool: <br/>
</p>
<pre>eval `g.region -g`
gdalwarp -t_srs &quot;`g.proj -wf`&quot; -te $w $s $e $n \
         p016r035_7t20020524_z17_nn30.tif \
         p016r035_7t20020524_nc_spm_wake_nn30.tif
</pre>
<p>Here the input raster map does not have to match the project’s coordinate reference system since it is reprojected on the fly.</p> <h3>JSON Output</h3>
<pre>g.region -p format=json
</pre><pre>{
    &quot;projection&quot;: &quot;99 (Lambert Conformal Conic)&quot;,
    &quot;zone&quot;: 0,
    &quot;datum&quot;: &quot;nad83&quot;,
    &quot;ellipsoid&quot;: &quot;a=6378137 es=0.006694380022900787&quot;,
    &quot;region&quot;: {
        &quot;north&quot;: 320000,
        &quot;south&quot;: 10000,
        &quot;west&quot;: 120000,
        &quot;east&quot;: 935000,
        &quot;ns-res&quot;: 500,
        &quot;ns-res3&quot;: 1000,
        &quot;ew-res&quot;: 500,
        &quot;ew-res3&quot;: 1000
    },
    &quot;top&quot;: 500,
    &quot;bottom&quot;: -500,
    &quot;tbres&quot;: 100,
    &quot;rows&quot;: 620,
    &quot;rows3&quot;: 310,
    &quot;cols&quot;: 1630,
    &quot;cols3&quot;: 815,
    &quot;depths&quot;: 10,
    &quot;cells&quot;: 1010600,
    &quot;cells3&quot;: 2526500
}
</pre><pre>g.region -l format=json
</pre><pre>{
    &quot;nw_long&quot;: -78.688888505507336,
    &quot;nw_lat&quot;: 35.743893244701788,
    &quot;ne_long&quot;: -78.669097826118957,
    &quot;ne_lat&quot;: 35.743841072010554,
    &quot;se_long&quot;: -78.669158624787542,
    &quot;se_lat&quot;: 35.728968779193615,
    &quot;sw_long&quot;: -78.688945667963168,
    &quot;sw_lat&quot;: 35.729020942542441,
    &quot;center_long&quot;: -78.679022655614958,
    &quot;center_lat&quot;: 35.736431420327719,
    &quot;rows&quot;: 165,
    &quot;cols&quot;: 179
}
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.access,</i> <i>g.mapsets,</i> <i>g.proj</i> <br/> Environment variables: GRASS_REGION and WIND_OVERRIDE </p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: g.region source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
