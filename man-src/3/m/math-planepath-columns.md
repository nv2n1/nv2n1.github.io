---
title: "Math::PlanePath::Columns(3)"
name: "math-planepath-columns"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-columns/"
description: "Math::PlanePath::Columns – points in fixed-height columns"
---

<p>Math::PlanePath::Columns -- points in fixed-height columns</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::Columns;
 my $path = Math::PlanePath::Columns-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path is columns of a given fixed height. For example height 5 would be</p>

<pre>         |
      4  |   5  10  15  20        &lt;---  height==5
      3  |   4   9  14  19
      2  |   3   8  13  18
      1  |   2   7  12  17  ...
    Y=0  |   1   6  11  16  21 
          ----------------------
           X=0   1   2   3   4  ...
</pre> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start, with the same shape. For example to start at 0,</p>

<pre>    n_start =&gt; 0, height =&gt; 5
      4  |   4   9  14  19 
      3  |   3   8  13  18 
      2  |   2   7  12  17 
      1  |   1   6  11  16  ...
    Y=0  |   0   5  10  15  20
          ----------------------
           X=0   1   2   3   4  ...
</pre>
<p>The only effect is to push the N values around by a constant amount. It might help match coordinates with something else zero-based.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::Columns-&gt;new (height =&gt; $h)&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::Columns-&gt;new (height =&gt; $h, n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new path object. A &quot;height&quot; parameter must be supplied.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n in the path.</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. <p>$x and $y are rounded to the nearest integers, which has the effect of treating each point in the path as a square of side 1, so a rectangle $x &gt;= -0.5 and -0.5 &lt;= y &lt; height+0.5 is covered.</p> </dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>The returned range is exact, meaning $n_lo and $n_hi are the smallest and biggest in the rectangle.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::Rows, Math::PlanePath::CoprimeColumns</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
