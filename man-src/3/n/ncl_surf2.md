---
title: "ncl_surf2(3)"
name: "ncl_surf2"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_surf2/"
description: "SURF2 - 2D interpolation for gridded data"
---

SURF2 - 2D interpolation for gridded data

<h2>Synopsis</h2>

FUNCTION SURF2 (XX, YY, M, N, X, Y, Z, IZ, ZP, SIGMA) 

 This function interpolates a surface value at a specified coordinate using bi-splines under tension. SURF1 must be called before invoking SURF2. The desired interpolated value is returned as the value of the function.

<h2>Description</h2>

<dl><dt>XX
</dt><dd>(real, input) Contains the X coordinate of a point to be mapped onto the interpolated surface.
</dd><dt>YY
</dt><dd>(real, input) Contains the Y coordinate of a point to be mapped onto the interpolated surface.
</dd><dt>M
</dt><dd>(integer, input) The number of grid lines in the X direction. (M &gt; 1)
</dd><dt>N
</dt><dd>(integer, input) The number of grid lines in the Y direction. (N &gt; 1)
</dd><dt>X
</dt><dd>(real, input) An array containing M X coordinates for grid lines in the X direction. These values must be strictly increasing.
</dd><dt>Y
</dt><dd>(real, input) An array containing N Y coordinates for grid lines in the Y direction. These values must be strictly increasing.
</dd><dt>Z
</dt><dd>(real, input) An array containing M x N functional values at the grid points; Z(I,J) contains the functional value at (X(I),Y(J)) for I=1,M and J=1,N.
</dd><dt>IZ
</dt><dd>(integer, input) The row dimension of the matrix Z (IZ is greater than or equal to M).
</dd><dt>ZP
</dt><dd>(real, input) An array of size M x N x 3.
</dd><dt>SIGMA
</dt><dd>(real, input) Tension factor. Values near zero result in a cubic spline; large values (e.g. 50) result in nearly a polygonal line. A typical value is 1.</dd></dl>

<h2>Return Value</h2>

SURF2 returns the interpolated value at the specified point T.

<h2>Access</h2>

To use SURF2, load the NCAR Graphics library ngmath.

<h2>See Also</h2>

surf1, fitgrid_params. 

 Complete documentation for Fitgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html</a>

<h2>Copyright</h2>

Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
