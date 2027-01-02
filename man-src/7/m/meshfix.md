---
title: "meshfix(7)"
name: "meshfix"
section: "7"
letter: "m"
url: "/docs/linux/man/7-meshfix/"
description: "meshfix – a surface mesh cleaning and repairing utility"
---

<p>meshfix – a surface mesh cleaning and repairing utility</p> <h2>SYNOPSIS</h2>
<pre><code>meshfix &lt;file1&gt; [&lt;file2&gt;] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Meshfix is a surface mesh repairing and cleaning tool. It was written by Marco Attene, Mirko Windhoff, Axel Thielscher. The details regarding this tool can be found in the below paper</p>
<p>M. Attene - A lightweight approach to repairing digitized polygon meshes. The Visual Computer, 2010. (c) Springer.</p>
<p>Meshfix processes file1 and saves the result to &lt;file1&gt;_fixed.off. An optionally passed file2 is merged with the first one.</p>
<p>Accepted input formats are OFF, PLY and STL.</p> <h2>OPTIONS</h2>
<p>This program accepts the following input parameters:</p>
<dl> 
<dt><b>-a &lt;epsilon_angle&gt;</b></dt> 
<dd>Allowed range: 0 &lt; epsilon_angle &lt; 2, default: 0 (degrees)</dd> 
<dt><b>-j</b></dt> 
<dd>Join 2 biggest components if they overlap, remove the rest.</dd> 
<dt><b>-jc</b></dt> 
<dd>Join the closest pair of components.</dd> 
<dt><b>-h</b>|(--help)</dt> 
<dd>Print this help and exit.</dd> 
<dt><b>--shells &lt;n&gt;</b></dt> 
<dd>Only the n biggest shells are kept.</dd> 
<dt><b>-o &lt;output&gt;</b></dt> 
<dd>Set the output filename (without extension).</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode, don't write much to stdout.</dd> 
<dt><b>-u &lt;steps&gt;</b></dt> 
<dd>Uniform remeshing of the whole mesh, steps &gt; 0</dd> 
<dt><b>--vertices &lt;n&gt;</b></dt> 
<dd>Constrain number of vertices to n (only with -u)</dd> 
<dt><b>--no-clean</b></dt> 
<dd>Don't clean.</dd> 
<dt><b>--smooth &lt;n&gt;</b></dt> 
<dd>Apply n laplacian smoothing steps.</dd> 
<dt><b>-s</b>|(--stl)</dt> 
<dd>Result is saved in STL format instead of OFF.</dd> 
<dt><b>-w</b>|(--wrl)</dt> 
<dd>Result is saved in VRML1.0 format instead of OFF.</dd> 
<dt><b>--fsmesh &lt;n&gt;</b></dt> 
<dd>Result is saved in FreeSurfer format instead of OFF.</dd> 
<dt><b>--xshift &lt;d&gt;</b></dt> 
<dd>Shift x-coordinates of vertices by d when saving output. Only works with --fsmesh; used to deal with small FreeSurfer glitch</dd> 
<dt><b>--msh</b></dt> 
<dd>Result is saved in gmsh format for debugging (including vertex and triangle masks)</dd> 
<dt><b>--cut-outer &lt;d&gt;</b></dt> 
<dd>Remove triangles of 1st that are outside of the 2nd shell.</dd> 
<dt><b>--cut-inner &lt;d&gt;</b></dt> 
<dd>Remove triangles of 1st that are inside of the 2nd shell. Dilate 2nd by d; Fill holes and keep only 1st afterwards.</dd> 
<dt><b>--decouple-inin &lt;d&gt;</b></dt> 
<dd>Treat 1st file as inner, 2nd file as outer component. Resolve overlaps by moving inners triangles inwards.</dd> 
<dt><b>--decouple-outin &lt;d&gt;</b></dt> 
<dd>Treat 1st file as outer, 2nd file as inner component. Resolve overlaps by moving outers triangles inwards.</dd> 
<dt><b>--decouple-outout &lt;d&gt;</b></dt> 
<dd>Treat 1st file as outer, 2nd file as inner component. Resolve overlaps by moving outers triangles outwards. Constrain the min distance between the components &gt; d.</dd> 
<dt><b>--fineTuneIn &lt;d&gt; &lt;n&gt;</b></dt> 
<dd>Used to fine-tune the minimal distance between surfaces A minimal distance d is ensured, and reached in n substeps When using the surfaces for subsequent volume meshing by gmsh this step prevent too flat tetrahedra</dd> 
<dt><b>--fineTuneOut &lt;d&gt; &lt;n&gt;</b></dt> 
<dd>Similar to --fineTuneIn, but ensures minimal distance in the other direction <b>--dilate &lt;d&gt;</b> <b>Dilate the surface by d. d &lt; 0 means shrinking.</b> <b></b><b>--intersect</b> <b>If the mesh contains intersections, return value = 1.</b> <b></b><b>--intersect -o fname.msh</b> <b>If the mesh contains intersections, return value = 1.</b> <b>In addtion, save mesh with highlighted intersections in Gmsh format</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>cgalmesh(7), cgalsurf(7), cgalsimp2(7), cgalpoly(7), cork(7), jmeshlib(7)</p> <h2>AUTHOR</h2>
<p>Marco Attene (attene@ge.imati.cnr.it), Mirko Windhoff, Axel Thielscher and Qianqian Fang (fangqq@gmail.com)</p>
