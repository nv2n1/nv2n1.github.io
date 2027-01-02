---
title: "Math::PlanePath::TriangleSpiralSkewed(3)"
name: "math-planepath-trianglespiralskewed"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-trianglespiralskewed/"
description: "Math::PlanePath::TriangleSpiralSkewed – integer points drawn around a skewed equilateral triangle"
---

<p>Math::PlanePath::TriangleSpiralSkewed -- integer points drawn around a skewed equilateral triangle</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::TriangleSpiralSkewed;
 my $path = Math::PlanePath::TriangleSpiralSkewed-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path makes an spiral shaped as an equilateral triangle (each side the same length), but skewed to the left to fit on a square grid,</p>

<pre>    16                              4
     |\
    17 15                           3
     |   \
    18  4 14                        2
     |  |\  \
    19  5  3 13                     1
     |  |   \  \
    20  6  1--2 12 ...         &lt;- Y=0
     |  |         \  \
    21  7--8--9-10-11 30           -1
     |                  \
    22-23-24-25-26-27-28-29        -2
           ^
    -2 -1 X=0 1  2  3  4  5
</pre>
<p>The properties are the same as the spread-out &quot;TriangleSpiral&quot;. The triangle numbers fall on straight lines as they do in the &quot;TriangleSpiral&quot; but the skew means the top corner goes up at an angle to the vertical and the left and right downwards are different angles plotted (but are symmetric by N count).</p> <h3>Skew Right</h3>
<p>Option &quot;skew =&gt; 'right'&quot; directs the skew towards the right, giving</p>

<pre>      4                  16      skew=&quot;right&quot;
                        / |
      3               17 15
                     /    |
      2            18  4 14
                  /  / |  |
      1        ...  5  3 13
                  /    |  |
    Y=0 -&gt;       6  1--2 12
               /          |
     -1       7--8--9-10-11
                    ^
             -2 -1 X=0 1  2
</pre>
<p>This is a shear &quot;X -&gt; X+Y&quot; of the default skew=&quot;left&quot; shown above. The coordinates are related by</p>

<pre>    Xright = Xleft + Yleft         Xleft = Xright - Yright
    Yright = Yleft                 Yleft = Yright
</pre> <h3>Skew Up</h3>
<pre>      2       16-15-14-13-12-11      skew=&quot;up&quot;
               |            /   
      1       17  4--3--2 10
               |  |   /  /  
    Y=0 -&gt;    18  5  1  9 
               |  |   /  
     -1      ...  6  8 
                  |/  
     -2           7 
                    ^
             -2 -1 X=0 1  2
</pre>
<p>This is a shear &quot;Y -&gt; X+Y&quot; of the default skew=&quot;left&quot; shown above. The coordinates are related by</p>

<pre>    Xup = Xleft                 Xleft = Xup
    Yup = Yleft + Xleft         Yleft = Yup - Xup
</pre> <h3>Skew Down</h3>
<pre>      2          ..-18-17-16       skew=&quot;down&quot;
                           |  
      1        7--6--5--4 15 
                \       |  | 
    Y=0 -&gt;        8  1  3 14 
                   \  \ |  | 
     -1              9  2 13 
                      \    | 
     -2                10 12 
                         \ | 
                          11 
                     ^
              -2 -1 X=0 1  2
</pre>
<p>This is a rotate by -90 degrees of the skew=&quot;up&quot; above. The coordinates are related</p>

<pre>    Xdown = Yup          Xup = - Ydown
    Ydown = - Xup        Yup = Xdown
</pre>
<p>Or related to the default skew=&quot;left&quot; by</p>

<pre>    Xdown = Yleft + Xleft        Xleft = - Ydown
    Ydown = - Xleft              Yleft = Xdown + Ydown
</pre> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start, with the same shape etc. For example to start at 0,</p>

<pre>    15        n_start =&gt; 0
     |\
    16 14
     |   \
    17  3 13 ...
     |  |\  \  \
    18  4  2 12 31
     |  |   \  \  \
    19  5  0--1 11 30
     |  |         \  \
    20  6--7--8--9-10 29
     |                  \
    21-22-23-24-25-26-27-28
