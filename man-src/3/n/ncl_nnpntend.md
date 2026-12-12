---
title: "ncl_nnpntend(3)"
name: "ncl_nnpntend"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_nnpntend/"
description: "NNPNTEND - terminate interpolation in single point mode"
---

NNPNTEND - terminate interpolation in single point mode

<h2>Synopsis</h2>

CALL NNPNTEND ()

<h2>Usage</h2>

This subroutine terminates single point mode. It should be called after entering single point mode using NNPNTINITS and interpolating at individual points with NNPNTS.

<h2>Access</h2>

To use NNPNTEND, load the NCAR Graphics library ngmath.

<h2>See Also</h2>

natgrid, natgrid_params, natgrids, nnpntinits, nnpnts. 

 Complete documentation for Natgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html</a>

<h2>Copyright</h2>

Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
