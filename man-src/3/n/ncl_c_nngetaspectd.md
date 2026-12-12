---
title: "ncl_c_nngetaspectd(3)"
name: "ncl_c_nngetaspectd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_c_nngetaspectd/"
description: "c_nngetaspectd - retrieve a double precision aspect at a specified coordinate."
---

c_nngetaspectd - retrieve a double precision aspect at a specified coordinate. 

<h2>Function Prototype</h2>void c_nngetaspectd(int, int, double *, int *);
<h2>Synopsis</h2>c_nngetaspectd (row, column, aspect, ier);
<h2>Description</h2><dl COMPACT><dt>row
</dt><dd>A subscript indexing the first dimensioned variable in the 2D grid array returned from the most recent call to c_natgridd.
</dd><dt>column
</dt><dd>A subscript indexing the second dimensioned variable in the 2D grid array returned from the most recent call to c_natgridd.
</dd><dt>aspect
</dt><dd>*aspect is the aspect at the grid point z[i,j], where z is the output grid in the most recent call to c_natgridd.
</dd><dt>ier
</dt><dd>An error value. If *ier is 0, then no errors were detected. If *ier is non-zero, then refer to the man page for natgrid_errors for details.</dd></dl><h2>Usage</h2>This routine allows you to retrieve the current value of Natgrid parameters. For a complete list of parameters available in this utility, see the natgrid_params man page.
<h2>Access</h2>To use c_nngetaspectd, load the NCAR Graphics library ngmath.
<h2>See Also</h2>natgrid, natgrid_params, c_natgridd, c_nngetsloped. 

 Complete documentation for Natgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
