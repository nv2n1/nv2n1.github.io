---
title: "ncl_c_dsgrid2s(3)"
name: "ncl_c_dsgrid2s"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_c_dsgrid2s/"
description: "c_dsgrid2s - primary single precision C entry for 2D gridding"
---

c_dsgrid2s - primary single precision C entry for 2D gridding
<h2>Function Prototype</h2><pre>float *c_dsgrid2s(int, float [], float [], float [],
<br/>
 int, int, float [], float [], int *);</pre><h2>Synopsis</h2><pre>float *c_dsgrid2s(int n, float x[], float y[], float z[], 
<br/>
 int nx, int ny, float xo[], float yo[], int *ier);</pre><h2>Description</h2><dl COMPACT><dt>n
</dt><dd>The number of input data points.
</dd><dt>x
</dt><dd>An array containing the X coordinates of the input data points.
</dd><dt>y
</dt><dd>An array containing the Y coordinates of the input data points.
</dd><dt>z
</dt><dd>An array of size n containing the functional values of the input data points. That is, z[m] is the value of the input function at coordinate (x[m],y[m]), for 0 &lt;= m &lt; n.
</dd><dt>nx
</dt><dd>The number of X values in the output grid.
</dd><dt>ny
</dt><dd>The number of Y values in the output grid.
</dd><dt>xo
</dt><dd>An array of size nx containing the X coordinates of the output data grid. The values in xo must be increasing, but need not be equally spaced.
</dd><dt>yo
</dt><dd>An array of size ny containing the y coordinates of the output data grid. The values in yo must be increasing, but need not be equally spaced.
</dd><dt>ier
</dt><dd>An error return value. If *ier is returned as 0, then no errors were detected. If *ier is non-zero, then refer to the man page for dsgrid_errors.</dd></dl><h2>Usage</h2>c_dsgrid2s returns a pointer to a linear array of data that is the interpolated grid stored in row-major order. That is, if out is declared as 

 
&nbsp;&nbsp;float&nbsp;*out; 

 and we set: 

 
&nbsp;&nbsp;out&nbsp;=&nbsp;c_dsgrid2s(n, x, y, z, nx, ny, xo, yo, ier); 

 then out[i*ny+j] is the interpolated function value at coordinate point (xo[i],yo[j]) for 0 &lt;= i &lt; nx and 0 &lt;= j &lt; ny. The space for out is allocated internal to c_dsgrid2s and is nx*ny floats in size.
<h2>Access</h2>To use c_dsgrid2s, load the NCAR Graphics library ngmath.
<h2>See Also</h2>dsgrid, dsgrid_params, c_dsseti, c_dsgeti, c_dssetr, c_dsgetr, c_dssetc, c_dsgetc. 

 Complete documentation for Dsgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
