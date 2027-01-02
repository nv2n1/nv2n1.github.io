---
title: "Math::PlanePath::DiamondSpiral(3)"
name: "math-planepath-diamondspiral"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-diamondspiral/"
description: "Math::PlanePath::DiamondSpiral – integer points around a diamond shaped spiral"
---

<p>Math::PlanePath::DiamondSpiral -- integer points around a diamond shaped spiral</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::DiamondSpiral;
 my $path = Math::PlanePath::DiamondSpiral-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path makes a diamond shaped spiral.</p>

<pre>                19                    3
              /    \
            20   9  18                2
          /    /   \   \
        21  10   3   8  17            1
      /    /   /   \  \   \
    22  11   4   1---2   7  16    &lt;- Y=0
      \    \   \       /   /
        23  12   5---6  15  ...      -1
          \   \        /   /
            24  13--14  27           -2
              \        /
                25--26               -3
                 ^
    -3  -2  -1  X=0  1   2   3
</pre>
<p>This is not simply the &quot;SquareSpiral&quot; rotated, it spirals around faster, with side lengths following a pattern 1,1,1,1, 2,2,2,2, 3,3,3,3, etc, if the flat kink at the bottom (like N=13 to N=14) is treated as part of the lower right diagonal.</p>
<p>Going diagonally on the sides as done here is like cutting the corners of the &quot;SquareSpiral&quot;, which is how it gets around in fewer steps than the &quot;SquareSpiral&quot;. See &quot;PentSpiralSkewed&quot;, &quot;HexSpiralSkewed&quot; and &quot;HeptSpiralSkewed&quot; for similar cutting just 3, 2 or 1 of the corners.</p>
<p>N=1,5,13,25,etc on the Y negative axis is the &quot;centred square numbers&quot; 2*k*(k+1)+1.</p> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start, with the same shape etc. For example to start at 0,</p>

<pre>    n_start =&gt; 0         18
                       /   \  
                     19   8  17 
                   /   /   \   \  
                 20   9   2   7  16 
               /   /   /   \   \   \  
             21  10   3   0-- 1   6  15 
               \   \   \       /   /
                 22  11   4-- 5  14  ...
                   \   \       /   /
                     23  12--13  26 
                       \       / 
                         24--25
</pre>
<p>N=0,1,6,15,28,etc on the X axis is the hexagonal numbers k*(2k-1). N=0,3,10,21,36,etc on the negative X axis is the hexagonal numbers of the &quot;second kind&quot; k*(2k-1) for k&lt;0. Combining those two is the triangular numbers 0,1,3,6,10,15,21,etc, k*(k+1)/2, on the X axis alternately positive and negative.</p>
<p>N=0,2,8,18,etc on the Y axis is 2*squares, 2*Y^2. N=0,4,12,24,etc on the negative Y axis is 2*pronic, 2*Y*(Y+1).</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::DiamondSpiral-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::DiamondSpiral-&gt;new (n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new diamond spiral object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. <p>For &quot;$n &lt; 1&quot; the return is an empty list, it being considered the path starts at 1.</p> </dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. $x and $y are each rounded to the nearest integer, which has the effect of treating each point in the path as a square of side 1, so the entire plane is covered.</dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>The returned range is exact, meaning $n_lo and $n_hi are the smallest and biggest in the rectangle.</dd>
</dl> <h2>FORMULAS</h2> <h3>Rectangle to N Range</h3>
<p>Within each row N increases as X moves away from the Y axis, and within each column similarly N increases as Y moves away from the X axis. So in a rectangle the maximum N is at one of the four corners.</p>

<pre>              |
    x1,y2 M---|----M x2,y2
          |   |    |
       -------O---------
          |   |    |
          |   |    |
    x1,y1 M---|----M x1,y1
              |
</pre>
<p>For any two columns x1 and x2 with x1&lt;x2, the values in column x2 are all bigger if x2&gt;-x1. This is so even when x1 and x2 are on the same side of the origin, ie. both positive or both negative.</p>
<p>For any two rows y1 and y2, the values in the part of the row with X&gt;0 are bigger if y2&gt;=-y1, and in the part of the row with X&lt;=0 it's y2&gt;-y1, or equivalently y2&gt;=-y1+1. So the biggest corner is at</p>

<pre>    max_x = (x2 &gt; -x1             ? x2 : x1)
    max_y = (y2 &gt;= -y1+(max_x&lt;=0) ? y2 : y1)
</pre>
<p>The minimum is similar but a little simpler. In any column the minimum is at Y=0, and in any row the minimum is at X=0. So at 0,0 if that's in the rectangle, or the edge on the side nearest the origin when not.</p>

<pre>    min_x = / if x2 &lt; 0 then x2
            | if x1 &gt; 0 then x1
            \ else           0
    min_y = / if y2 &lt; 0 then y2
            | if y1 &gt; 0 then y1
            \ else           0
</pre> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A010751&gt; (etc)</p>

<pre>    n_start=1
      A130883    N on X axis, 2*n^2-n+1
      A058331    N on Y axis, 2*n^2 + 1
      A001105    N on column X=1, 2*n^2
      A084849    N on X negative axis, 2*n^2+n+1
      A001844    N on Y negative axis, centred squares 2*n^2+2n+1
      A215471    N with &gt;=5 primes among its 8 neighbours
      A215468    sum 8 neighbours N
      A217015    N permutation points order SquareSpiral rotate -90,
                   value DiamondSpiral N at each
      A217296    inverse permutation
    n_start=0
      A010751    X coordinate, runs 1 inc, 2 dec, 3 inc, etc
      A305258    Y coordinate
      A053616    abs(Y), runs k to 0 to k
      A000384    N on X axis, hexagonal numbers
      A001105    N on Y axis, 2*n^2 (and cf similar A184636)
      A014105    N on X negative axis, second hexagonals
      A046092    N on Y negative axis, 2*pronic
      A003982    delta(abs(X)+abs(Y)), 1 when N on Y negative axis
                   which is where move &quot;outward&quot; to next ring
    n_start=-1
      A188551    N positions of turns, from N=1 up
      A188552      and which are primes
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::DiamondArms, Math::PlanePath::AztecDiamondRings, Math::PlanePath::SquareSpiral, Math::PlanePath::HexSpiralSkewed, Math::PlanePath::PyramidSides, Math::PlanePath::ToothpickSpiral</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
