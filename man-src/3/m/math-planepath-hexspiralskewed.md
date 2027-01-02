---
title: "Math::PlanePath::HexSpiralSkewed(3)"
name: "math-planepath-hexspiralskewed"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-hexspiralskewed/"
description: "Math::PlanePath::HexSpiralSkewed – integer points around a skewed hexagonal spiral"
---

<p>Math::PlanePath::HexSpiralSkewed -- integer points around a skewed hexagonal spiral</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::HexSpiralSkewed;
 my $path = Math::PlanePath::HexSpiralSkewed-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path makes a hexagonal spiral with points skewed so as to fit a square grid and fully cover the plane.</p>

<pre>    13--12--11   ...              2
     |         \   \
    14   4---3  10  23            1
     |   |     \   \   \
    15   5   1---2   9  22    &lt;- Y=0
      \   \          |   | 
        16   6---7---8  21       -1
          \              |    
            17--18--19--20       -2
     ^   ^   ^   ^   ^   ^ 
    -2  -1  X=0  1   2   3  ...
</pre>
<p>The kinds of N=3*k^2 numbers which fall on straight lines in the plain &quot;HexSpiral&quot; also fall on straight lines when skewed. See Math::PlanePath::HexSpiral for notes on this.</p> <h3>Skew</h3>
<p>The skewed path is the same shape as the plain &quot;HexSpiral&quot;, but fits more points on a square grid. The skew pushes the top horizontal to the left, as shown by the following parts, and the bottom horizontal is similarly skewed but to the right.</p>

<pre>    HexSpiralSkewed               HexSpiral
    13--12--11                   13--12--11       
     |         \                /          \      
    14          10            14            10    
     |             \         /                \  
    15               9     15                   9
    -2  -1  X=0  1   2     -4 -3 -2  X=0  2  3  4
</pre>
<p>In general the coordinates can be converted each way by</p>

<pre>    plain X,Y -&gt; skewed (X-Y)/2, Y
    skewed X,Y -&gt; plain 2*X+Y, Y
</pre> <h2>Corners</h2>
<p>&quot;HexSpiralSkewed&quot; is similar to the &quot;SquareSpiral&quot; but cuts off the top-right and bottom-left corners so that each loop is 6 steps longer than the previous, whereas for the &quot;SquareSpiral&quot; it's 8. See &quot;Corners&quot; in Math::PlanePath::SquareSpiral for other corner cutting.</p> <h3>Wider</h3>
<p>An optional &quot;wider&quot; parameter makes the path wider, stretched along the top and bottom horizontals. For example</p>

<pre>    $path = Math::PlanePath::HexSpiralSkewed-&gt;new (wider =&gt; 2);
</pre>
<p>gives</p>

<pre>    21--20--19--18--17                    2
     |                 \    
    22   8---7---6---5  16                1
     |   |             \   \    
    23   9   1---2---3---4  15        &lt;- Y=0
      \   \                  |     
       24   10--11--12--13--14  ...      -1
          \                      |    
            25--26--27--28--29--30       -2
     ^   ^   ^   ^   ^   ^   ^   ^ 
    -4  -3  -2  -1  X=0  1   2   3  ...
</pre>
<p>The centre horizontal from N=1 is extended by &quot;wider&quot; many further places, then the path loops around that shape. The starting point 1 is shifted to the left by wider/2 places (rounded up to an integer) to keep the spiral centred on the origin X=0,Y=0.</p>
<p>Each loop is still 6 longer than the previous, since the widening is basically a constant amount added into each loop. The result is the same as the plain &quot;HexSpiral&quot; of the same widening too. The effect looks better in the plain &quot;HexSpiral&quot;.</p> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start with the same shape etc. For example to start at 0,</p>

<pre>    n_start =&gt; 0
    27  26  25  24                            3
    28  12  11  10  23                        2
    29  13   3   2   9  22                    1
    30  14   4   0   1   8  21 ...       &lt;- Y=0
        31  15   5   6   7  20  39           -1
            32  16  17  18  19  38           -2
                33  34  35  36  37           -3
                 
    -3  -2  -1  X=0  1   2   3   4
</pre>
<p>In this numbering the X axis N=0,1,8,21,etc is the octagonal numbers 3*X*(X+1).</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::HexSpiralSkewed-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::HexSpiralSkewed-&gt;new (wider =&gt; $w)&quot;</dt> 
<dd>Create and return a new hexagon spiral object. An optional &quot;wider&quot; parameter widens the spiral path, it defaults to 0 which is no widening.</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. $x and $y are each rounded to the nearest integer, which has the effect of treating each point in the path as a square of side 1.</dd>
</dl> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A056105&gt; (etc)</p>

<pre>    A056105    N on X axis, 3n^2-2n+1
    A056106    N on Y axis, 3n^2-n+1
    A056107    N on North-West diagonal, 3n^2+1
    A056108    N on X negative axis, 3n^2+n+1
    A056109    N on Y negative axis, 3n^2+2n+1
    A003215    N on South-East diagonal, centred hexagonals
    n_start=0
      A000567    N on X axis, octagonal numbers
      A049450    N on Y axis
      A049451    N on X negative axis
      A045944    N on Y negative axis, octagonal numbers second kind
      A062783    N on X=Y diagonal north-east
      A033428    N on north-west diagonal, 3*k^2
      A063436    N on south-west diagonal
      A028896    N on south-east diagonal
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::HexSpiral, Math::PlanePath::HeptSpiralSkewed, Math::PlanePath::PentSpiralSkewed, Math::PlanePath::DiamondSpiral</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
