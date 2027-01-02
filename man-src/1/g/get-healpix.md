---
title: "get-healpix(1)"
name: "get-healpix"
section: "1"
letter: "g"
url: "/docs/linux/man/1-get-healpix/"
description: "get-healpix – Convert RA,DEC to Which healpix"
---

<p>get-healpix – Convert RA,DEC to Which healpix</p> <h2>SYNOPSIS</h2>
<pre><code>get-healpix [options] ra dec
get-healpix [options] x y z</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>RA/DEC values in radians; default is in decimal degrees or H:M:S</dd> 
<dt><b>-H</b> <i>healpix</i></dt> 
<dd>take healpix number as input and print center as output.</dd> 
<dt><b>-N</b> <i>n</i></dt> 
<dd>Nside (default 1)</dd> 
<dt><b>-n</b></dt> 
<dd>Print neighbours</dd> 
<dt><b>-R</b> <i>range</i></dt> 
<dd>print healpixes within radius <i>range</i> in degrees</dd> 
<dt><b>-p</b></dt> 
<dd>Project position within healpix</dd>
</dl>
<p>If your values are negative, add &quot;--&quot; in between &quot;-r&quot; (if you're using it) and &quot;ra&quot; or &quot;x&quot;.</p> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
