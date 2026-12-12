---
title: "ncl_c_cssetd(3)"
name: "ncl_c_cssetd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_c_cssetd/"
description: "c_cssetd - set double valued parameters"
---

c_cssetd - set double valued parameters
<h2>Function Prototype</h2>void c_cssetd(char *, double);
<h2>Synopsis</h2>void c_cssetd(pnam, dval);
<h2>Description</h2><dl COMPACT><dt>pnam
</dt><dd>A string that specifies the name of the parameter to be set.
</dd><dt>dval
</dt><dd>A double value to be assigned to the internal parameter specified by pnam.</dd></dl><h2>Usage</h2>This routine allows you to set the current value of Cssgrid parameters. For a complete list of parameters available in this utility, see the csgrid_params man page.
<h2>Access</h2>To use c_cssetd, load the NCAR Graphics library ngmath.
<h2>See Also</h2>c_csgrid, c_cssetr, c_csgetd, csgrid_params. 

 Complete documentation for Cssgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/csgrid/cshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/csgrid/cshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
