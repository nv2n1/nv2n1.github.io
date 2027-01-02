---
title: "grib_repack(1)"
name: "grib_repack"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grib_repack/"
description: "grib_repack – change the packing scheme in a GRIB2 file"
---

<p><b>grib_repack - change the packing scheme in a GRIB2 file</b></p>
 <h2>SYNOPSIS</h2>
<p>grib_repack [options] grib2filein grib2fileout</p><p>grib -h</p><p>for help</p><h2>DESCRIPTION</h2>
<p>repack the data in <i>grib2filein</i> with a different packing scheme.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Give help</dd> 
<dt><b>-pN</b></dt> 
<dd>Desired packing type, where <i>N</i> is:</dd> 
<dt><b>0</b> for simple packing</dt> 
 
<dt><b>1</b> for simple matrix packing</dt> 
 
<dt><b>2</b> for complex packing</dt> 
 
<dt><b>3</b> for complex packing with spatial differencing</dt> 
 
<dt><b>4</b> for no packing (ieee)</dt> 
 
<dt><b>40</b> for JPEG2000 packing</dt> 
 
<dt><b>41</b> for PNG packing</dt> 
 
<dt><b>61</b> for simple log pre-processing</dt> 

</dl> <h2>AUTHORS</h2>
<p>Jeffrey Whittaker &lt;jeffrey.s.whitaker@noaa.gov&gt; wrote the code. <br/> Alastair McKinstry &lt;mckinstry@debian.org&gt; wrote this man page.</p>
