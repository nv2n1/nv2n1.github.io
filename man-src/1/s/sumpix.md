---
title: "sumpix(1)"
name: "sumpix"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sumpix/"
description: "sumpix – AME"
---

<p>sumpix – AME</p> <h2>SYNOPSIS</h2>
<pre><code>sumpix [-dmrsv][-n num] x_range y_range file.fit ...</code></pre><h2>DESCRIPTION</h2>
<p>Sum row, column, or region of a FITS or IRAF image</p>
<p><b>-c</b> x y r: Compute total counts in circle r from (x,y)</p>
<p><b>-d</b>: Compute and print standard deviation</p>
<p><b>-e</b>: Compute and print median</p>
<p><b>-h</b>: Print column headers for output values</p>
<p><b>-i</b>: Print row or column number if other is 0</p>
<p><b>-l</b>: Compute and print min and max values</p>
<p><b>-m</b>: Compute and print mean</p>
<p><b>-n</b>: Number of decimal places in output</p>
<p><b>-p</b>: Print file name at start of line</p>
<p><b>-r</b>: Compute and print variance (sum of squares)</p>
<p><b>-s</b>: Compute and print sum (default)</p>
<p><b>-t</b>: Separate output values with tabs and add column headers</p>
<p><b>-v</b>: Verbose</p>
<dl> 
 
<dd>a range of 0 implies the full dimension an absence of ranges uses the entire image</dd>
</dl>
