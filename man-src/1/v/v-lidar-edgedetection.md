---
title: "v.lidar.edgedetection(1)"
name: "v-lidar-edgedetection"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-lidar-edgedetection/"
description: "v.lidar.edgedetection – Detects the object’s edges from a LIDAR data set."
---

<p><i></i><b>v.lidar.edgedetection</b> - Detects the object’s edges from a LIDAR data set.</p> <h2>KEYWORDS</h2>
<p>vector, LIDAR, edges</p> <h2>SYNOPSIS</h2>
<p>v.lidar.edgedetection v.lidar.edgedetection --help v.lidar.edgedetection [-e] input=name output=name [ew_step=float] [ns_step=float] [lambda_g=float] [tgh=float] [tgl=float] [theta_g=float] [lambda_r=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Estimate point density and distance and quit <br/> Estimate point density and distance in map units for the input vector points within the current region extents and quit</dd> 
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
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>ew_step</b>=<i>float</i></dt> 
<dd>Length of each spline step in the east-west direction <br/> Default: 4 * east-west resolution</dd> 
<dt><b>ns_step</b>=<i>float</i></dt> 
<dd>Length of each spline step in the north-south direction <br/> Default: 4 * north-south resolution</dd> 
<dt><b>lambda_g</b>=<i>float</i></dt> 
<dd>Regularization weight in gradient evaluation <br/> Default: <i>0.01</i></dd> 
<dt><b>tgh</b>=<i>float</i></dt> 
<dd>High gradient threshold for edge classification <br/> Default: <i>6</i></dd> 
<dt><b>tgl</b>=<i>float</i></dt> 
<dd>Low gradient threshold for edge classification <br/> Default: <i>3</i></dd> 
<dt><b>theta_g</b>=<i>float</i></dt> 
<dd>Angle range for same direction detection <br/> Default: <i>0.26</i></dd> 
<dt><b>lambda_r</b>=<i>float</i></dt> 
<dd>Regularization weight in residual evaluation <br/> Default: <i>2</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.lidar.edgedetection</i> is the first of three steps to filter LiDAR data. The filter aims to recognize and extract attached and detached object (such as buildings, bridges, power lines, trees, etc.) in order to create a Digital Terrain Model.</p>
<p>In particular, this module detects the edge of each single feature over the terrain surface of a LIDAR point surface. First of all, a bilinear spline interpolation with a Tychonov regularization parameter is performed. The gradient is minimized and the low Tychonov regularization parameter brings the interpolated functions as close as possible to the observations. Bicubic spline interpolation with Tychonov regularization is then performed. However, now the curvature is minimized and the regularization parameter is set to a high value. For each point, an interpolated value is computed from the bicubic surface and an interpolated gradient is computed from the bilinear surface. At each point the gradient magnitude and the direction of the edge vector are calculated, and the residual between interpolated and observed values is computed. Two thresholds are defined on the gradient, a high threshold <b>tgh</b> and a low one <b>tgl</b>. For each point, if the gradient magnitude is greater than or equal to the high threshold and its residual is greater than or equal to zero, it is labeled as an EDGE point. Similarly a point is labeled as being an EDGE point if the gradient magnitude is greater than or equal to the low threshold, its residual is greater than or equal to zero, and the gradient to two of eight neighboring points is greater than the high threshold. Other points are classified as TERRAIN.</p>
<p>The length (in mapping units) of each spline step is defined by <b>ew_step</b> for the east-west direction and <b>ns_step</b> for the north-south direction.</p>
<p>The output will be a vector map in which points has been classified as TERRAIN, EDGE or UNKNOWN. This vector map should be the input of <i>v.lidar.growing</i> module.</p> <h2>NOTES</h2>
<p>In this module, an external table will be created which will be useful for the next module of the procedure of LiDAR data filtering. In this table the interpolated height values of each point will be recorded. Also points in the output vector map will be classified as: <br/>
</p>
<pre>TERRAIN (cat = 1, layer = 1)
EDGE (cat = 2, layer = 1)
UNKNOWN (cat = 3, layer = 1)
</pre>
<p>The final result of the whole procedure (<i>v.lidar.edgedetection</i>, <i>v.lidar.growing</i>, <i>v.lidar.correction</i>) will be a point classification in four categories: <br/>
</p>
<pre>TERRAIN SINGLE PULSE (cat = 1, layer = 2)
TERRAIN DOUBLE PULSE (cat = 2, layer = 2)
OBJECT SINGLE PULSE (cat = 3, layer = 2)
OBJECT DOUBLE PULSE (cat = 4, layer = 2)
</pre> <h2>EXAMPLES</h2> <h3>Basic edge detection</h3>
<pre># last return points
v.lidar.edgedetection input=vector_last output=edge ew_step=8 ns_step=8 lambda_g=0.5
</pre> <h3>Complete workflow</h3>
<pre># region settings (using an existing raster)
g.region raster=elev_lid792_1m
# import
v.in.pdal -r input=points.las output=points
v.in.pdal -r input=points.las output=points_first return_filter=first
# detection
v.lidar.edgedetection input=points output=edge ew_step=8 ns_step=8 lambda_g=0.5
v.lidar.growing input=edge output=growing first=points_first
v.lidar.correction input=growing output=correction terrain=only_terrain
# visualization of selected points
# zoom somewhere first, to make it faster
d.rast map=orthophoto
d.vect map=correction layer=2 cats=2,3,4 color=red size=0.25
d.vect map=correction layer=2 cats=1 color=0:128:0 size=0.5
# interpolation (this may take some time)
v.surf.rst input=only_terrain elevation=terrain
# get object points for 3D visualization
v.extract input=correction layer=2 cats=2,3,4 output=objects
</pre>
<p><i>Figure 1: Example output from complete workflow (red: objects, green: terrain)</i></p>
<p><i></i> <i>Figure 2: 3D visualization of filtered object points (red)</i> <i>and terrain created from terrain points (gray)</i> <i></i></p> <h2>REFERENCES</h2> <ul> <li>Antolin, R. et al., 2006. Digital terrain models determination by LiDAR technology: Po basin experimentation. Bolletino di Geodesia e Scienze Affini, anno LXV, n. 2, pp. 69-89.</li> <li>Brovelli M. A., Cannata M., Longoni U.M., 2004. LIDAR Data Filtering and DTM Interpolation Within GRASS, Transactions in GIS, April 2004, vol. 8, iss. 2, pp. 155-174(20), Blackwell Publishing Ltd.</li> <li>Brovelli M. A., Cannata M., 2004. Digital Terrain model reconstruction in urban areas from airborne laser scanning data: the method and an example for Pavia (Northern Italy). Computers and Geosciences 30 (2004) pp.325-331</li> <li>Brovelli M. A. and Longoni U.M., 2003. Software per il filtraggio di dati LIDAR, Rivista dell’Agenzia del Territorio, n. 3-2003, pp. 11-22 (ISSN 1593-2192).</li> <li>Brovelli M. A., Cannata M. and Longoni U.M., 2002. DTM LIDAR in area urbana, Bollettino SIFET N.2, pp. 7-26.</li> <li>Performances of the filter can be seen in the ISPRS WG III/3 Comparison of Filters report by Sithole, G. and Vosselman, G., 2003.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>v.lidar.growing,</i> <i>v.lidar.correction,</i> <i>v.surf.bspline,</i> <i>v.surf.rst,</i> <i>v.in.pdal,</i> <i>v.in.ascii</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original version of program in GRASS 5.4: <br/> Maria Antonia Brovelli, Massimiliano Cannata, Ulisse Longoni and Mirko Reguzzoni <br/> Update for GRASS 6.X: <br/> Roberto Antolin and Gonzalo Moreno</p> <h2>SOURCE CODE</h2>
<p>Available at: v.lidar.edgedetection source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
