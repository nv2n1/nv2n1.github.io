---
title: "v.lidar.correction(1)"
name: "v-lidar-correction"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-lidar-correction/"
description: "v.lidar.correction – Corrects the v.lidar.growing output. It is the last of the three algorithms for LIDAR filtering."
---

<p><i></i><b>v.lidar.correction</b> - Corrects the v.lidar.growing output. It is the last of the three algorithms for LIDAR filtering.</p> <h2>KEYWORDS</h2>
<p>vector, LIDAR</p> <h2>SYNOPSIS</h2>
<p>v.lidar.correction v.lidar.correction --help v.lidar.correction [-e] input=name output=name terrain=name [ew_step=float] [ns_step=float] [lambda_c=float] [tch=float] [tcl=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input vector map <br/> Input observation vector map name (v.lidar.growing output)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output classified vector map name</dd> 
<dt><b>terrain</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output only ’terrain’ points vector map</dd> 
<dt><b>ew_step</b>=<i>float</i></dt> 
<dd>Length of each spline step in the east-west direction <br/> Default: 25 * east-west resolution</dd> 
<dt><b>ns_step</b>=<i>float</i></dt> 
<dd>Length of each spline step in the north-south direction <br/> Default: 25 * north-south resolution</dd> 
<dt><b>lambda_c</b>=<i>float</i></dt> 
<dd>Regularization weight in reclassification evaluation <br/> Default: <i>1</i></dd> 
<dt><b>tch</b>=<i>float</i></dt> 
<dd>High threshold for object to terrain reclassification <br/> Default: <i>2</i></dd> 
<dt><b>tcl</b>=<i>float</i></dt> 
<dd>Low threshold for terrain to object reclassification <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.lidar.correction</i> is the last of three steps to filter LiDAR data. The filter aims to recognize and extract attached and detached object (such as buildings, bridges, power lines, trees, etc.) in order to create a Digital Terrain Model. <br/> The module, which could be iterated several times, makes a comparison between the LiDAR observations and a bilinear spline interpolation with a Tychonov regularization parameter performed on the TERRAIN SINGLE PULSE points only. The gradient is minimized by the regularization parameter. Analysis of the residuals between the observations and the interpolated values results in four cases (the next classification is referred to that of the v.lidar.growing output vector): <br/> <b>a)</b> Points classified as TERRAIN differing more than a threshold value are interpreted and reclassified as OBJECT, for both single and double pulse points. <br/> <b>b)</b> Points classified as OBJECT and closed enough to the interpolated surface are interpreted and reclassified as TERRAIN, for both single and double pulse points.</p>
<p>The length (in mapping units) of each spline step is defined by <b>ew_step</b> for the east-west direction and <b>ns_step</b> for the north-south direction.</p> <h2>NOTES</h2>
<p>The input should be the output of <i>v.lidar.growing</i> module or the output of this <i>v.lidar.correction</i> itself. That means, this module could be applied more times (although, two are usually enough) for a better filter solution. The outputs are a vector map with a final point classification as as TERRAIN SINGLE PULSE, TERRAIN DOUBLE PULSE, OBJECT SINGLE PULSE or OBJECT DOUBLE PULSE; and an vector map with only the points classified as TERRAIN SINGLE PULSE or TERRAIN DOUBLE PULSE. The final result of the whole procedure (<i>v.lidar.edgedetection</i>, <i>v.lidar.growing</i>, <i>v.lidar.correction</i>) will be a point classification in four categories: <br/> TERRAIN SINGLE PULSE (cat = 1, layer = 2) <br/> TERRAIN DOUBLE PULSE (cat = 2, layer = 2) <br/> OBJECT SINGLE PULSE (cat = 3, layer = 2) <br/> OBJECT DOUBLE PULSE (cat = 4, layer = 2)</p> <h2>EXAMPLES</h2> <h3>Basic correction procedure</h3>
<pre>v.lidar.correction input=growing output=correction out_terrain=only_terrain
</pre> <h3>Second correction procedure</h3>
<pre>v.lidar.correction input=correction output=correction_bis terrain=only_terrain_bis
</pre> <h2>REFERENCES</h2>
<p>Antolin, R. et al., 2006. Digital terrain models determination by LiDAR technology: Po basin experimentation. Bolletino di Geodesia e Scienze Affini, anno LXV, n. 2, pp. 69-89. <br/> Brovelli M. A., Cannata M., Longoni U.M., 2004. LIDAR Data Filtering and DTM Interpolation Within GRASS, Transactions in GIS, April 2004, vol. 8, iss. 2, pp. 155-174(20), Blackwell Publishing Ltd. <br/> Brovelli M. A., Cannata M., 2004. Digital Terrain model reconstruction in urban areas from airborne laser scanning data: the method and an example for Pavia (Northern Italy). Computers and Geosciences 30 (2004) pp.325-331 <br/> Brovelli M. A. and Longoni U.M., 2003. Software per il filtraggio di dati LIDAR, Rivista dell’Agenzia del Territorio, n. 3-2003, pp. 11-22 (ISSN 1593-2192). <br/> Brovelli M. A., Cannata M. and Longoni U.M., 2002. DTM LIDAR in area urbana, Bollettino SIFET N.2, pp. 7-26. <br/> Performances of the filter can be seen in the ISPRS WG III/3 Comparison of Filters report by Sithole, G. and Vosselman, G., 2003.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.lidar.edgedetection,</i> <i>v.lidar.growing,</i> <i>v.surf.bspline,</i> <i>v.surf.rst,</i> <i>v.in.pdal,</i> <i>v.in.ascii</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original version of program in GRASS 5.4: <br/> Maria Antonia Brovelli, Massimiliano Cannata, Ulisse Longoni and Mirko Reguzzoni <br/> Update for GRASS 6.X: <br/> Roberto Antolin and Gonzalo Moreno</p> <h2>SOURCE CODE</h2>
<p>Available at: v.lidar.correction source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
