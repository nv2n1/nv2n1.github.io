---
title: "ncl_c_csvorod(3)"
name: "ncl_c_csvorod"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_c_csvorod/"
description: "c_csvorod - calculate Voronoi polygons for points on a sphere."
---

c_csvorod - calculate Voronoi polygons for points on a sphere.
<h2>Function Prototype</h2><pre>void c_csvorod(int, double [], double [], 
<br/>
 int, int, double [], double [], double [], 
<br/>
 int *, int *, int [], int *);</pre><h2>Synopsis</h2><pre>void *c_csvorod (n, rlat, rlon, ni, nf, plat, plon, rc,
<br/>
 nca, numv, nv, ier);</pre><h2>Description</h2><dl COMPACT><dt>n
</dt><dd>The number of input data points, n &gt; 2.
</dd><dt>rlat
</dt><dd>An array containing the latitudes of the input data, expressed in degrees. The first three points must not be collinear (lie on a common great circle).
</dd><dt>rlon
</dt><dd>An array containing the longitudes of the input data, expressed in degrees.
</dd><dt>ni
</dt><dd>The index of the input coordinate for which you want to determine the Voronoi polygon (0 &lt;= ni &lt; n).
</dd><dt>nf
</dt><dd>Flag indicating if this is the first call to c_csvorod to retrieve Voronoi polygons for this dataset (1=yes, 0=no). Calls subsequent to the first call for a given dataset are much faster than the first call.
</dd><dt>plat
</dt><dd>The latitudes for the vertices of the Voronoi polygons. These are circumcenters of circles passing through the Delaunay triangles. If a coordinate is a boundary point, then the circle may pass through certain &quot;pseudo points&quot; that have been added to the original dataset in order to complete the Voronoi polygon.
</dd><dt>plon
</dt><dd>The longitudes for the vertices of the Voronoi polygons.
</dd><dt>rc
</dt><dd>Array containing circumradii (arc lengths in degrees of the angle between a circumcenter and its associated triangle vertices).
</dd><dt>nca
</dt><dd>*nca is the actual number of circumcenters returned in plat and plon. This number may be larger than n if the input dataset has boundary points, since certain &quot;pseudo points&quot; may have been added to the original dataset in order to complete the Voronoi polygon set.
</dd><dt>numv
</dt><dd>*numv is the number of vertices in the Voronoi polygon enclosing the coordinate (rlat[ni],rlon[ni]).
</dd><dt>nv
</dt><dd>An array containing numv indices for the Voronoi polygon enclosing the coordinate (rlat[ni],rlon[ni]). The indices returned in this array refer to the coordinates returned in plat and plon. For example, if the integer &quot;j&quot; is an element of the nv array, then (plat[j],plon[j]) is a vertex of the Voronoi polygon enclosing (rlat[ni],rlon[ni]). The indices in nv list out the vertices of the Voronoi polygon in counter-clockwise order.
</dd><dt>ier
</dt><dd>An error return value. If *ier is returned as 0, then no errors were detected. If *ier is non-zero, then refer to the error list in the error table for details.</dd></dl><h2>Usage</h2>c_csvorod is called if you want to determine the Voronoi polygons for data randomly positioned on a sphere. Each call to c_csvorod calculates the vertices for the Voronoi polygon surrounding a specified input point. c_csvorod is a double precision version of c_csvoro.
<h2>Access</h2>To use c_csvorod, load the NCAR Graphics library ngmath.
<h2>See Also</h2>css_overview, c_cssgrid, c_csvoro, cssgrid_errors. 

 Complete documentation for Cssgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
