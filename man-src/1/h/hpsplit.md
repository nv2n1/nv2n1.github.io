---
title: "hpsplit(1)"
name: "hpsplit"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpsplit/"
description: "hpsplit – Split a list of FITS tables into healpix tiles"
---

<p>hpsplit – Split a list of FITS tables into healpix tiles</p> <h2>SYNOPSIS</h2>
<pre><code>hpsplit [options] input-FITS-catalog [...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>pattern</i></dt> 
<dd>Output filename pattern (with %i printf-pattern)</dd> 
<dt><b>-r</b> <i>column</i></dt> 
<dd>Name of RA column in FITS table (default RA)</dd> 
<dt><b>-d</b> <i>column</i></dt> 
<dd>Name of DEC column in FITS table (default DEC)</dd> 
<dt><b>-n</b> <i>Nside</i></dt> 
<dd>Healpix Nside. Default is 1</dd> 
<dt><b>-m</b> <i>margin</i></dt> 
<dd>Add a margin of this many degrees around the healpixes; default 0</dd> 
<dt><b>-g</b></dt> 
<dd>Gzip'd inputs</dd> 
<dt><b>-c</b> <i>name</i></dt> 
<dd>Copy given column name to the output files</dd> 
<dt><b>-t</b> <i>dir</i></dt> 
<dd>Use the given temp dir; default is <i>/tmp</i></dd> 
<dt><b>-b</b> <i>file</i></dt> 
<dd>Save the filenumber-&gt;filename map in this file; enables writing backreferences too</dd> 
<dt><b>-v</b></dt> 
<dd>+verbose</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>build-astrometry-index (1) <br/> For a tutorial, see http://astrometry.net/doc/build-index.html</p>
