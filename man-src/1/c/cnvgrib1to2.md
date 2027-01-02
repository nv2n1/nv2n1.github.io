---
title: "cnvgrib1to2(1)"
name: "cnvgrib1to2"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cnvgrib1to2/"
description: "cnvgrib1to2 – Convert a GRIB1 file to GRIB2 format"
---

<p><b>cnvgrib1to2 - Convert a GRIB1 file to GRIB2 format</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>cnvgrib1tos21 &lt;grib2filename&gt; &lt;grib1filename&gt; [packing_scheme]</code></pre><h2>DESCRIPTION</h2>
<p>Convert a GRIB1 format file to GRIB2 format.</p>
<p>GRIB is a file format defined for meteorological data defined by the WMO (World Meteorological Organisation).</p>
 <h2>OPTIONS</h2>
<p>This program takes an optional <i>packing_scheme</i> which may be one of:</p>
<dl> 
<dt><b>grid_simple</b></dt> 
 
<dt><b>grid_complex</b></dt> 
 
<dt><b>grid_complex_spatial_differencing</b></dt> 
 
<dt><b>grid_jpeg</b></dt> 
 
<dt><b>grid_png</b></dt> 

</dl>
<p>The default is <i>'grid_jpeg'</i></p>
 <h2>AUTHORS</h2>
<p>Jeffrey Whittaker &lt;jeffrey.s.whitaker@noaa.gov&gt; wrote the code. <br/> Alastair McKinstry &lt;mckinstry@debian.org&gt; wrote this man page</p>
