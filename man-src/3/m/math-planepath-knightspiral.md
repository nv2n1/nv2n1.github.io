---
title: "Math::PlanePath::KnightSpiral(3)"
name: "math-planepath-knightspiral"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-knightspiral/"
description: "Math::PlanePath::KnightSpiral – integer points around a square, by chess knight moves"
---

<p>Math::PlanePath::KnightSpiral -- integer points around a square, by chess knight moves</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::KnightSpiral;
 my $path = Math::PlanePath::KnightSpiral-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path traverses the plane by an infinite &quot;knight's tour&quot; in the form of a square spiral.</p>

<pre>                            ...
        21   4   9  14  19                 2
                              
        10  15  20   3   8      28         1
                              
         5  22   1  18  13            &lt;- Y=0
                              
        16  11  24   7   2  27             1
                              
        23   6  17  12  25                 2
      
                                26
                 ^
        -2  -1  X=0  1   2   3
</pre>
<p>Each step is a chess knight's move 1 across and 2 along, or vice versa. The pattern makes 4 cycles on a 2-wide path around a square before stepping outwards to do the same again to a now bigger square. The above sample shows the first 4-cycle around the central 1, then stepping out at 26 and beginning to go around the outside of the 5x5 square.</p>
<p>An attractive traced out picture of the path appeared in the past at &quot;www.borderschess.org&quot;,</p>

<p>&lt;http://web.archive.org/web/1id_/http://www.borderschess.org/Infinite.gif&gt;</p><p>&lt;http://web.archive.org/web/1id_/http://www.borderschess.org/KTinfinity.gif&gt;</p>
<p>&lt;http://web.archive.org/web/20161028114643id_/http://www.borderschess.org/KTart.htm&gt;</p> <p>(HTML colours might might make the text invisible. Try deleting, or browser option to ignore page colours, or a text browser.)</p>
<p>See math-image to draw the path lines too.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::KnightSpiral-&gt;new ()&quot;</dt> 
<dd>Create and return a new knight spiral object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. <p>For &quot;$n &lt; 1&quot; the return is an empty list, it being considered the path starts at 1.</p> </dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. $x and $y are each rounded to the nearest integer, which has the effect of treating each N in the path as centred in a square of side 1, so the entire plane is covered.</dd>
</dl> <h2>OEIS</h2>
<p>This Knight's tour is in Sloane's OEIS following the Knight spiral and giving the resulting X,Y location by the &quot;SquareSpiral&quot; numbering. There's eight forms for 4 rotations and the two spirals same or opposite directions.</p>

<p>&lt;http://oeis.org/A068608&gt; (etc)</p>

<pre>    permutations
      A068608   same knight and square spiral directions
      A068609   rotate 90 degrees
      A068610   rotate 180 degrees
      A068611   rotate 270 degrees
      A068612   rotate 180 degrees, spiral opp dir (X negate)
      A068613   rotate 270 degrees, spiral opp dir
      A068614   spiral opposite direction (Y negate)
      A068615   rotate 90 degrees, spiral opp dir (X,Y transpose)
</pre>
<p>See <i>examples/knights-oeis.pl</i> for a sample program printing the values of A068608.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::SquareSpiral</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
