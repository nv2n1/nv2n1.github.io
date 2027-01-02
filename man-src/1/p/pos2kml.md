---
title: "pos2kml(1)"
name: "pos2kml"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pos2kml/"
description: "pos2kml – convert position format to google earth kml format"
---

<p>pos2kml – convert position format to google earth kml format</p> <h2>SYNOPSIS</h2>
<pre><code>pos2kml [option]... file [...]</code></pre><h2>DESCRIPTION</h2>
<p>Read solution file(s) and convert it to Google Earth KML file. Each line in the input file shall contain fields of time, position fields (latitude/ longitude/height or x/y/z-ecef), and quality flag(option). The line started with '%', '#', ';' is treated as comment. Command options are as follows. ([]:default)</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>print help</dd> 
<dt>-o file</dt> 
<dd>output file [infile + .kml]</dd> 
<dt>-c color</dt> 
<dd>track color (0:off,1:white,2:green,3:orange,4:red,5:yellow) [5]</dd> 
<dt>-p color</dt> 
<dd>point color (0:off,1:white,2:green,3:orange,4:red,5:by qflag) [5]</dd> 
<dt>-a</dt> 
<dd>output altitude information [off]</dd> 
<dt>-ag</dt> 
<dd>output geodetic altitude [off]</dd> 
<dt>-tg</dt> 
<dd>output time stamp of gpst [off]</dd> 
<dt>-tu</dt> 
<dd>output time stamp of utc [gpst]</dd> 
<dt>-i tint</dt> 
<dd>output time interval (s) (0:all) [0]</dd> 
<dt>-q qflg</dt> 
<dd>output q-flags (0:all) [0]</dd> 
<dt>-f n e h</dt> 
<dd>add north/east/height offset to position (m) [0 0 0]</dd>
</dl>
