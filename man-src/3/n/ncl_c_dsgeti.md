---
title: "ncl_c_dsgeti(3)"
name: "ncl_c_dsgeti"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_c_dsgeti/"
description: "c_dsgeti - Retrieves the value of an internal parameter of type int."
---

c_dsgeti - Retrieves the value of an internal parameter of type int. 

<h2>Function Prototype</h2>void c_dsgeti(char *, int *);
<h2>Synopsis</h2>c_dsgeti (char *pnam, int *ival)
<h2>Description</h2><dl COMPACT><dt>pnam
</dt><dd>A string that specifies the name of the parameter to get. The name must appear as the first three characters of the string.
</dd><dt>ival
</dt><dd>*ival will be the value currently assigned to the control parameter whose name is pointed to by pnam.</dd></dl><h2>Usage</h2>This routine allows you to retrieve the current value of Dsgrid parameters. For a complete list of parameters available in this utility, see the dsgrid_params man page.
<h2>Access</h2>To use c_dsgeti, load the NCAR Graphics library ngmath.
<h2>See Also</h2>c_dsgrid, c_dsgrid_params, c_dsgrid2s, c_dsgrid3s, c_dsgrid2d, c_dsgrid3d, c_dspnt2s, c_dspnt2d, c_dspnt3s, c_dspnt3d, c_dsseti. 

 Complete documentation for Dsgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