</pre>
<p>With this adjustment for example the X axis N=0,1,11,30,etc is (9X-7)*X/2, the hendecagonal numbers (11-gonals). And South-East N=0,8,25,etc is the hendecagonals of the second kind, (9Y-7)*Y/2 with Y negative.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::TriangleSpiralSkewed-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::TriangleSpiralSkewed-&gt;new (skew =&gt; $str, n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new skewed triangle spiral object. The &quot;skew&quot; parameter can be  <pre>    &quot;left&quot;    (the default)
    &quot;right&quot;
    &quot;up&quot;
    &quot;down&quot;
    </pre> </dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. $x and $y are each rounded to the nearest integer, which has the effect of treating each N in the path as centred in a square of side 1, so the entire plane is covered.</dd>
</dl> <h2>FORMULAS</h2> <h3>Rectangle to N Range</h3>
<p>Within each row there's a minimum N and the N values then increase monotonically away from that minimum point. Likewise in each column. This means in a rectangle the maximum N is at one of the four corners of the rectangle.</p>

<pre>              |
    x1,y2 M---|----M x2,y2        maximum N at one of
          |   |    |              the four corners
       -------O---------          of the rectangle
          |   |    |
          |   |    |
    x1,y1 M---|----M x1,y1
              |
</pre> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A117625&gt; (etc)</p>

<pre>    n_start=1, skew=&quot;left&quot; (the defaults)
      A204439     abs(dX)
      A204437     abs(dY)
      A010054     turn 1=left,0=straight, extra initial 1
      A117625     N on X axis
      A064226     N on Y axis, but without initial value=1
      A006137     N on X negative
      A064225     N on Y negative
      A081589     N on X=Y leading diagonal
      A038764     N on X=Y negative South-West diagonal
      A081267     N on X=-Y negative South-East diagonal
      A060544     N on ESE slope dX=+2,dY=-1
      A081272     N on SSE slope dX=+1,dY=-2
      A217010     permutation N values of points in SquareSpiral order
      A217291      inverse
      A214230     sum of 8 surrounding N
      A214231     sum of 4 surrounding N
    n_start=0
      A051682     N on X axis (11-gonal numbers)
      A081268     N on X=1 vertical (next to Y axis)
      A062708     N on Y axis
      A062725     N on Y negative axis
      A081275     N on X=Y+1 North-East diagonal
      A062728     N on South-East diagonal (11-gonal second kind)
      A081266     N on X=Y negative South-West diagonal
      A081270     N on X=1-Y North-West diagonal, starting N=3
      A081271     N on dX=-1,dY=2 NNW slope up from N=1 at X=1,Y=0
    n_start=-1
      A023531     turn 1=left,0=straight, being 1 at N=k*(k+3)/2
      A023532     turn 1=straight,0=left
    n_start=1, skew=&quot;right&quot;
      A204435     abs(dX)
      A204437     abs(dY)
      A217011     permutation N values of points in SquareSpiral order
                    but with 90-degree rotation
      A217292     inverse
      A214251     sum of 8 surrounding N
    n_start=1, skew=&quot;up&quot;
      A204439     abs(dX)
      A204435     abs(dY)
      A217012     permutation N values of points in SquareSpiral order
                    but with 90-degree rotation
      A217293     inverse
      A214252     sum of 8 surrounding N
    n_start=1, skew=&quot;down&quot;
      A204435     abs(dX)
      A204439     abs(dY)
</pre>
<p>The square spiral order in A217011,A217012 and their inverses has first step at 90-degrees to the first step of the triangle spiral, hence the rotation by 90 degrees when relating to the &quot;SquareSpiral&quot; path. A217010 on the other hand has no such rotation since it reckons the square and triangle spirals starting in the same direction.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::TriangleSpiral, Math::PlanePath::PyramidSpiral, Math::PlanePath::SquareSpiral</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
