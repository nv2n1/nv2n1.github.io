---
title: "ncl_nnalg(3)"
name: "ncl_nnalg"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_nnalg/"
description: "nnalg - a tool for displaying features of the Natgrid algorithm"
---

nnalg - a tool for displaying features of the Natgrid algorithm

<h2>Synopsis</h2>

nnalg algorithmic_data_file

<h2>Description</h2>

&quot;nnalg&quot; takes a single argument which is a the name of a special file created by the Fortran subroutine NATGRIDS or the C function c_natgrids in the Natgrid package. This file contains data appropriate for displaying various features of the Natgrid algorithm. By default, this file is not created. In order to create it, you need to set the parameter adf in the Natgrid package. You can additionally override the default file name of &quot;nnalg.dat&quot; by using the parameter alg. 

 To invoke &quot;nnalg&quot;, simply type the command: 

 nnalg data_file 

 By editing the data file, you have many options as to what is displayed and what the appearance of the plot looks like. 

 The features that can be displayed are: 

 
&nbsp;&nbsp;1. The input data points&nbsp; 
 
&nbsp;&nbsp;2. The natural neighbor circumcircles&nbsp; 
 
&nbsp;&nbsp;3. The Delaunay triangulation, derived from the natural 
&nbsp;&nbsp;neighbor circumcircles&nbsp; 
&nbsp;&nbsp;4. The Voronoi polygons&nbsp; 
 
&nbsp;&nbsp;5. The first order natural neighbors of a given&nbsp; 
&nbsp;&nbsp;input point&nbsp;(or points)&nbsp; 
 
&nbsp;&nbsp;6. The second order natural neighbors of a given input 
&nbsp;&nbsp;point&nbsp;(or points)&nbsp; 

 The first four items in the above list are displayed in the default case.

<h2>Usage</h2>

What gets displayed by nnalg depends on values in the input data file which can be changed by manual editing.

<h2>See Also</h2>

natgrid 

 Complete documentation for nnalg is available at URL 
 <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/algorithm.html">http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/algorithm.html</a>

<h2>Copyright</h2>

Copyright (C) 2000 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
