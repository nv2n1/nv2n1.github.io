---
title: "ncl_cssgridd(3)"
name: "ncl_cssgridd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_cssgridd/"
description: "CSSGRIDD - tension spline interpolation on a sphere."
---

CSSGRIDD - tension spline interpolation on a sphere.
<h2>Synopsis</h2>CALL CSSGRIDD (N, RLAT, RLON, F, NI, NJ, PLAT, PLON, FF, IWK, RWK, IER)
<h2>Description</h2><dl COMPACT><dt>N
</dt><dd>(integer,input) The number of input data points (N &gt; 2).
</dd><dt>RLAT
</dt><dd>(double precision, input) An array containing the latitudes of the input data, expressed in degrees. The first three points must not be collinear (lie on a common great circle).
</dd><dt>RLON
</dt><dd>(double precision, input) An array containing the longitudes of the input data, expressed in degrees.
</dd><dt>F
</dt><dd>(double precision, input) An array containing data values. F(I) is a functional value at (RLAT(I),RLON(I)) for I = 1 to N.
</dd><dt>NI
</dt><dd>(integer, input) The number of rows in the uniform output grid. NI can be 1.
</dd><dt>NJ
</dt><dd>(integer, input) The number of columns in the uniform output grid. NJ can be 1.
</dd><dt>PLAT
</dt><dd>(double precision, intput) An array of length NI containing the latitudes the output grid lines. The values in PLAT should be in degrees.
</dd><dt>PLON
</dt><dd>(double precision, intput) An array of length NJ containing the longitudes the output grid lines. The value in PLON should be in degrees.
</dd><dt>FF
</dt><dd>(double precision, output) An NI by NJ array containing the desired interpolated values. FF(I,J) is the interpolated value at the coordinate specified by PLAT(I) and PLON(J) for I = 1 to NI and J = 1 to NJ.
</dd><dt>IWK
</dt><dd>(integer, input) An integer workspace of length 27*N.
</dd><dt>RWK
</dt><dd>(double precision, input) A work array dimensioned for 13*N. Note that RWK must be typed DOUBLE PRECISION.
</dd><dt>IER
</dt><dd>(integer, output) An error return value. If IER is returned as 0, then no errors were detected. If IER is non-zero, then refer to the man page for cssgrid_errors for details.</dd></dl><h2>Usage</h2>CSSGRIDD is called to find an interpolating tension spline for data randomly positioned on a sphere. CSSGRIDD is a double precision version of CSSGRID.
<h2>Access</h2>To use CSSGRIDD, load the NCAR Graphics library ngmath.
<h2>See Also</h2>css_overview, csstri, cssgrid, cssgrid_errors 

 Complete documentation for Cssgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
