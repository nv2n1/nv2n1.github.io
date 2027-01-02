---
title: "gbinterp(1)"
name: "gbinterp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbinterp/"
description: "gbinterp – Compute equispaced curve from interpolated"
---

<p>gbinterp – Compute equispaced curve from interpolated</p> <h2>SYNOPSIS</h2>
<pre><code>gbinterp [options]</code></pre><h2>DESCRIPTION</h2>
<p>Compute the interpolating function of user provided data on a regular mesh. Data are read from standard input as couples (X,Y). The interpolation (x, f(x)) is printed for x in [rmin,rmax]. When rmin=rmax print a single value. With option <b>-I</b> the points where the interpolation is computed are read from a file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>number of equispaced points (default 10)</dd> 
<dt><b>-r</b></dt> 
<dd>set the range 'rmin,rmax' (default full x range)</dd> 
<dt><b>-I</b></dt> 
<dd>read interpolation points from a file</dd> 
<dt><b>-M</b></dt> 
<dd>the interpolation method: (default 0)</dd> 
<dt>0</dt> 
<dd>linear (requires at least 2 points)</dd> 
<dt>1</dt> 
<dd>cspline (requires at least 3 points)</dd> 
<dt>2</dt> 
<dd>Akima spline (requires at least 5 points)</dd> 
<dt><b>-O</b></dt> 
<dd>the type of output: (default 0)</dd> 
<dt>0</dt> 
<dd>interpolation</dd> 
<dt>1</dt> 
<dd>first derivative</dd> 
<dt>2</dt> 
<dd>second derivative</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>print this help</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
