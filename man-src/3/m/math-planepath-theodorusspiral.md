---
title: "Math::PlanePath::TheodorusSpiral(3)"
name: "math-planepath-theodorusspiral"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-theodorusspiral/"
description: "Math::PlanePath::TheodorusSpiral – right-angle unit step spiral"
---

<p>Math::PlanePath::TheodorusSpiral -- right-angle unit step spiral</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::TheodorusSpiral;
 my $path = Math::PlanePath::TheodorusSpiral-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path puts points on the spiral of Theodorus, also called the square root spiral.</p>

<pre>                                   61                 6
                                     60
               27 26 25 24                            5
            28            23           59
          29                 22          58           4
       30                      21         57          3
      31                         20
                   4                       56         2
     32          5    3          19
               6         2                 55         1
    33                            18
              7       0  1                 54    &lt;- Y=0
    34                           17
              8                            53        -1
    35                          16
               9                          52         -2
     36                       15
                 10         14           51          -3
      37           11 12 13            50
                                                     -4
        38                           49
          39                       48                -5
            40                  47
               41             46                     -6
                  42 43 44 45
                      ^
   -6 -5 -4 -3 -2 -1 X=0 1  2  3  4  5  6  7
</pre>
<p>Each step is a unit distance at right angles to the previous radial spoke. So for example,</p>

<pre>       3        &lt;- Y=1+1/sqrt(2)
        \
         \
         ..2    &lt;- Y=1
       ..  |
      .    |
     0-----1    &lt;- Y=0
     ^
    X=0   X=1
</pre>
<p>1 to 2 is a unit step at right angles to the 0 to 1 radial. Then 2 to 3 steps at a right angle to radial 0 to 2 which is 45 degrees, etc.</p>
<p>The radial distance 0 to 2 is <b>sqrt</b>(2), 0 to 3 is <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3), and in general</p>

<pre>    R = sqrt(N)
</pre>
<p>because each step is a right triangle with radius(N+1)^2 = radius(N)^2 + 1. The resulting shape is very close to an Archimedean spiral with successive loops increasing in radius by pi = 3.14159 or thereabouts each time.</p>
<p>X,Y positions returned are fractional and each integer N position is exactly 1 away from the previous. Fractional N values give positions on the straight line between the integer points. (An analytic continuation for a rounded curve between points is possible, but not currently implemented.)</p>
<p>Each loop is just under 2*pi^2 = 19.7392 many N points longer than the previous. This means quadratic values 9.8696*k^2 for integer k are an almost straight line. Quadratics close to 9.87 (or a square multiple of that) nearly line up. For example the 22-polygonal numbers have 10*k^2 and at low values are nearly straight because 10 is close to 9.87, but then spiral away.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<p>The code is currently implemented by adding unit steps in X,Y coordinates, so it's not particularly fast. The last X,Y is saved in the object anticipating successively higher N (not necessarily consecutive), and previous positions 1000 apart are saved for re-use or to go back.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::TheodorusSpiral-&gt;new ()&quot;</dt> 
<dd>Create and return a new Theodorus spiral object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. <p>$n can be any value &quot;$n &gt;= 0&quot; and fractions give positions on the spiral in between the integer points.</p> <p>For &quot;$n &lt; 0&quot; the return is an empty list, it being currently considered there are no negative points in the spiral. (The analytic continuation by Davis would be a possibility, though the resulting &quot;inner spiral&quot; makes positive and negative points overlap a bit. A spiral starting at X=-1 would fit in between the positive points.)</p> </dd> 
<dt>&quot;$rsquared = $path-&gt;n_to_rsquared ($n)&quot;</dt> 
<dd>Return the radial distance R^2 of point $n, or &quot;undef&quot; if $n is negative. For integer $n this is simply $n itself.</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return an integer point number for coordinates &quot;$x,$y&quot;. Each integer N is considered the centre of a circle of diameter 1 and an &quot;$x,$y&quot; within that circle returns N. <p>The unit steps of the spiral means those unit circles don't overlap, but the loops are roughly 3.14 apart so there's gaps in between. If &quot;$x,$y&quot; is not within one of the unit circles then the return is &quot;undef&quot;.</p> </dd> 
<dt>&quot;$str = $path-&gt;figure ()&quot;</dt> 
<dd>Return string &quot;circle&quot;.</dd>
</dl> <h2>FORMULAS</h2> <h3>N to RSquared</h3>
<p>For integer N the spiral has radius R=sqrt(N) and the square is simply RSquared=R^2=N. For fractional N, the point is on a straight line at right angles to the integer position, so</p>

