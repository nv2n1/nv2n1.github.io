---
title: "Math::PlanePath::SacksSpiral(3)"
name: "math-planepath-sacksspiral"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-sacksspiral/"
description: "Math::PlanePath::SacksSpiral – circular spiral squaring each revolution"
---

<p>Math::PlanePath::SacksSpiral -- circular spiral squaring each revolution</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::SacksSpiral;
 my $path = Math::PlanePath::SacksSpiral-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>The Sacks spiral by Robert Sacks is an Archimedean spiral with points N placed on the spiral so the perfect squares fall on a line going to the right. Read more at</p>

<p>&lt;http://www.numberspiral.com&gt;</p>
<p>An Archimedean spiral means radial distance a constant factor of the angle, and so each loop a constant distance out from the preceding loop, in this case 1 unit out. The polar coordinates are</p>

<pre>    R = sqrt(N)
    theta = sqrt(N) * 2pi
</pre>
<p>which comes out roughly as</p>

<pre>                    18
          19   11        10  17
                     5
             
    20  12  6   2
                   0  1   4   9  16  25
                   3
      21   13   7        8
                             15   24
                    14
               22        23
</pre>
<p>The X,Y positions returned are fractional, except for the perfect squares on the positive X axis at X=0,1,2,3,etc. The perfect squares are the closest points, at 1 unit apart. Other points are a little further apart.</p>
<p>The arms going to the right like N=5,10,17,etc or N=8,15,24,etc are constant offsets from the perfect squares, ie. d^2 + c for positive or negative integer c. To the left the central arm N=2,6,12,20,etc is the pronic numbers d^2 + d = d*(d+1), half way between the successive perfect squares. Other arms going to the left are offsets from that, ie. d*(d+1) + c for integer c.</p>
<p>Euler's quadratic d^2+d+41 is one such arm going left. Low values loop around a few times before straightening out at about y=-127. This quadratic has relatively many primes and in a plot of primes on the spiral it can be seen standing out from its surrounds.</p>
<p>Plotting various quadratic sequences of points can form attractive patterns. For example the triangular numbers k*(k+1)/2 come out as spiral arcs going clockwise and anti-clockwise.</p>
<p>See <i>examples/sacks-xpm.pl</i> for a complete program plotting the spiral points to an XPM image.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::SacksSpiral-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. <p>$n can be any value &quot;$n &gt;= 0&quot; and fractions give positions on the spiral in between the integer points.</p> <p>For &quot;$n &lt; 0&quot; the return is an empty list, it being considered there are no negative points in the spiral.</p> </dd> 
<dt>&quot;$rsquared = $path-&gt;n_to_rsquared ($n)&quot;</dt> 
<dd>Return the radial distance R^2 of point $n, or &quot;undef&quot; if there's no point $n. This is simply $n itself, since R=sqrt(N).</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return an integer point number for coordinates &quot;$x,$y&quot;. Each integer N is considered the centre of a circle of diameter 1 and an &quot;$x,$y&quot; within that circle returns N. <p>The unit spacing of the spiral means those circles don't overlap, but they also don't cover the plane and if &quot;$x,$y&quot; is not within one then the return is &quot;undef&quot;.</p> </dd>
</dl> <h3>Descriptive Methods</h3>
<dl> 
<dt>&quot;$dx = $path-&gt;dx_minimum()&quot;</dt> 
 
<dt>&quot;$dx = $path-&gt;dx_maximum()&quot;</dt> 
 
<dt>&quot;$dy = $path-&gt;dy_minimum()&quot;</dt> 
 
<dt>&quot;$dy = $path-&gt;dy_maximum()&quot;</dt> 
<dd>dX and dY have minimum -pi=-3.14159 and maximum pi=3.14159. The loop beginning at N=2^k is approximately a polygon of 2k+1 many sides and radius R=k. Each side is therefore  <pre>    side = sin(2pi/(2k+1)) * k
        -&gt; 2pi/(2k+1) * k
        -&gt; pi
    </pre> </dd> 
<dt>&quot;$str = $path-&gt;figure ()&quot;</dt> 
<dd>Return &quot;circle&quot;.</dd>
</dl> <h2>FORMULAS</h2> <h3>Rectangle to N Range</h3>
<p>R=sqrt(N) here is the same as in the &quot;TheodorusSpiral&quot; and the code is shared here. See &quot;Rectangle to N Range&quot; in Math::PlanePath::TheodorusSpiral.</p>
<p>The accuracy could be improved here by taking into account the polar angle of the corners which are candidates for the maximum radius. On the X axis the stripes of N are from X-0.5 to X+0.5, but up on the Y axis it's 0.25 further out at Y-0.25 to Y+0.75. The stripe the corner falls in can thus be biased by theta expressed as a fraction 0 to 1 around the plane.</p>
<p>An exact theta 0 to 1 would require an arctan, but approximations 0, 0.25, 0.5, 0.75 from the quadrants, or eighths of the plane by X&gt;Y etc diagonals. As noted for the Theodorus spiral the over-estimate from ignoring the angle is at worst R many points, which corresponds to a full loop here. Using the angle would reduce that to 1/4 or 1/8 etc of a loop.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::PyramidRows, Math::PlanePath::ArchimedeanChords, Math::PlanePath::TheodorusSpiral, Math::PlanePath::VogelFloret</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
