---
title: "ann2fig(1)"
name: "ann2fig"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ann2fig/"
description: "ann2fig – Dump ANN tree structure in Fig format"
---

<p>ann2fig – Dump ANN tree structure in Fig format</p> <h2>SYNOPSIS</h2>
<pre><code>    ann2fig [-upi scale] [-x low_x] [-y low_y] 
        [-sz size] [-dx dim_x] [-dy dim_y] [-sl dim value]*
        [-ps pointsize] file</code></pre><h2>DESCRIPTION</h2>
<p>This program inputs an ann dump file of a search structure perhaps along with point coordinates, and outputs a fig (Ver 3.1) file (see fig2dev (1)) displaying the tree. The fig file may then be displayed using xfig, or converted to any of a number of other formats using fig2dev.</p>
<p>If the dimension is 2 then the entire tree is displayed. If the dimension is larger than 2 then the user has the option of selecting which two dimensions will be displayed, and the slice value for each of the remaining dimensions. All leaf cells intersecting the slice are shown along with the points in these cells.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-upi scale</dt> 
<dd>fig units per inch (default = 1200)</dd> 
<dt>-x low_x -y low_y</dt> 
<dd>x and y offset of upper left corner (inches) (default = 1)</dd> 
<dt>-sz size</dt> 
<dd>maximum side length of figure (in inches) (default = 5)</dd> 
<dt>-dx dim_x</dt> 
<dd>horizontal dimension (default = 0)</dd> 
<dt>-dy dim_y</dt> 
<dd>vertical dimension (default = 1)</dd> 
<dt>-sv value</dt> 
<dd>default slice value (default = 0)</dd> 
<dt>-sl dim value</dt> 
<dd>each such pair defines the value along the given dimension at which to slice. This may be supplied for all dimensions except dim_x and dim_y.</dd> 
<dt>-ps pointsize</dt> 
<dd>size of points in fig units (def = 10)</dd> 
<dt>file</dt> 
<dd>file (input=file.dmp, output=file.fig)</dd>
</dl> <h2>AUTHOR</h2>
<p>David Mount</p> <h2>COPYRIGHT</h2>
<p>This man page is Copyright (C) 2007 Rafael Laboissiere &lt;rafael AT debian DOT org&gt; and released under the GNU GPL, version 3 or later. It was written for the Debian distribution but may be used by others.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fig2dev/">fig2dev</a></b>(1) <b>ann_sample</b>(1)</p>
