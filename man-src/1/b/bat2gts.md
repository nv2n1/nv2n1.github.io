---
title: "bat2gts(1)"
name: "bat2gts"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bat2gts/"
description: "bat2gts – takes a bathymetry file (three columns: longitude, latitude (degree), depth (meters)) and generates a GTS depth file for the given domain."
---

<p>bat2gts – takes a bathymetry file (three columns: longitude, latitude (degree), depth (meters)) and generates a GTS depth file for the given domain.</p>
 <h2>SYNOPSIS</h2>
<pre><code>bat2gts [OPTIONS]&lt;BATHY</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bat2gts</b> command.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>--long=V</b></dt> 
<dd>Set reference longitude to V (default 174 deg)</dd> 
<dt><b>--lat=V</b></dt> 
<dd>Set reference latitude to V (default -41 deg)</dd> 
<dt><b>--width=V</b></dt> 
<dd>Set domain width (default is 500 km)</dd> 
<dt><b>--depth=V</b></dt> 
<dd>Set reference depth to V (default is 5000 meters)</dd> 
<dt><b>--coast=V</b></dt> 
<dd>Set coastline reference depth to V (default is 0.1 meters)</dd> 
<dt><b>--rel=T</b></dt> 
<dd>Set relative error allowed on bathymetry (default is 0.05)</dd> 
<dt><b>--angle=V</b></dt> 
<dd>Rotation of V degrees (default is 0)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Display info about the process</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display the help and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>bat2gts was written by Stephane Popinet &lt;s.popinet@niwa.co.nz&gt;.</p>
<p>This manual page was written by Ruben Molina &lt;rmolina@udea.edu.co&gt;, for the Debian project (but may be used by others).</p>
