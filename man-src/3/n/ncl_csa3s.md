---
title: "ncl_csa3s(3)"
name: "ncl_csa3s"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_csa3s/"
description: "CSA3S - cubic spline approximation, simple entry for three-dimensional input"
---

CSA3S - cubic spline approximation, simple entry for three-dimensional input
<h2>Synopsis</h2>CALL CSA3S (NI, XI, UI, KNOTS, NXO, NYO, NZO, XO, YO, ZO, 
 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;UO, NWRK, WORK, IER)
<h2>Description</h2><dl COMPACT><dt>NI
</dt><dd>(integer,input) The number of input data points. It must be that NI .gt. 3 and, depending on the size of KNOTS below, NI may have to be larger.
</dd><dt>XI
</dt><dd>(real, input) An array containing the X - Y - Z coordinates of the input data points. XI is dimensioned for 3 x NI. XI(1,L) is the X coordinate, XI(2,L) is the Y coordinate, and XI(2,L) is the Z coordinate for the input domain for L=1,NI.
</dd><dt>UI
</dt><dd>(real, input) An array dimensioned for NI containing function values at the input XI values, that is, UI(L) is the value of the input function at XI(L) for L=1,NI.
</dd><dt>KNOTS
</dt><dd>(integer, input) An array dimensioned for 3 containing the number of knots to be used in each coordinate direction for constructing the approximation spline. KNOTS(I) must be at least 4 for I=1,3. The larger the value for KNOTS, the closer the approximated curve will come to passing through the input function values.
</dd><dt>NXO
</dt><dd>(integer, input) The number of X coordinate values in the output grid.
</dd><dt>NYO
</dt><dd>(integer, input) The number of Y coordinate values in the output grid.
</dd><dt>NZO
</dt><dd>(integer, input) The number of Z coordinate values in the output grid.
</dd><dt>XO
</dt><dd>(real, input) An array dimensioned for NXO containing the X coordinates of the output surface.
</dd><dt>YO
</dt><dd>(real, input) An array dimensioned for NYO containing the Y coordinates of the output surface.
</dd><dt>ZO
</dt><dd>(real, input) An array dimensioned for NZO containing the Y coordinates of the output surface.
</dd><dt>UO
</dt><dd>(real, output) An array dimensioned for NXO x NYO x NZO containing the calculated function values for the output function. UO(I,J,K) is the calculated functional value at (XO(I), YO(J), ZO(K)) for I=1,NXO and J=1,NYO and K=1,NZO.
</dd><dt>NWRK
</dt><dd>(integer, input) The size of the WORK array. NWRK must be at least NK * (NK+3) where NK = KNOTS(1) * KNOTS(2) * KNOTS(3).
</dd><dt>WORK
</dt><dd>(real, input) A work array dimensioned for NWRK.
</dd><dt>IER
</dt><dd>(integer, output) An error return value. If IER is returned as 0, then no errors were detected. If IER is non-zero, then refer to the man page for csagrid_errors for details.</dd></dl><h2>Usage</h2>CSA3S is called to find an approximating cubic spline for three-dimensional input data. If you want to weight the input data values, calculate derivatives, or handle data sparse areas specially, then you will need to use CSA3S.
<h2>Access</h2>To use CSA3XS, load the NCAR Graphics library ngmath.
<h2>See Also</h2>csagrid, csa3xs, csa3ls, csa3lxs 

 Complete documentation for Csagrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/csagrid/csahome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/csagrid/csahome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
