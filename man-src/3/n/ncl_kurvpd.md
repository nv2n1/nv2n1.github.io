---
title: "ncl_kurvpd(3)"
name: "ncl_kurvpd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_kurvpd/"
description: "KURVPD - nterpolation and derivatives for closed parametric curves"
---

KURVPD - nterpolation and derivatives for closed parametric curves
<h2>Synopsis</h2>CALL KURVPD (T, XS, YS, XST, YST, XSTT, YSTT, N, X, Y, XP, YP, S, SIGMA) 

 This subroutine behaves like KURVP2 except that in addition it returns the first and second derivatives of the component functions in the parameterization. The interval [0.,1.] maps onto a closed curve in the plane. The resulting curve has a parametric representation both of whose components are splines under tension and functions of the polygonal arc length. KURVP1 must be called before calling KURVPD.
<h2>Description</h2><dl COMPACT><dt>T
</dt><dd>(real,input) A value to be mapped to a point on the curve. The interval [0.,1.] is mapped onto the curve such that 0. is mapped to (X(1),Y(1)) and 1. is mapped to (X(1),Y(1)). Any interval [TT,TT+1.] maps onto the entire closed curve.
</dd><dt>XS
</dt><dd>(real,output) Contains the X coordinate of the point that T maps to.
</dd><dt>YS
</dt><dd>(real,output) Contains the Y coordinate of the point that T maps to.
</dd><dt>XST
</dt><dd>(real,output) Contains the first derivatives of the X component with respect to T.
</dd><dt>YST
</dt><dd>(real,output) Contains the first derivatives of the Y component with respect to T.
</dd><dt>XSTT
</dt><dd>(real,output) Contains the second derivatives of the X component with respect to T.
</dd><dt>YSTT
</dt><dd>(real,output) Contains the second derivatives of the X component with respect to T.
</dd><dt>N
</dt><dd>(integer,input) The number of input data points. (N &gt; 1)
</dd><dt>X
</dt><dd>(real,input) An array containing the X values of the input points.
</dd><dt>Y
</dt><dd>(real,input) An array containing the Y values of the input points. Adjacent pairs of points must be distinct.
</dd><dt>XP
</dt><dd>(real,input) An array of length N as computed by KURVP1.
</dd><dt>YP
</dt><dd>(real,input) An array of length N as computed by KURVP1.
</dd><dt>S
</dt><dd>(real,input) An array of length N containing the polygonal arc lengths of the curve, as computed by KURVP1.
</dd><dt>SIGMA
</dt><dd>(real,input) Tension factor. Values near zero result in a cubic spline; large values (e.g. 50) result in nearly a polygonal line. A typical value is 1.</dd></dl><h2>Access</h2>To use KURVPD, load the NCAR Graphics library ngmath.
<h2>See Also</h2>kurvp1,kurvp2, fitgrid_params. 

 Complete documentation for Fitgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
