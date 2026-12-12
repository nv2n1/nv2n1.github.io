---
title: "ncl_csgetd(3)"
name: "ncl_csgetd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_csgetd/"
description: "CSGETD - Retrieves the value of an internal parameter of type DOUBLE PRECISION."
---

CSGETD - Retrieves the value of an internal parameter of type DOUBLE PRECISION. 

<h2>Synopsis</h2>CALL CSGETD (PNAM,DVAL)
<h2>Description</h2><dl COMPACT><dt>PNAM
</dt><dd>A character string that specifies the name of the parameter to get. The name must appear as the first three characters of the string.
</dd><dt>DVAL
</dt><dd>A DOUBLE PRECISION variable that is the name of the variable into which the value of the internal parameter specified by PNAM is to be retrieved.</dd></dl><h2>Usage</h2>This routine allows you to retrieve the current value of Cssgrid parameters. For a complete list of parameters available in this utility, see the cssgrid_params man page.
<h2>Access</h2>To use CSGETD, load the NCAR Graphics library ngmath.
<h2>See Also</h2>css_overview, cssgrid, cssgrid_params, cssetd. 

 Complete documentation for Cssgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
