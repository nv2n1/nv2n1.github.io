---
title: "netgen(1)"
name: "netgen"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netgen/"
description: "netgen – Automatic 3d tetrahedral mesh generator"
---

<p>netgen – Automatic 3d tetrahedral mesh generator</p> <h2>SYNOPSIS</h2>
<pre><code>netgen [OPTIONS...] [file.geo]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>netgen</b> and <b>bar</b> commands.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
<p><b>netgen</b> is an automatic mesh generation tool for two and three dimensions. Netgen generates triangular or quadrilateral meshes in 2D, and tetrahedral meshes in 3D.</p>
<p>The input for 2D is described by spline curves, and the input for 3D problems is either defined by constructive solid geometries, or by the standard STL file format. Netgen contains modules for mesh optimization and hierarchical mesh refinement. Curved elements are supported of arbitrary order.</p>
<p>Homepage: https://ngsolve.org/</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-geofile=filename</b> </dt> 
<dd>Input geometry file (alternative: netgen filename)</dd> 
<dt><b>-meshfile=filename</b> </dt> 
<dd>Output mesh file</dd> 
<dt><b>-verycoarse</b> <b>-coarse</b> 	 <b>-moderate</b> 	 <b>-fine</b> 	 <b>-veryfine</b> </dt> 
<dd>Automatic mesh-size selection</dd> 
<dt><b>--meshfiletype=type</b> </dt> 
<dd>Filetype of output file, default is netgen file</dd> 
<dt><b>--batchmode</b> 	 </dt> 
<dd>Run in batchmode</dd> 
<dt><b>-V</b> </dt> 
<dd>Print additional information</dd>
</dl> <h2>SEE ALSO</h2>
<p>gmsh (1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Christophe Prud'homme prudhomm@debian.org for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
