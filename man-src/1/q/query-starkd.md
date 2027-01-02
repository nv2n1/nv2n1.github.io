---
title: "query-starkd(1)"
name: "query-starkd"
section: "1"
letter: "q"
url: "/docs/linux/man/1-query-starkd/"
description: "query-starkd – Search index files for stars near a given point on the sky"
---

<p>query-starkd – Search index files for stars near a given point on the sky</p> <h2>SYNOPSIS</h2>
<pre><code>query-starkd [options] star-kdtree-file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Write RA-DEC-list FITS table (default: print ASCII to stdout)</dd> 
<dt><b>-r</b> <i>ra</i></dt> 
<dd>RA (deg)</dd> 
<dt><b>-d</b> <i>dec</i></dt> 
<dd>DEC (deg)</dd> 
<dt><b>-R</b> <i>radius</i></dt> 
<dd>Radius (deg)</dd> 
<dt><b>-t</b> <i>col</i></dt> 
<dd>Tag along column</dd> 
<dt><b>-T</b></dt> 
<dd>Tag along all</dd> 
<dt><b>-I</b></dt> 
<dd>Print indices too</dd> 
<dt><b>-v</b></dt> 
<dd>+verbose</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
