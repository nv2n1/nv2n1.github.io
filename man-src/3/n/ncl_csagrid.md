---
title: "ncl_csagrid(3)"
name: "ncl_csagrid"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_csagrid/"
description: "Csagrid is a software package in the ngmath library that implements a cubic spline approximation algorithm to fit a function to input data. The input for..."
---

Csagrid is a software package in the ngmath library that implements a cubic spline approximation algorithm to fit a function to input data. The input for the approximation is a set of randomly-spaced data. These data may be one-dimensional, two-dimensional, or three-dimensional. 

 The output is a set of values at coordinates on a user-specified grid, or at a set of user-specified points (including at a single point). 

 Functionally equivalent Fortran, C, and NCL interfaces are provided. 

 Csagrid is based on the work of David Fulker and his package Splpack. 

<h2>Synopsis</h2>Fortran one-dimensional input 
 ----------------------------- 

 
&nbsp;CSA1S&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;simple entry 
 
&nbsp;CSA1XS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry 

 Fortran two-dimensional input 
 ----------------------------- 

 
&nbsp;CSA2S&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, gridded output 
 
&nbsp;CSA2XS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, gridded output 
 
&nbsp;CSA2LS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, list output 
 
&nbsp;CSA2LXS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, list output 

 Fortran three-dimensional input 
 ----------------------------- 

 
&nbsp;CSA3S&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, gridded output 
 
&nbsp;CSA3XS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, gridded output 
 
&nbsp;CSA3LS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, list output 
 
&nbsp;CSA3LXS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, list output 

 C one-dimensional input 
 ----------------------------- 

 
&nbsp;c_csa1s&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;simple entry 
 
&nbsp;c_csa1xs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry 

 C two-dimensional input 
 ----------------------------- 

 
&nbsp;c_csa2s&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, gridded output 
 
&nbsp;c_csa2xs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, gridded output 
 
&nbsp;c_csa2ls&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, list output 
 
&nbsp;c_csa2lxs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, list output 

 C three-dimensional input 
 ----------------------------- 

 
&nbsp;c_csa3s&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, gridded output 
 
&nbsp;c_csa3xs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, gridded output 
 
&nbsp;c_csa3ls&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, list output 
 
&nbsp;c_csa3lxs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, list output 

 NCL one-dimensional input 
 ----------------------------- 

 
&nbsp;csa1s&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;&nbsp;simple entry 
 
&nbsp;csa1xs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry 

 NCL two-dimensional input 
 ----------------------------- 

 
&nbsp;csa2s&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, gridded output 
 
&nbsp;csa2xs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, gridded output 
 
&nbsp;csa2ls&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, list output 
 
&nbsp;csa2lxs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, list output 

 NCL three-dimensional input 
 ----------------------------- 

 
&nbsp;csa3s&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, gridded output 
 
&nbsp;csa3xs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, gridded output 
 
&nbsp;csa3ls&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- simple entry, list output 
 
&nbsp;csa3lxs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- expanded entry, list output
<h2>Access</h2>To use Csagrid entries, load the NCAR Graphics library ngmath.
<h2>See Also</h2>csagrid, csa1s, csa1xs, csa2s, csa2xs, csa2ls, csa2lxs, csa3s, csa3xs, csa3ls, csa3lxs, c_csa1s, c_csa1xs, c_csa2s, c_csa2xs, c_csa2ls, c_csa2lxs, c_csa3s, c_csa3xs, c_csa3ls, c_csa3lxs. 

 Complete documentation for Csagrid is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/csagrid/csahome.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/csagrid/csahome.html</a>
<h2>Copyright</h2>Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
