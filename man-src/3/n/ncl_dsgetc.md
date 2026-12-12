---
title: "ncl_dsgetc(3)"
name: "ncl_dsgetc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_dsgetc/"
description: "DSGETC - Retrieves the value of an internal parameter of type CHARACTER."
---

DSGETC - Retrieves the value of an internal parameter of type CHARACTER. 

<h2>Synopsis</h2>CALL DSGETC (PNAM,CVAL)
<h2>Description</h2><dl COMPACT><dt>PNAM
</dt><dd>A character string that specifies the name of the parameter to be retrieved. The name must appear as the first three characters of the string.
</dd><dt>CVAL
</dt><dd>A character string that is the name of the variable into which the value of the internal parameter specified by PNAM is to be retrieved.</dd></dl><h2>Usage</h2>This routine allows you to retrieve the current value of Dsgrid parameters. For a complete list of parameters available in this utility, see the dsgrid_params man page.
<h2>Access</h2>To use DSGETC, load the NCAR Graphics library ngmath.
<h2>See Also</h2>dsgrid, dsgrid_params, dsgrid2s, dsgrid3s, dsgrid2d, dsgrid3d, dspnt2s, dspnt2d, dspnt3s, dspnt3d dssetc. 

 Complete documentation for Dsgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
