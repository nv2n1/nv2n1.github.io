---
title: "ncl_css_overview(3)"
name: "ncl_css_overview"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_css_overview/"
description: "Cssgrid is a software package in the ngmath library that implements a tension spline interpolation algorithm to fit a function to input data randomly..."
---

Cssgrid is a software package in the ngmath library that implements a tension spline interpolation algorithm to fit a function to input data randomly located on the surface of a sphere. 

 There are user-settable parameters that control various aspects of the algorithm, the most important of which is the tension factor that controls the level a tautness of the spline fit. This varies from pure cubic spline interpolation for a tension factor of 0. to near linear interpolation for a large tension factor. By default, the tension factor is automatically computed to optimize certain fitting criteria. 

 The output is a set of values at coordinates on a user-specified lat/lon grid (which can be a single point). Procedures also exist for finding a Dealunay triangulation and Voronoi polygons. 

 Functionally equivalent Fortran, C, and NCL interfaces are provided. Fortran and C codes are available in both single and double precision. 

 Cssgrid is based on the work of Robert Renka and his packages STRIPACK and SSRFPACK. 

<h2>Synopsis</h2>Fortran 
 ----------------------------- 
 
&nbsp;CSSGRID&nbsp;&nbsp;- interpolation on a sphere 
 
&nbsp;CSSTRI&nbsp;&nbsp;&nbsp;- calculates Delaunay triangulation 
 
&nbsp;CSVORO&nbsp;&nbsp;&nbsp;- calculates Voronoi polygons 
 
&nbsp;CSS2C&nbsp;&nbsp;&nbsp;&nbsp;- converts from lat/lon to Cartesian coordinates 
 
&nbsp;CSC2S&nbsp;&nbsp;&nbsp;&nbsp;- converts from Cartesian to lat/lon coordinates 
 
&nbsp;CSSETI&nbsp;&nbsp;&nbsp;- set values for integer-valued parameters 
 
&nbsp;CSGETI&nbsp;&nbsp;&nbsp;- retrieve values for integer-valued parameters 
 
&nbsp;CSSETR&nbsp;&nbsp;&nbsp;- set values for real valued parameters 
 
&nbsp;CSGETR&nbsp;&nbsp;&nbsp;- retrieve values for real valued parameters 
 
&nbsp;CSSETD&nbsp;&nbsp;&nbsp;- set values for double precision-valued parameters 
 
&nbsp;CSGETD&nbsp;&nbsp;&nbsp;- retrieve values for double precision-valued parameters 
 
&nbsp;CSSGRIDD - interpolation on a sphere&nbsp;(double precision entry) 
 
&nbsp;CSSTRID&nbsp;&nbsp;- calculates Delaunay triangulation&nbsp;(double precision entry) 
 
&nbsp;CSVOROD&nbsp;&nbsp;- calculates Voronoi polygons&nbsp;(double precision entry) 
&nbsp;CSS2CD&nbsp;&nbsp;&nbsp;- converts from lat/lon to Cartesian coordinates&nbsp;(double precision entry) 
 
&nbsp;CSC2SD&nbsp;&nbsp;&nbsp;- converts from Cartesian to lat/lon coordinates&nbsp;(double precision entry) 
 ----------------------------- 
 
&nbsp;c_cssgrid&nbsp;&nbsp;- interpolation on a sphere 
 
&nbsp;c_csstri&nbsp;&nbsp;&nbsp;- calculates Delaunay triangulation 
 
&nbsp;c_csvoro&nbsp;&nbsp;&nbsp;- calculates Voronoi polygons 
 
&nbsp;c_css2c&nbsp;&nbsp;&nbsp;&nbsp;- converts from lat/lon to Cartesian coordinates 
 
&nbsp;c_csc2s&nbsp;&nbsp;&nbsp;&nbsp;- converts from Cartesian to lat/lon coordinates 
 
&nbsp;c_csseti&nbsp;&nbsp;&nbsp;- set values for integer-valued parameters 
 
&nbsp;c_csgeti&nbsp;&nbsp;&nbsp;- retrieve values for integer-valued parameters 
 
&nbsp;c_cssetr&nbsp;&nbsp;&nbsp;- set values for real valued parameters 
 
&nbsp;c_csgetr&nbsp;&nbsp;&nbsp;- retrieve values for real valued parameters 
 
&nbsp;c_cssetd&nbsp;&nbsp;&nbsp;- set values for double precision-valued parameters 
 
&nbsp;c_csgetd&nbsp;&nbsp;&nbsp;- retrieve values for double precision-valued parameters 
 
&nbsp;c_cssgridd - interpolation on a sphere&nbsp;(double precision entry) 
 
&nbsp;c_csstrid&nbsp;&nbsp;- calculates Delaunay triangulation&nbsp;(double precision entry) 
 
&nbsp;c_csvorod&nbsp;&nbsp;- calculates Voronoi polygons&nbsp;(double precision entry) 
 
&nbsp;c_css2cd&nbsp;&nbsp;&nbsp;- converts from lat/lon to Cartesian coordinates&nbsp;(double precision entry) 
 
&nbsp;c_csc2sd&nbsp;&nbsp;&nbsp;- converts from Cartesian to lat/lon coordinates&nbsp;(double precision entry)
<h2>Access</h2>To use Cssgrid entries, load the NCAR Graphics library ngmath.
<h2>See Also</h2>cssgrid_params cssgrid_errors 

 Complete documentation for Cssgrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
