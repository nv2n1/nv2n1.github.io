---
title: "Math::PlanePath::QuadricCurve(3)"
name: "math-planepath-quadriccurve"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-quadriccurve/"
description: "Math::PlanePath::QuadricCurve – eight segment zig-zag"
---

<p>Math::PlanePath::QuadricCurve -- eight segment zig-zag</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::QuadricCurve;
 my $path = Math::PlanePath::QuadricCurve-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is a self-similar zig-zag of eight segments,</p>

<pre>                  18-19                                       5
                   |  |                                  
               16-17 20 23-24                                 4
                |     |  |  |                            
               15-14 21-22 25-26                              3
                   |           |                         
            11-12-13    29-28-27                              2
             |           |                               
       2--3 10--9       30-31             58-59    ...        1
       |  |     |           |              |  |     |    
    0--1  4  7--8          32          56-57 60 63-64     &lt;- Y=0
          |  |              |           |     |  |       
          5--6             33-34       55-54 61-62           -1
                               |           |             
                        37-36-35    51-52-53                 -2
                         |           |                   
                        38-39 42-43 50-49                    -3
                            |  |  |     |                
                           40-41 44 47-48                    -4
                                  |  |                   
                                 45-46                       -5
    ^
   X=0 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16
</pre>
<p>The base figure is the initial N=0 to N=8,</p>

<pre>          2---3
          |   |    
      0---1   4   7---8
              |   |
              5---6
</pre>
<p>It then repeats, turned to follow edge directions, so N=8 to N=16 is the same shape going upwards, then N=16 to N=24 across, N=24 to N=32 downwards, etc.</p>
<p>The result is the base at ever greater scale extending to the right and with wiggly lines making up the segments. The wiggles don't overlap.</p>
<p>The name &quot;QuadricCurve&quot; here is a slight mistake. Mandelbrot (&quot;Fractal Geometry of Nature&quot; 1982 page 50) calls any islands initiated from a square &quot;quadric&quot;, only one of which is with sides by this eight segment expansion. This curve expansion also appears (unnamed) in Mandelbrot's &quot;How Long is the Coast of Britain&quot;, 1967.</p> <h3>Level Ranges</h3>
<p>A given replication extends to</p>

<pre>    Nlevel = 8^level
    X = 4^level
    Y = 0
    Ymax = 4^0 + 4^1 + ... + 4^level   # 11...11 in base 4
         = (4^(level+1) - 1) / 3
    Ymin = - Ymax
</pre> <h3>Turn</h3>
<p>The sequence of turns made by the curve is straightforward. In the base 8 (octal) representation of N, the lowest non-zero digit gives the turn</p>

<pre>   low digit   turn (degrees)
   ---------   --------------
      1            +90  L
      2            -90  R
      3            -90  R
      4              0
      5            +90  L
      6            +90  L
      7            -90  R
</pre>
<p>When the least significant digit is non-zero it determines the turn, to make the base N=0 to N=8 shape. When the low digit is zero it's instead the next level up, the N=0,8,16,24,etc shape which is in control, applying a turn for the subsequent base part. So for example at N=16 = 20 octal 20 is a turn -90 degrees.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::QuadricCurve-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 8**$level)&quot;.</dd>
</dl> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A133851&gt; (etc)</p>

<pre>    A332246   X coordinate
    A332247   Y coordinate
    A133851   Y at N=2^k, being successive powers 2^j at k=1mod4
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::QuadricIslands, Math::PlanePath::KochCurve</p>
<p>Math::Fractal::Curve -- its <i>examples/generator4.pl</i> is this curve</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
