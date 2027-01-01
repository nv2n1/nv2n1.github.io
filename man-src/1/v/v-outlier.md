---
title: "v.outlier(1)"
name: "v-outlier"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-outlier/"
description: "v.outlier – Removes outliers from vector point data."
---

<p><i></i><b>v.outlier</b> - Removes outliers from vector point data.</p> <h2>KEYWORDS</h2>
<p>vector, statistics, extract, select, filter, LIDAR</p> <h2>SYNOPSIS</h2>
<p>v.outlier v.outlier --help v.outlier [-e] input=name output=name outlier=name [qgis=name] [ew_step=float] [ns_step=float] [lambda=float] [threshold=float] [filter=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Estimate point density and distance <br/> Estimate point density and distance for the input vector points within the current region extends and quit</dd> 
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
<dt><b>outlier</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output outlier vector map</dd> 
<dt><b>qgis</b>=<i>name</i></dt> 
<dd>Name for vector map for visualization in QGIS</dd> 
<dt><b>ew_step</b>=<i>float</i></dt> 
<dd>Length of each spline step in the east-west direction <br/> Default: 10 * east-west resolution</dd> 
<dt><b>ns_step</b>=<i>float</i></dt> 
<dd>Length of each spline step in the north-south direction <br/> Default: 10 * north-south resolution</dd> 
<dt><b>lambda</b>=<i>float</i></dt> 
<dd>Tykhonov regularization weight <br/> Default: <i>0.1</i></dd> 
<dt><b>threshold</b>=<i>float</i></dt> 
<dd>Threshold for the outliers <br/> Default: <i>50</i></dd> 
<dt><b>filter</b>=<i>string</i></dt> 
<dd>Filtering option <br/> Options: <i>both, positive, negative</i> <br/> Default: <i>both</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.outlier</i> removes outliers in a 3D point cloud. By default, the outlier identification is done by a bicubic spline interpolation of the observation with a high regularization parameter and a low resolution in south-north and east-west directions. Those points that differ in an absolute value more than the given threshold from a fixed value, reckoned from its surroundings by the interpolation, are considered as an outlier, and hence are removed.</p>
<p>The <i>filter</i> option specifies if all outliers will be removed (default), or only positive or only negative outliers. Filtering out only positive outliers can be useful to filter out vegetation returns (e.g. from forest canopies) from LIDAR point clouds, in order to extract digital terrain models (DTMs). Filtering out only negative outliers can be useful to estimate vegetation height.</p>
<p>There is a flag to create a vector that can be visualized in QGIS. That means that topology is built and the z coordinate is considered as a category.</p> <h2>EXAMPLES</h2> <h3>Basic outlier removal</h3>
<pre>v.outlier input=vector_map output=vector_output outlier=vector_outlier thres_O=25
</pre>
<p>In this case, a basic outlier removal is done with a threshold of 25 m.</p> <h3>Basic outlier removal</h3>
<pre>v.outlier input=vector_map output=vector_output outlier=vector_outlier qgis=vector_qgis
</pre>
<p>Now, the outlier removal uses the default threshold and there is also an output vector available for visualization in QGIS (http://www.qgis.org).</p> <h3>North Carolina dataset example</h3>
<pre>v.outlier input=elev_lid792_bepts output=elev_lid792_bepts_nooutliers \
  outlier=elev_lid792_bepts_outliers ew_step=5 ns_step=5 thres_o=0.1
</pre> <h2>NOTES</h2>
<p>This module is designed to work with LIDAR data, so not topology is built but in the QGIS output.</p> <h2>SEE ALSO</h2>
<p><i>v.surf.bspline</i></p> <h2>AUTHORS</h2>
<p>Original version of the program in GRASS 5.4: <br/> Maria Antonia Brovelli, Massimiliano Cannata, Ulisse Longoni and Mirko Reguzzoni <br/> Updates for GRASS 6: <br/> Roberto Antolin</p> <h2>SOURCE CODE</h2>
<p>Available at: v.outlier source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