<pre>    R = hypot(sqrt(Ninteger), Nfrac)
    RSquared = (sqrt(Ninteger))^2 + Nfrac^2
             = Ninteger + Nfrac^2
</pre> <h3>X,Y to N</h3>
<p>For a given X,Y the radius R=hypot(X,Y) determines the N position as N=R^2. An N point up to 0.5 away radially might cover X,Y, so the range of N to consider is</p>

<pre>    Nlo = (R-.5)^2
    Nhi = (R+.5)^2
</pre>
<p>A simple search is made through those N's seeking which, if any, covers X,Y. The number of N's searched is Nhi-Nlo = 2*R+1 which is about 1/3 of a loop around the spiral (2*R/2*pi*R ~= 1/3). Actually 0.51 is used so as to guard against floating point round-off, which is then about 4*.51 = 2.04*R many points.</p>
<p>The angle of the X,Y position determines which part of the spiral is intersected, but using that doesn't seem particularly easy. The angle for a given N is an arctan sum and don't currently have a good closed-form or converging series to invert, or apply some Newton's method, or whatever.</p> <h3>Rectangle to N Range</h3>
<p>For &quot;rect_to_n_range()&quot; the corner furthest from the origin determines the high N. For that corner</p>

<pre>    Rhi = hypot(xhi,yhi)
    Nhi = (Rhi+.5)^2
</pre>
<p>The extra .5 is since a unit circle figure centred as much as .5 further out might intersect the xhi,yhi. The square root <b>hypot()</b> can be avoided by the following over-estimate, and ceil can keep it in integers for integer Nhi.</p>

<pre>    Nhi = Rhi^2 + Rhi + 1/4
        &lt;= Xhi^2+Yhi^2 + Xhi+Yhi + 1      # since Rhi&lt;=Xhi+Yhi
        = Xhi*(Xhi+1) + Yhi*(Yhi+1) + 1
        &lt;= ceilXhi*(ceilXhi+1) + ceilYhi*(ceilYhi+1) + 1
</pre>
<p>With either formula the worst case is when Nhi doesn't intersect the xhi,yhi corner but is just before it, anti-clockwise. Nhi is then a full revolution bigger than it need be, depending where the other corners fall.</p>
<p>Similarly for the corner or axis crossing nearest the origin (when the origin itself isn't covered by the rectangle),</p>

<pre>    Rlo = hypot(Xlo,Ylo)
    Nlo = (Rlo-.5)^2, or 0 if origin covered by rectangle
</pre>
<p>And again in integers without a square root if desired,</p>

<pre>    Nlo = Rlo^2 - Rlo + 1/4
        &gt;= Xlo^2+Ylo^2 - (Xlo+Ylo)        # since Xlo+Ylo&gt;=Rlo
        = Xlo*(Xlo-1) + Ylo*(Ylo-1)
        &gt;= floorXlo*(floorXlo-1) + floorYlo(floorYlo-1)
</pre>
<p>The worst case is when this Nlo doesn't intersect the xlo,ylo corner but is just after it anti-clockwise, so Nlo is a full revolution smaller than it need be.</p> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A072895&gt; (etc)</p>

<pre>    A072895    N just below X axis
    A137515    N-1 just below X axis
                 counting num points for n revolutions
    A172164    loop length increases
    A164102    2*pi^2
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::ArchimedeanChords, Math::PlanePath::SacksSpiral, Math::PlanePath::MultipleRings</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
