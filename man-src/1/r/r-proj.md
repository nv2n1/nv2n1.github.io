---
title: "r.proj(1)"
name: "r-proj"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-proj/"
description: "r.proj – Re-projects a raster map from given project to the current project."
---

<p><i></i><b>r.proj</b> - Re-projects a raster map from given project to the current project.</p> <h2>KEYWORDS</h2>
<p>raster, projection, transformation, import</p> <h2>SYNOPSIS</h2>
<p>r.proj r.proj --help r.proj [-lnpg] project=name [mapset=name] [input=name] [dbase=path] [output=name] [method=string] [memory=memory in MB] [resolution=float] format=name [pipeline=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>List raster maps in input mapset and exit</dd> 
<dt><b>-n</b></dt> 
<dd>Do not perform region cropping optimization. See Notes if working with a global latitude-longitude projection</dd> 
<dt><b>-p</b></dt> 
<dd>Print input map’s bounds in the current projection and exit</dd> 
<dt><b>-g</b></dt> 
<dd>Print input map’s bounds in the current projection in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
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
<dt><b>project</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Project (location) containing input raster map <br/> Project name (not path to project)</dd> 
<dt><b>mapset</b>=<i>name</i></dt> 
<dd>Mapset containing input raster map <br/> Default: name of current mapset</dd> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of input raster map to re-project</dd> 
<dt><b>dbase</b>=<i>path</i></dt> 
<dd>Path to GRASS database of input project <br/> Default: path to the current GRASS database</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output raster map (default: same as ’input’)</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Interpolation method to use <br/> Options: <i>nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f, lanczos_f</i> <br/> Default: <i>nearest</i> <br/> <b>nearest</b>: nearest neighbor <br/> <b>bilinear</b>: bilinear interpolation <br/> <b>bicubic</b>: bicubic interpolation <br/> <b>lanczos</b>: lanczos filter <br/> <b>bilinear_f</b>: bilinear interpolation with fallback <br/> <b>bicubic_f</b>: bicubic interpolation with fallback <br/> <b>lanczos_f</b>: lanczos filter with fallback</dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd> 
<dt><b>resolution</b>=<i>float</i></dt> 
<dd>Resolution of output raster map</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>shell</b>: shell script style text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd> 
<dt><b>pipeline</b>=<i>string</i></dt> 
<dd>PROJ pipeline for coordinate transformation</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.proj</i> is used to reproject a raster map from the coordinate reference system (CRS) of the input project into a CRS of a specified project (previously called location). The CRS information is taken from the current PROJ_INFO files, as set and viewed with <i>g.proj</i>.</p> <h3>Introduction</h3> <h3>Map projections</h3>
<p>Map projections are a method of representing information from a curved surface (usually a spheroid) in two dimensions, typically to allow indexing through cartesian coordinates. There are a wide variety of projections, with common ones divided into a number of classes, including cylindrical and pseudo-cylindrical, conic and pseudo-conic, and azimuthal methods, each of which may be conformal, equal-area, or neither.</p>
<p>The particular projection chosen depends on the purpose of the project, and the size, shape and location of the area of interest. For example, normal cylindrical projections are good for maps which are of greater extent east-west than north-south and in equatorial regions, while conic projections are better in mid-latitudes; transverse cylindrical projections are used for maps which are of greater extent north-south than east-west; azimuthal projections are used for polar regions. Oblique versions of any of these may also be used. Conformal projections preserve angular relationships, and better preserve arc-length, while equal-area projections are more appropriate for statistical studies and work in which the amount of material is important.</p>
<p>Projections are defined by precise mathematical relations, so the method of projecting coordinates from a geographic reference frame (latitude-longitude) into a projected cartesian reference frame (eg metres) is governed by these equations. Inverse projections can also be achieved. The public-domain Unix software package <i>PROJ</i> [1] has been designed to perform these transformations, and the user’s manual contains a detailed description of over 100 useful projections. This also includes a programmers library of the projection methods to support other software development.</p>
<p>Thus, converting a vector map - in which objects are located with arbitrary spatial precision - from one projection into another is usually accomplished by a simple two-step process: first the location of all the points in the map are converted from the source through an inverse projection into latitude-longitude, and then through a forward projection into the target. (Of course the procedure will be one-step if either the source or target is in geographic coordinates.)</p>
<p>Converting a raster map, or image, between different projections, however, involves additional considerations. A raster may be considered to represent a sampling of a process at a regular, ordered set of locations. The set of locations that lie at the intersections of a cartesian grid in one projection will not, in general, coincide with the sample points in another projection. Thus, the conversion of raster maps involves an interpolation step in which the values of points at intermediate locations relative to the source grid are estimated.</p> <h3>Reprojecting vector maps within GRASS</h3>
<p>GIS data capture, import and transfer often requires a reprojection step, since the source or client will frequently be in a different CRS to the working CRS.</p>
<p>In some cases it is convenient to do the conversion outside the package, prior to import or after export, using software such as <i>PROJ</i>’s <i>cs2cs</i> [1]. This is an easy method for converting an ASCII file containing a list of coordinate points, since there is no topology to be preserved and <i>cs2cs</i> can be used to process simple lists using a one-line command. The <i>m.proj</i> module provides a handy front end to cs2cs.</p>
<p>Vector maps is generally more complex, as parts of the data stored in the files will describe topology, and not just coordinates. In GRASS the <i>v.proj</i> module is provided to reproject vector maps, transferring topology and attributes as well as node coordinates. This program uses the CRS definition and parameters which are stored in the PROJ_INFO and PROJ_UNITS files in the PERMANENT mapset directory for every GRASS project.</p> <h3>Design of r.proj</h3>
<p>As discussed briefly above, the fundamental step in reprojecting a raster is resampling the source grid at locations corresponding to the intersections of a grid in the target CRS. The basic procedure for accomplishing this, therefore, is as follows:</p>
<p><i>r.proj</i> converts a map to a new CRS. It reads a map from a different project, reprojects it and writes it out to the current project. The reprojected data is resampled with one of four different methods: nearest neighbor, bilinear, bicubic interpolation or lanczos.</p>
<p>The <b>method=nearest</b> method, which performs a nearest neighbor assignment, is the fastest of the three resampling methods. It is primarily used for categorical data such as a land use classification, since it will not change the values of the data cells. The <b>method=bilinear</b> method determines the new value of the cell based on a weighted distance average of the 4 surrounding cells in the input map. The <b>method=bicubic</b> method determines the new value of the cell based on a weighted distance average of the 16 surrounding cells in the input map. The <b>method=lanczos</b> method determines the new value of the cell based on a weighted distance average of the 25 surrounding cells in the input map. Compared to bicubic, lanczos puts a higher weight on cells close to the center and a lower weight on cells away from the center, resulting in slightly better contrast.</p>
<p>The bilinear, bicubic and lanczos interpolation methods are most appropriate for continuous data and cause some smoothing. The amount of smoothing decreases from bilinear to bicubic to lanczos. These options should not be used with categorical data, since the cell values will be altered.</p>
<p>In the bilinear, bicubic and lanczos methods, if any of the surrounding cells used to interpolate the new cell value are NULL, the resulting cell will be NULL, even if the nearest cell is not NULL. This will cause some thinning along NULL borders, such as the coasts of land areas in a DEM. The <b>bilinear_f</b>, <b>bicubic_f</b> and <b>lanczos_f</b> interpolation methods can be used if thinning along NULL edges is not desired. These methods &quot;fall back&quot; to simpler interpolation methods along NULL borders. That is, from lanczos to bicubic to bilinear to nearest.</p>
<p>If nearest neighbor assignment is used, the output map has the same raster format as the input map. If any of the interpolations is used, the output map is written as floating point.</p>
<p>Note that, following normal GRASS conventions, the coverage and resolution of the resulting grid is set by the current region settings, which may be adjusted using <i>g.region</i>. The target raster will be relatively unbiased for all cases if its grid has a similar resolution to the source, so that the resampling/interpolation step is only a local operation. If the resolution is changed significantly, then the behaviour of the generalisation or refinement will depend on the model of the process being represented. This will be very different for categorical versus numerical data. Note that three methods for the local interpolation step are provided.</p>
<p><i>r.proj</i> supports general datum transformations, making use of the <i>PROJ</i> co-ordinate system translation library.</p> <h2>NOTES</h2>
<p>If <b>output</b> is not specified it is set to be the same as input map name. <br/> If <b>mapset</b> is not specified, its name is assumed to be the same as the current mapset’s name. <br/> If <b>dbase</b> is not specified it is assumed to be the current database. The user only has to specify <b>dbase</b> if the source project is stored in another separate GRASS database.</p>
<p>To avoid excessive time consumption when reprojecting a map the region and resolution of the target project should be set appropriately beforehand.</p>
<p>A simple way to do this is to check the projected bounds of the input map in the current project’s CRS using the <b>-p</b> flag. The <b>-g</b> flag reports the same thing, but in a form which can be directly cut and pasted into a <i>g.region</i> command. After setting the region in that way you might check the cell resolution with &quot;<i>g.region -p</i>&quot; then snap it to a regular grid with <i>g.region</i>’s <b>-a</b> flag. E.g. g.region -a res=5 -p. Note that this is just a rough guide.</p>
<p>A more involved, but more accurate, way to do this is to generate a vector &quot;box&quot; map of the region in the source project using <i>v.in.region -d</i>. This &quot;box&quot; map is then reprojected into the target project with <i>v.proj</i>. Next the region in the target project is set to the extent of the new vector map with <i>g.region</i> along with the desired raster resolution (<i>g.region -m</i> can be used in Latitude/Longitude projects to measure the geodetic length of a pixel). <i>r.proj</i> is then run for the raster map the user wants to reproject. In this case a little preparation goes a long way.</p>
<p>When reprojecting whole-world maps the user should disable map-trimming with the <b>-n</b> flag. Trimming is not useful here because the module has the whole map in memory anyway. Besides that, world &quot;edges&quot; are hard (or impossible) to find in CRSs other than latitude-longitude so results may be odd with trimming.</p> <h2>EXAMPLES</h2> <h3>Inline method</h3>
<p>With GRASS running in the destination project use the <b>-g</b> flag to show the input map’s bounds once reprojected into the current working CRS, then use that to set the region bounds before performing the reprojection: <br/>
</p>
<pre># calculate where output map will be
r.proj input=elevation project=ll_wgs84 mapset=user1 -p
Source cols: 8162
Source rows: 12277
Local north: -4265502.30382993
Local south: -4473453.15255565
Local west: 14271663.19157564
Local east: 14409956.2693866
# same calculation, but in a form which can be cut and pasted into a g.region call
r.proj input=elevation project=ll_wgs84 mapset=user1 -g
n=-4265502.30382993 s=-4473453.15255565 w=14271663.19157564 e=14409956.2693866 rows=12277 cols=8162
g.region n=-4265502.30382993 s=-4473453.15255565 \
  w=14271663.19157564 e=14409956.2693866 rows=12277 cols=8162 -p
projection: 99 (Mercator)
zone:       0
datum:      wgs84
ellipsoid:  wgs84
north:      -4265502.30382993
south:      -4473453.15255565
west:       14271663.19157564
east:       14409956.2693866
nsres:      16.93824621
ewres:      16.94352828
rows:       12277
cols:       8162
cells:      100204874
# round resolution to something cleaner
g.region res=17 -a -p
projection: 99 (Mercator)
zone:       0
datum:      wgs84
ellipsoid:  wgs84
north:      -4265487
south:      -4473465
west:       14271653
east:       14409965
nsres:      17
ewres:      17
rows:       12234
cols:       8136
cells:      99535824
# finally, perform the reprojection
r.proj input=elevation project=ll_wgs84 mapset=user1 memory=800
</pre> <h3>v.in.region method</h3>
<pre># In the source project, use v.in.region to generate a bounding box around the
# region of interest:
v.in.region -d output=bounds type=area
# Now switch to the target project and import the vector bounding box
# (you can run v.proj -l to get a list of vector maps in the source project):
v.proj input=bounds project=source_project_name output=bounds_reprojected
# Set the region in the target project with that of the newly-imported vector
# bounds map, and align the resolution to the desired cell resolution of the
# final, reprojected raster map:
g.region vector=bounds_reprojected res=5 -a
# Now reproject the raster into the target project
r.proj input=elevation.dem output=elevation.dem.reproj \
  project=source_project_name mapset=PERMANENT res=5 method=bicubic
</pre> <h2>REFERENCES</h2>
<dl> 
<dt><b>1</b></dt> 
<dd>Evenden, G.I. (1990) Cartographic projection procedures for the UNIX environment - a user’s manual. USGS Open-File Report 90-284 (OF90-284.pdf) See also there: Interim Report and 2nd Interim Report on Release 4, Evenden 1994).</dd> 
<dt><b>2</b></dt> 
<dd>Richards, John A. (1993), Remote Sensing Digital Image Analysis, Springer-Verlag, Berlin, 2nd edition.</dd>
</dl>
<p>PROJ: Projection/datum support library</p>
<p><b>Further reading</b></p> <ul> <li>ASPRS Grids and Datum</li> <li>Projections Transform List (PROJ)</li> <li>Coordinate operations by PROJ (projections, conversions, transformations, pipeline operator)</li> <li>MapRef - The Collection of Map Projections and Reference Systems for Europe</li> <li>Information and Service System for European Coordinate Reference Systems - CRS</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>g.proj,</i> <i>i.rectify,</i> <i>m.proj,</i> <i>r.support,</i> <i>r.stats,</i> <i>v.proj,</i> <i>v.in.region</i> <i></i></p>
<p>The ’gdalwarp’ and ’gdal_translate’ utilities are available from the GDAL project.</p> <h2>AUTHORS</h2>
<p>Martin Schroeder, University of Heidelberg, Germany <br/> Man page text from S.J.D. Cox, AGCRC, CSIRO Exploration &amp; Mining, Nedlands, WA <br/> Updated by Morten Hulden <br/> Datum transformation support and cleanup by Paul Kelly <br/> Support of PROJ5+ by Markus Metz, mundialis</p> <h2>SOURCE CODE</h2>
<p>Available at: r.proj source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
