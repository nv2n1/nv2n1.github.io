---
title: "listgeo(1)"
name: "listgeo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-listgeo/"
description: "listgeo – dump geotiff metadata"
---

<p>listgeo – dump geotiff metadata</p>
 <h2>SYNOPSIS</h2>
<pre><code>listgeo [-tfw] [-no_norm] [-proj4] [-t DIR] file</code></pre><h2>DESCRIPTION</h2>
<p>The program listgeo takes a GeoTIFF file as input and dumps to the standard output a GeoTIFF &quot;metadata&quot; file, which is human readable, and may also be used as input to other programs which use the &quot;GTIFImport&quot; routine, such as geotifcp.</p>
 <h2>OPTIONS</h2>
<p>listgeo accepts the following options:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>report lat/long corners in decimal degrees instead of DMS</dd> 
<dt><b>-tfw</b></dt> 
<dd>Generate a .tfw (ESRI TIFF World) file for the target file</dd> 
<dt><b>-no-norm</b></dt> 
<dd>Don't report 'normalized' parameter values</dd> 
<dt><b>-proj4</b></dt> 
<dd>Report PROJ.4 equivelent projection definition</dd> 
<dt><b>-t <i>DIR</i></b></dt> 
<dd>force to look in <i>DIR</i> for EPSG_CVS files, overriding default behaviour  </dd>
</dl> <h2>OTHER INFO</h2>
<p>This program is distributed with libgeotiff software. The home page is located at https://trac.osgeo.org/geotiff/. Here you can find links about other related projects. A mailing list about libgeotiff development is currenctly active at geotiff@lists.maptools.org.</p>
 <h2>AUTHORS</h2>
<p>Niles Ritter, Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Derrick J. Brashear &lt;shadow@dementia.org&gt; and many others contributors.</p>
 <h2>SEE ALSO</h2>
<p><b>geotifcp</b>(1) <b>applygeo</b>(1)</p>
