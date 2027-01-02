---
title: "gfscompare2D(1)"
name: "gfscompare2d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfscompare2d/"
description: "gfscompare2D, gfscompare3D – computes the difference between the solutions in FILE1 and FILE2 for variable VAR."
---

<p>gfscompare2D, gfscompare3D – computes the difference between the solutions in FILE1 and FILE2 for variable VAR.</p>
 <h2>SYNOPSIS</h2>
<pre><code>gfscompare [OPTION]FILE</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gfscompare</b> command.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>

<dl> 
<dt><b>-x, --mixed</b></dt> 
<dd>Compute error only in mixed cells.</dd> 
<dt><b>-m V, --min=V</b></dt> 
<dd>Set minimum of color scale to V (used with -S).</dd> 
<dt><b>-M V, --max=V</b></dt> 
<dd>Set maximum of color scale to V.</dd> 
<dt><b>-a, --abs</b></dt> 
<dd>Output the absolute value of the error field.</dd> 
<dt><b>-C, --constant</b></dt> 
<dd>Apply a constant shift to one of the field, minimizing the error between the two fields (useful for pressure).</dd> 
<dt><b>-w, --not-weighted</b></dt> 
<dd>Do not use area-weighted norm estimation.</dd> 
<dt><b>-c, --centered</b></dt> 
<dd>Use error estimation for cell-centered variables.</dd> 
<dt><b>-p P, --period=P</b></dt> 
<dd>Shifts FILE1 by P along the x axis.</dd> 
<dt><b>-H, --histogram</b></dt> 
<dd>Output (error,volume) pairs for each cell used to compute the error norms.</dd> 
<dt><b>-o, --output</b></dt> 
<dd>Output a GTS representation of the error field.</dd> 
<dt><b>-S, --squares</b></dt> 
<dd>Output an OOGL representation of the error field.</dd> 
<dt><b>-G, --gnuplot</b></dt> 
<dd>Output a gnuplot representation of the error field.</dd> 
<dt><b>-t, --triangulate</b></dt> 
<dd>Use center of mass triangulation.</dd> 
<dt><b>-l, --log</b></dt> 
<dd>Output the log10 of the absolute value of the error field.</dd> 
<dt><b>-f L, --full=L</b></dt> 
<dd>Compare only leaf cells descendants of a cell full at level L or all full leaf cells if L = -1.</dd> 
<dt><b>-r, --refined</b></dt> 
<dd>Display error norm on the finest grid.</dd> 
<dt><b>-n, --nocheck</b></dt> 
<dd>Do not check solid fractions.</dd> 
<dt><b>-g C, --gradient=C</b></dt> 
<dd>Use the C component of the gradient of VAR.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Display difference statistics and other info.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display the help and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>gfscompare was written by Stephane Popinet &lt;s.popinet@niwa.co.nz&gt;.</p>
<p>This manual page was written by Ruben Molina &lt;rmolina@udea.edu.co&gt;, for the Debian project (but may be used by others).</p>
