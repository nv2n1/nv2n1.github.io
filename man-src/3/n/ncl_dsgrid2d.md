---
title: "ncl_dsgrid2d(3)"
name: "ncl_dsgrid2d"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_dsgrid2d/"
description: "DSGRID2D - double precision Fortran entry for iterpolation from 2D random data to an output grid."
---

DSGRID2D - double precision Fortran entry for iterpolation from 2D random data to an output grid.
<h2>Synopsis</h2>CALL DSGRID2D (NPNTS, X, Y, Z, NUMXOUT, NUMYOUT, XO, YO, ZO, IER)
<h2>Description</h2><dl COMPACT><dt>NPNTS
</dt><dd>(Integer, Input) - The number of input data points.
</dd><dt>X
</dt><dd>(Double precision, Input) - An array containing the X coordinates of the input data points.
</dd><dt>Y
</dt><dd>(Double precision, Input) - An array containing the Y coordinates of the input data points.
</dd><dt>Z
</dt><dd>(Double precision, Input) - An array containing the functional values of the input data points. That is, Z(L) is the value of the input function at coordinate (X(L),Y(L)), for L=1,NPNTS.
</dd><dt>NUMXOUT
</dt><dd>(Integer, Input) - The number of X values in the output grid.
</dd><dt>NUMYOUT
</dt><dd>(Integer, Input) - The number of Y values in the output grid.
</dd><dt>XO
</dt><dd>(Double precision, Input) - An array of dimension NUMXOUT containing the X coordinates of the output data grid. The values in XO must be increasing, but need not be equally spaced.
</dd><dt>YO
</dt><dd>(Double precision, Input) - An array of dimension NUMYOUT containing the Y coordinates of the output data grid. The values in YO must be increasing, but need not be equally spaced.
</dd><dt>ZO
</dt><dd>(Double precision, Output) - A two-dimensional array of dimension NUMXOUT x NUMYOUT containing the interpolated functional values. ZO(I,J) is the interpolated value at grid point (XO(I),YO(J)).
</dd><dt>IER
</dt><dd>(Integer, Output) - An error return value. If IER is returned as 0, then no errors were detected. If IER is non-zero, then refer to the man page for dsgrid_errors for details.</dd></dl><h2>Usage</h2>DSGRID2D is the double precision gridding function for 2D data in the Dsgrid package. The behavior of DSGRID2D is controlled by values set for the various parameters described in dsgrid_params. Values for these parameters can be set using the subroutines DSSETI, DSSETRD, and DSSETC. 

 In almost all cases the ngmath function NATGRIDD is superior to DSGRID2D for 2D interpolation. See the man page for NATGRIDD for details.
<h2>Access</h2>To use DSGRID2D, load the NCAR Graphics library ngmath.
<h2>See Also</h2>dsgrid, dsgrid_params, dsseti, dsgeti, dssetrd, dsgetrd, dssetc, dsgetc. 

 Complete documentation for Dsgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
