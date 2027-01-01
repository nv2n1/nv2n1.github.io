---
title: "v.rectify(1)"
name: "v-rectify"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-rectify/"
description: "v.rectify – Rectifies a vector by computing a coordinate transformation for each object in the vector based on the control points."
---

<p><i></i><b>v.rectify</b> - Rectifies a vector by computing a coordinate transformation for each object in the vector based on the control points.</p> <h2>KEYWORDS</h2>
<p>vector, rectify, level1, geometry</p> <h2>SYNOPSIS</h2>
<p>v.rectify v.rectify --help v.rectify [-3orb] input=name output=name [group=name] [points=name] [rmsfile=name] [order=integer] [separator=character] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-3</b></dt> 
<dd>Perform 3D transformation</dd> 
<dt><b>-o</b></dt> 
<dd>Perform orthogonal 3D transformation</dd> 
<dt><b>-r</b></dt> 
<dd>Print RMS errors <br/> Print RMS errors and exit without rectifying the input map</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Advantageous when handling a large number of points</dd> 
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
<dt><b>group</b>=<i>name</i></dt> 
<dd>Name of input imagery group</dd> 
<dt><b>points</b>=<i>name</i></dt> 
<dd>Name of input file with control points</dd> 
<dt><b>rmsfile</b>=<i>name</i></dt> 
<dd>Name of output file with RMS errors (if omitted or ’-’ output to stdout</dd> 
<dt><b>order</b>=<i>integer</i></dt> 
<dd>Rectification polynomial order (1-3) <br/> Options: <i>1-3</i> <br/> Default: <i>1</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator for RMS report <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.rectify</i> uses control points to calculate a 2D or 3D transformation matrix based on a first, second, or third order polynomial and then converts x,y(, z) coordinates to standard map coordinates for each object in the vector map. The result is a vector map with a transformed coordinate system (i.e., a different coordinate system than before it was rectified).</p>
<p>The <i>-o</i> flag enforces orthogonal rotation (currently for 3D only) where the axes remain orthogonal to each other, e.g. a cube with right angles remains a cube with right angles after transformation. This is not guaranteed even with affine (1st order) 3D transformation.</p>
<p>Great care should be taken with the placement of Ground Control Points. For 2D transformation, the control points must not lie on a line, instead 3 of the control points must form a triangle. For 3D transformation, the control points must not lie on a plane, instead 4 of the control points must form a triangular pyramid. It is recommended to investigate RMS errors and deviations of the Ground Control Points prior to transformation.</p>
<p>2D Ground Control Points can be identified in <i>g.gui.gcp</i>.</p>
<p>3D Ground Control Points must be provided in a text file with the <b>points</b> option. The 3D format is equivalent to the format for 2D ground control points with an additional third coordinate: <br/>
</p>
<pre> x y z east north height status
</pre><p>where <i>x, y, z</i> are source coordinates, <i>east, north, height</i> are target coordinates and status (0 or 1) indicates whether a given point should be used. Numbers must be separated by space and must use a point (.) as decimal separator.</p><p>If no <b>group</b> is given, the rectified vector will be written to the current mapset. If a <b>group</b> is given and a target has been set for this group with <i>i.target</i>, the rectified vector will be written to the target project and mapset.</p> <h3>Coordinate transformation and RMSE</h3>
<p>The desired order of transformation (1, 2, or 3) is selected with the <b>order</b> option. If the <b>-r</b> flag is given, <i>v.rectify</i> will calculate the Root Mean Square Error (RMSE) and print out statistics in tabular format. The last row gives a summary with the first column holding the number of active points, followed by average deviations for each dimension and both forward and backward transformation and finally forward and backward overall RMSE.</p> <h3>2D linear affine transformation (1st order transformation)</h3>
<p>x’ = a1 + b1 * x + c1 * y <br/> y’ = a2 + b2 * x + c2 * y</p> <h3>3D linear affine transformation (1st order transformation)</h3>
<p>x’ = a1 + b1 * x + c1 * y + d1 * z <br/> y’ = a2 + b2 * x + c2 * y + d2 * z <br/> z’ = a3 + b3 * x + c3 * y + d3 * z The a,b,c,d coefficients are determined by least squares regression based on the control points entered. This transformation applies scaling, translation and rotation. It is NOT a general purpose rubber-sheeting, nor is it ortho-photo rectification using a DEM, not second order polynomial, etc. It can be used if (1) you have geometrically correct data, and (2) the terrain or camera distortion effect can be ignored.</p> <h3>Polynomial Transformation Matrix (2nd, 3d order transformation)</h3>
<p><i>v.rectify</i> uses a first, second, or third order transformation matrix to calculate the registration coefficients. The minimum number of control points required for a 2D transformation of the selected order (represented by n) is <br/> ((n + 1) * (n + 2) / 2) or 3, 6, and 10 respectively. For a 3D transformation of first, second, or third order, the minimum number of required control points is 4, 10, and 20, respectively. It is strongly recommended that more than the minimum number of points be identified to allow for an overly-determined transformation calculation which will generate the Root Mean Square (RMS) error values for each included point. The polynomial equations are determined using a modified Gaussian elimination method.</p> <h2>SEE ALSO</h2>
<p>The GRASS 4 <i></i> <i>Image</i> <i>Processing manual</i></p>
<p><i></i> <i>g.gui.gcp,</i> <i>i.group,</i> <i>i.rectify,</i> <i>i.target,</i> <i>m.transform,</i> <i>r.proj,</i> <i>v.proj,</i> <i>v.transform</i> <i></i> <br/> <i></i> <i>Manage Ground Control Points</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Metz</p>
<p>based on i.rectify</p> <h2>SOURCE CODE</h2>
<p>Available at: v.rectify source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
