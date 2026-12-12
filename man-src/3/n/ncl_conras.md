---
title: "ncl_conras(3)"
name: "ncl_conras"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_conras/"
description: "CONRAS - draws a two dimensional contour map from irregularly distributed data. This is the super version of the Conran_family."
---

CONRAS - draws a two dimensional contour map from irregularly distributed data. This is the super version of the Conran_family. 

<h2>Status</h2>CONRAS is approaching obsolescence. If you have available an interpolation package which can do a random to gridded interpolation equal to that built into the Conran_family, then we recommend that you grid your dataset and use the Conpack utility instead. Refer to the conpack and conpack_params man pages as well as the NCAR Graphics Contouring and Mapping Tutorial.
<h2>Synopsis</h2>CONRAS (XD,YD,ZD,NDP,WK,IWK,SCRARR)
<h2>Description</h2><dl COMPACT><dt>XD
</dt><dd>Input, real array -- of dimension NDP containing the X coordinates of the data points.
</dd><dt>YD
</dt><dd>Input, real array -- of dimension NDP containing the Y coordinates of the data points.
</dd><dt>ZD
</dt><dd>Input, real array -- of dimension NDP containing the data values at the points.
</dd><dt>NDP
</dt><dd>Input, integer -- is the number of data points to be contoured. NDP must be 4 or larger.
</dd><dt>WK
</dt><dd>Input, real array -- workspace of dimension 15*NDP.
</dd><dt>IWK
</dt><dd>Input, integer array -- workspace which must be dimensioned at least IWK((27+NCP)*NDP). 
 The parameter NCP controls the number of data points to be used in the interpolation. Increasing NCP causes more of the surrounding data to influence the point of interpolation. In the case of linear interpolation NCP is always 4. In the case of C1 interpolation, NCP can vary from 2 to 25 with 4 as the default. 
 The interpolation option is selected using parameter ITP. See the conran_family_params man page for a description of all internal parameters.
</dd><dt>SCRARR
</dt><dd>Real work array of dimension at least (RESOLUTION**2) where RESOLUTION is 40 by default. 
 Alternate resolutions are set using parameter SSZ. See the conran_family_params man page.</dd></dl><h2>Usage</h2>The contours will be drawn as smoothed dashed or solid lines using splines under tension. There may be characters along the lines. Crowded contour lines may be thinned. Many other options are available through the use of internal parameters. See the conran_family_params man page. 

 Quick and standard-and-smooth versions of the Conran_family are also available through entries CONRAQ and CONRAN, respectively.
<h2>Examples</h2>Use the ncargex command to see the relevant example tconas.
<h2>Access</h2>To use CONRAS, load the NCAR Graphics libraries conras, dashsupr, ncarg, ncarg_gks, and ncarg_c, preferably in that order. 

 The conras and dashsupr libraries are not loaded as part of the normal NCAR Graphics installation. They can be loaded by the user directly, or loaded implicitly through the use of the -super option of the ncargf77 command. 

<dl COMPACT><dt>SUPER
</dt><dd>Command: &quot;ncargf77 -super mycode.f&quot;</dd></dl><h2>Messages</h2>See the conran_family man page for a description of all Conran_family error messages and/or informational messages.
<h2>See Also</h2>Online: conraq, conran, conran_family_params, conran_family, conop1, conop2, conop3, conop4, conpack, conpack_params, bivar, dashline_family, ncargf77 

 Hardcopy: NCAR Graphics Contouring and Mapping Tutorial; NCAR Graphics Fundamentals, UNIX Version; User's Guide for NCAR GKS-0A Graphics
<h2>Copyright</h2>Copyright (C) 1987-2009 
 University Corporation for Atmospheric Research 
 The use of this Software is governed by a License Agreement.
