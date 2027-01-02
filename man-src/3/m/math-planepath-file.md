---
title: "Math::PlanePath::File(3)"
name: "math-planepath-file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-file/"
description: "Math::PlanePath::File – points from a file"
---

<p>Math::PlanePath::File -- points from a file</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::File;
 my $path = Math::PlanePath::File-&gt;new (filename =&gt; 'foo.txt');
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path reads X,Y points from a file to present in PlanePath style. It's slightly preliminary yet but is handy to get numbers from elsewhere into a PlanePath program.</p>
<p>The intention is to be flexible about the file format and to auto-detect as far as possible. Currently the only format is plain text, with an X,Y pair, or N,X,Y triplet on each line</p>

<pre>    5,6                   # X,Y
    123  5 6              # N,X,Y
</pre>
<p>Numbers can be separated by a comma or just spaces and tabs. Lines not starting with a number are ignored as comments (or blanks). N values must be integers, but the X,Y values can be fractions like 1.5 too, including exponential floating point 1500.5e-1 etc.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::File-&gt;new (filename =&gt; &quot;/my/file/name.txt&quot;)&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path.</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. <p>In the current code an &quot;$x,$y&quot; within a unit circle or square of a point from the file gives that point. But perhaps in the future some attention could be paid to apparent spacing of points closer than that.</p> </dd> 
<dt>&quot;$bool = $path-&gt;x_negative()&quot;</dt> 
 
<dt>&quot;$bool = $path-&gt;y_negative()&quot;</dt> 
<dd>Return true if there are any negative X or negative Y coordinates in the file.</dd> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return the first N in the path. For files of just X,Y points the start is N=1, for N,X,Y data it's the first N.</dd> 
<dt>&quot;$str = $path-&gt;figure()&quot;</dt> 
<dd>Return a string name of the figure (shape) intended to be drawn at each $n position. In the current code if all X,Y are integers then this is &quot;square&quot;, otherwise it's &quot;circle&quot;. But perhaps that will change.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::PlanePath</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
