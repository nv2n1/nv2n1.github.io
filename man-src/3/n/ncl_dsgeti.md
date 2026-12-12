---
title: "ncl_dsgeti(3)"
name: "ncl_dsgeti"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_dsgeti/"
description: "DSGETI - Gets the value of an internal parameter of type INTEGER."
---

DSGETI - Gets the value of an internal parameter of type INTEGER. 

<h2>Synopsis</h2>CALL DSGETI (PNAM, CVAL);
<h2>Description</h2><dl COMPACT><dt>PNAM
</dt><dd>A character string that specifies the name of the parameter to get. The name must appear as the first three characters of the string.
</dd><dt>CVAL
</dt><dd>An INTEGER variable that is the name of the variable into which the value of the internal parameter specified by PNAM is to be retrieved.</dd></dl><h2>Usage</h2>This function allows you to get the current value of Dsgrid parameters. For a complete list of parameters available in this utility, see the dsgrid_params man page.
<h2>Access</h2>To use DSGETI, load the NCAR Graphics library ngmath.
<h2>See Also</h2>dsgrid, dsgrid_params, dsgrid2s, dsgrid3s, dsgrid2d, dsgrid3d, dspnt2s, dspnt2d, dspnt3s, dspnt3d dsseti. 

 Complete documentation for Dsgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
