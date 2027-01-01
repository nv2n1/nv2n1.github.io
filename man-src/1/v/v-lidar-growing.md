---
title: "v.lidar.growing(1)"
name: "v-lidar-growing"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-lidar-growing/"
description: "v.lidar.growing – Building contour determination and Region Growing algorithm for determining the building inside"
---

<p><i></i><b>v.lidar.growing</b> - Building contour determination and Region Growing algorithm for determining the building inside</p> <h2>KEYWORDS</h2>
<p>vector, LIDAR</p> <h2>SYNOPSIS</h2>
<p>v.lidar.growing v.lidar.growing --help v.lidar.growing input=name output=name first=name [tj=float] [td=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input vector map <br/> Input vector (v.lidar.edgedetection output)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>first</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the first pulse vector map</dd> 
<dt><b>tj</b>=<i>float</i></dt> 
<dd>Threshold for cell object frequency in region growing <br/> Default: <i>0.2</i></dd> 
<dt><b>td</b>=<i>float</i></dt> 
<dd>Threshold for double pulse in region growing <br/> Default: <i>0.6</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.lidar.growing</i> is the second of three steps to filter LiDAR data. The filter aims to recognize and extract attached and detached object (such as buildings, bridges, power lines, trees, etc.) in order to create a Digital Terrain Model. <br/> The modules identifies which is the internal area of every object on a LiDAR point surface. The classification categories from <i>v.lidar.edgedetection</i> are now rasterized. For each cell, it is evaluated if it (the cell) contains a point with double impulse (difference between the first and last pulse greater than a given threshold). Starting from cells classified as OBJECT and with only one pulse all linked cells are selected and a convex hull algorithm is applied to them. Simultaneously, the mean of the corresponding heights (mean edge height) are computed. Points inside the convex hull are classified as OBJECT if their height is greater than or equal to the previously mean computed edge height. This last step is done only in case of high planimetric resolution.</p> <h2>NOTES</h2>
<p>The input data should be the output result of the <i>v.lidar.edgedetection</i>, module. Otherwise, it goes to error! The output of this module will be the input of <i>v.lidar.correction</i> module. The output will be a vector map which points are pre-classified as: <br/> TERRAIN SINGLE PULSE (cat = 1, layer = 2) <br/> TERRAIN DOUBLE PULSE (cat = 2, layer = 2) <br/> OBJECT SINGLE PULSE (cat = 3, layer = 2) <br/> OBJECT DOUBLE PULSE (cat = 4, layer = 2) <br/> The final result of the whole procedure (<i>v.lidar.edgedetection</i>, <i>v.lidar.growing</i>, <i>v.lidar.correction</i>) will be a point classification in the same categories as above.</p> <h2>EXAMPLES</h2> <h3>Basic region growing procedure</h3>
<pre>v.lidar.growing input=edge output=growing first=firstpulse
</pre> <h2>REFERENCES</h2>
<p>Antolin, R. et al., 2006. Digital terrain models determination by LiDAR technology: Po basin experimentation. Bolletino di Geodesia e Scienze Affini, anno LXV, n. 2, pp. 69-89.</p>
<p>Brovelli M. A., Cannata M., Longoni U.M., 2004. LIDAR Data Filtering and DTM Interpolation Within GRASS, Transactions in GIS, April 2004, vol. 8, iss. 2, pp. 155-174(20), Blackwell Publishing Ltd.</p>
<p>Brovelli M. A., Cannata M., 2004. Digital Terrain model reconstruction in urban areas from airborne laser scanning data: the method and an example for Pavia (Northern Italy). Computers and Geosciences 30 (2004) pp.325-331</p>
<p>Brovelli M. A. and Longoni U.M., 2003. Software per il filtraggio di dati LIDAR, Rivista dell?Agenzia del Territorio, n. 3-2003, pp. 11-22 (ISSN 1593-2192).</p>
<p>Brovelli M. A., Cannata M. and Longoni U.M., 2002. DTM LIDAR in area urbana, Bollettino SIFET N.2, pp. 7-26.</p>
<p>Performances of the filter can be seen in the ISPRS WG III/3 Comparison of Filters report by Sithole, G. and Vosselman, G., 2003.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.lidar.edgedetection,</i> <i>v.lidar.correction,</i> <i>v.surf.bspline,</i> <i>v.surf.rst,</i> <i>v.in.pdal,</i> <i>v.in.ascii</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original version of program in GRASS 5.4: <br/> Maria Antonia Brovelli, Massimiliano Cannata, Ulisse Longoni and Mirko Reguzzoni</p>
<p>Update for GRASS 6.X: <br/> Roberto Antolin and Gonzalo Moreno</p> <h2>SOURCE CODE</h2>
<p>Available at: v.lidar.growing source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
