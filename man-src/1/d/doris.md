---
title: "doris(1)"
name: "doris"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doris/"
description: "doris – interferometric processor for SAR SLC data"
---

<p>doris – interferometric processor for SAR SLC data</p> <h2>SYNOPSIS</h2>
<pre><code>doris infile
doris -h [term]
doris [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>doris</b> command.</p>
<p><b>doris</b> (Delft object-oriented radar interferometric software) is an Interferometric Synthetic Aperture Radar (InSAR) processor developed by the Delft Institute of Earth Observation and Space Systems of Delft University of Technology. <br/> Interferometric products and endproducts such as Digital Elevation Models and displacement maps can be generated with this software from Single Look Complex data. <br/> Data from the satellites ERS, ENVISAT (first ENVISAT interferogram, DEM, and perspective view), JERS (first JERS interferogram), and RADARSAT (first RADARSAT interferogram) can be processed with the Doris software.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>infile</b></dt> 
<dd>Input file for <b>doris.</b></dd> 
<dt><b>-h [term]</b></dt> 
<dd>Call &quot;helpdoris&quot; (script with searchable help).</dd> 
<dt><b>-v</b></dt> 
<dd>Return version number.</dd> 
<dt><b>-c</b></dt> 
<dd>Return copyright notice.</dd> 
<dt><b>-q</b></dt> 
<dd>Return random quote (not so random).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rundoris</b>(1), <b>plotcpm</b>(1), <b>plotoffsets</b>(1). <br/> The <i>DORIS User Manual</i>, available in /usr/share/doc/doris-doc.</p> <h2>AUTHOR</h2>
<p>doris was written by Delft University of Technology, the Netherlands.</p>
<p>This manual page was written by Antonio Valentino &lt;antonio.valentino@tiscali.it&gt;, for the Debian project (and may be used by others).</p>
