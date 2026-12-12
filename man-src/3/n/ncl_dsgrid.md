---
title: "ncl_dsgrid(3)"
name: "ncl_dsgrid"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_dsgrid/"
description: "Dsgrid is a package for gridding 3D and 2D randomly-spaced data using an inverse distance weighted average algorithm. Single precision and double precision..."
---

Dsgrid is a package for gridding 3D and 2D randomly-spaced data using an inverse distance weighted average algorithm. Single precision and double precision interfaces exist in both Fortran and C. 

<h2>Synopsis</h2>FORTRAN single precision 
 ------------------------ 

 
&nbsp;DSGRID2S&nbsp;&nbsp;-&nbsp;&nbsp;primary function for gridding 2D data. 
 
&nbsp;DSGRID3S&nbsp;&nbsp;-&nbsp;&nbsp;primary function for gridding 3D data. 
 
&nbsp;DSSETI&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set INTEGER parameter values. 
 
&nbsp;DSGETI&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for INTEGER parameters. 
 
&nbsp;DSSETR&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set REAL parameter values. 
 
&nbsp;DSGETR&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for REAL parameters. 
 
&nbsp;DSSETC&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set CHARACTER valued parameters. 
 
&nbsp;DSGETC&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for CHARACTER parameters. 
 
&nbsp;DSPNT2S&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolate 2D data at specified points. 
 
&nbsp;DSPNT3S&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolate 3D data at specified points. 

 Fortran double precision (not supported on UNICOS): 
 -------------------------------------------------- 

 
&nbsp;DSGRID2D&nbsp;&nbsp;-&nbsp;&nbsp;primary function for gridding 2D data. 
 
&nbsp;DSGRID3D&nbsp;&nbsp;-&nbsp;&nbsp;primary function for gridding 3D data. 
 
&nbsp;DSSETI&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set INTEGER parameter values. 
 
&nbsp;DSGETI&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for INTEGER parameters. 
 
&nbsp;DSSETRD&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set DOUBLE PRECISION parameter values. 
 
&nbsp;DSGETRD&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve DOUBLE PRECISION parameters. 
 
&nbsp;DSSETC&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set CHARACTER valued parameters. 
 
&nbsp;DSGETC&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for CHARACTER parameters. 
 
&nbsp;DSPNT2D&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolate 2D data at specified points. 
 
&nbsp;DSPNT3D&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolate 3D data at specified points. 

 C single precision: 
 ------------------ 

 
&nbsp;c_dsgrid2s&nbsp;&nbsp;-&nbsp;&nbsp;primary function for gridding 2D data. 
 
&nbsp;c_dsgrid3s&nbsp;&nbsp;-&nbsp;&nbsp;primary function for gridding 3D data. 
 
&nbsp;c_dsseti&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set int parameter values. 
 
&nbsp;c_dsgeti&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for int parameters. 
 
&nbsp;c_dssetr&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set float parameter values. 
 
&nbsp;c_dsgetr&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for float parameters. 
 
&nbsp;c_dssetc&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set char valued parameters. 
 
&nbsp;c_dsgetc&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for char parameters. 
 
&nbsp;c_dspnt2s&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolate 2D data at specified points. 
 
&nbsp;c_dspnt3s&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolate 3D data at specified points. 

 C double precision: 
 ------------------ 

 
&nbsp;c_dsgrid2d&nbsp;&nbsp;-&nbsp;&nbsp;primary function for gridding 2D data. 
 
&nbsp;c_dsgrid3d&nbsp;&nbsp;-&nbsp;&nbsp;primary function for gridding 3D data. 
 
&nbsp;c_dsseti&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set int parameter values. 
 
&nbsp;c_dsgeti&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for int parameters. 
 
&nbsp;c_dssetrd&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set double parameter values. 
 
&nbsp;c_dsgetrd&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for double parameters. 
 
&nbsp;c_dssetc&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set char valued parameters. 
 
&nbsp;c_dsgetc&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;retrieve values for char parameters. 
 
&nbsp;c_dspnt2d&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolate 2D data at specified points. 
 
&nbsp;c_dspnt3d&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolate 3D data at specified points. 

<h2>Access</h2>To use Dsgrid entries, load the NCAR Graphics library ngmath.
<h2>See Also</h2>Individual entries, dsgrid_params, dsgrid_errors. 

 Complete documentation for Dsgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
