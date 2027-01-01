---
title: "getfits(1)"
name: "getfits"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getfits/"
description: "getfits – AME"
---

<p>getfits – AME</p> <h2>SYNOPSIS</h2>
<pre><code>getfits -sv [-i num] [-o name] [-d dir] file.fits xrange yrange...</code></pre><h2>DESCRIPTION</h2>
<p>Extract FITS files from FITS image files</p>
<dl> 
 
<dd>or : getfits <b>-sv</b> [-i num] [-o name] [-d dir] file.fits [x y dx [dy] ... or : getfits [-sv1][-i num][-o name] [-d path] @fitslist xrange yrange or : getfits [-sv1][-i num][-o name] [-d path] @fitslist x y dx [dy] xrange: Columns to extract in format x1-x2 yrange: Rows to extract in format y1-y2 x y: Center pixel of region to extract</dd> 
 
<dd>column row or hh:mm:ss dd:mm:ss system (sky coordinates)</dd> 
 
<dd>dx dy: Width and height in pixels of region to extract</dd> 
 
<dd>(Height is same as width if omitted)</dd>
</dl>
<p><b>-d</b> dir: write FITS file(s) to this directory</p>
<p><b>-i</b> num: log rows as they are copied at this interval</p>
<p><b>-k</b> file: file of keyword names to delete from output header</p>
<p><b>-o</b> name: output name for one file</p>
<p><b>-s</b>: write output to standard output</p>
<p><b>-x</b> dx dy: dimensions of image section to be extracted</p>
<p><b>-v</b>: verbose</p>
