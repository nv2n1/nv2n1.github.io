---
title: "plw3d(3)"
name: "plw3d"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plw3d/"
description: "plw3d – Configure the transformations required for projecting a 3D surface on a 2D window"
---

<p><b>plw3d</b> - Configure the transformations required for projecting a 3D surface on a 2D window</p> <h2>SYNOPSIS</h2>
<pre><code>plw3d(basex, basey, height, xmin, xmax, ymin, ymax, zmin, zmax, alt, az)</code></pre><h2>DESCRIPTION</h2>
<p>Configure the transformations required for projecting a 3D surface on an existing 2D window. Those transformations (see the PLplot documentation) are done to a rectangular cuboid enclosing the 3D surface which has its limits expressed in 3D world coordinates and also normalized 3D coordinates (used for interpreting the altitude and azimuth of the viewing angle). The transformations consist of the linear transform from 3D world coordinates to normalized 3D coordinates, and the 3D rotation of normalized coordinates required to align the pole of the new 3D coordinate system with the viewing direction specified by altitude and azimuth so that x and y of the surface elements in that transformed coordinate system are the projection of the 3D surface with given viewing direction on the 2D window.</p>
<p>The enclosing rectangular cuboid for the surface plot is defined by <i>xmin</i>, <i>xmax</i>, <i>ymin</i>, <i>ymax</i>, <i>zmin</i> and <i>zmax</i> in 3D world coordinates. It is mapped into the same rectangular cuboid with normalized 3D coordinate sizes of <i>basex</i> by <i>basey</i> by <i>height</i> so that <i>xmin</i> maps to -<i>basex</i>/2, <i>xmax</i> maps to <i>basex</i>/2, <i>ymin</i> maps to -<i>basey</i>/2, <i>ymax</i> maps to <i>basey</i>/2, <i>zmin</i> maps to 0 and <i>zmax</i> maps to <i>height</i>. The resulting rectangular cuboid in normalized coordinates is then viewed by an observer at altitude <i>alt</i> and azimuth <i>az</i>. This routine must be called before <b>plbox3</b>(3plplot) or any of the 3D surface plotting routines; <b>plmesh</b>(3plplot), <b>plmeshc</b>(3plplot), <b>plot3d</b>(3plplot), <b>plot3dc</b>(3plplot), <b>plot3dcl</b>(3plplot), <b>plsurf3d</b>(3plplot), <b>plsurf3dl</b>(3plplot) or <b>plfill3</b>(3plplot).</p>
<p>Redacted form: <b>plw3d(basex, basey, height, xmin, xmax, ymin, ymax, zmin, zmax, alt, az)</b></p>
<p>This function is examples 8, 11, 18, and 21.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>basex</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized x coordinate size of the rectangular cuboid.</dd> 
<dt><i>basey</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized y coordinate size of the rectangular cuboid.</dd> 
<dt><i>height</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized z coordinate size of the rectangular cuboid.</dd> 
<dt><i>xmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The minimum x world coordinate of the rectangular cuboid.</dd> 
<dt><i>xmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The maximum x world coordinate of the rectangular cuboid.</dd> 
<dt><i>ymin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The minimum y world coordinate of the rectangular cuboid.</dd> 
<dt><i>ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The maximum y world coordinate of the rectangular cuboid.</dd> 
<dt><i>zmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The minimum z world coordinate of the rectangular cuboid.</dd> 
<dt><i>zmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The maximum z world coordinate of the rectangular cuboid.</dd> 
<dt><i>alt</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The viewing altitude in degrees above the xy plane of the rectangular cuboid in normalized coordinates.</dd> 
<dt><i>az</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The viewing azimuth in degrees of the rectangular cuboid in normalized coordinates. When <i>az</i>=0, the observer is looking face onto the zx plane of the rectangular cuboid in normalized coordinates, and as <i>az</i> is increased, the observer moves clockwise around that cuboid when viewed from above the xy plane.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
