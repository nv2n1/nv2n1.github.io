---
title: "ncl_fitgrid(3)"
name: "ncl_fitgrid"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_fitgrid/"
description: "Fitgrid is a package for interpolating one dimensional and two dimensional data. The package has the following functionality: 1.) Interpolating..."
---

Fitgrid is a package for interpolating one dimensional and two dimensional data. The package has the following functionality: 
 

 1.) Interpolating single-valued functions in one dimension. 
 2.) Interpolating parametric curves in the plane. 
 3.) Computing an interpolatory surface through a rectangular grid of functional values. 
 4.) Interpolating periodic functions in one dimension. 
 5.) Finding integrals and derivatives of interpolated functions. 
 

<h2>Synopsis</h2>FORTRAN single precision 
 ------------------------ 

 
&nbsp;CURV1&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;does set-up for CURV2.&nbsp; 
 
&nbsp;CURV2&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;1D interpolation for non-periodic functions. 
 
&nbsp;CURVD&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;derivatives for 1D functions. 
 
&nbsp;CURVI&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;integrals for 1D functions. 
 
&nbsp;CURVP1&nbsp;&nbsp;-&nbsp;&nbsp;does set-up for CURVP2 . 
 
&nbsp;CURVP2&nbsp;&nbsp;-&nbsp;&nbsp;1D interpolation for periodic functions. 
 
&nbsp;CURVPI&nbsp;&nbsp;-&nbsp;&nbsp;integrals for periodic functions. 
 
&nbsp;CURVS&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;does smoothing and set-up for CURV2. 
 
&nbsp;CURVPS&nbsp;&nbsp;-&nbsp;&nbsp;does smoothing for periodic functions. 
 
&nbsp;KURV1&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;does set-up for KURV2. 
 
&nbsp;KURV2&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolation for parametric curves. 
 
&nbsp;KURVD&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;derivatives for parametric curves. 
 
&nbsp;KURVP1&nbsp;&nbsp;-&nbsp;&nbsp;set-up for KURVP2. 
 
&nbsp;KURVP2&nbsp;&nbsp;-&nbsp;&nbsp;interpolation for closed parametric curves. 
 
&nbsp;KURVPD&nbsp;&nbsp;-&nbsp;&nbsp;derivatives for closed parametric curves. 
 
&nbsp;SURF1&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set-up for SURF2. 
 
&nbsp;SURF2&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;2D interpolation for gridded data. 
 

 C single precision: 
 ------------------ 

 
&nbsp;c_ftcurv&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;1D interpolation for non-periodic functions. 
 
&nbsp;c_ftcurvd&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;derivatives for 1D functions. 
 
&nbsp;c_ftcurvi&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;integrals for 1D functions. 
 
&nbsp;c_ftcurvp&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;1D interpolation for periodic functions. 
 
&nbsp;c_ftcurvpi&nbsp;&nbsp;-&nbsp;&nbsp;integrals for periodic functions. 
 
&nbsp;c_ftcurvs&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;does smoothing for non-periodic functions. 
 
&nbsp;c_ftcurvps&nbsp;&nbsp;-&nbsp;&nbsp;does smoothing for periodic functions. 
 
&nbsp;c_ftkurv&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolation for parametric curves. 
 
&nbsp;c_ftkurvp&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;interpolation for closed parametric curves. 
 
&nbsp;c_ftkurvd&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;derivatives for parametric curves. 
 
&nbsp;c_ftkurvpd&nbsp;&nbsp;-&nbsp;&nbsp;interpolation for closed parametric curves. 
 
&nbsp;c_ftsurf&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;2D interpolation for rectangular data. 
 
&nbsp;c_ftseti&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set values for int parameters. 
 
&nbsp;c_ftgeti&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;get values for int parameters. 
 
&nbsp;c_ftsetr&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set values for float parameters. 
 
&nbsp;c_ftgetr&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;get values for float parameters. 
 
&nbsp;c_ftsetc&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set values for string parameters. 
 
&nbsp;c_ftgetc&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;get values for string parameters. 
 
&nbsp;c_ftsetfa&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;set values for float arrays. 
 
&nbsp;c_ftgetfa_size&nbsp;&nbsp;-&nbsp;&nbsp;get array size of float array. 
 
&nbsp;c_ftgetfa_data&nbsp;&nbsp;-&nbsp;&nbsp;get float array data. 
 

 

<h2>Access</h2>To use fitgrid entries, load the NCAR Graphics library ngmath.
<h2>See Also</h2>Individual entries, fitgrid_params 

 Complete documentation for fitgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
