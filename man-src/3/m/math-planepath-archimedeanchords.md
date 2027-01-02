---
title: "Math::PlanePath::ArchimedeanChords(3)"
name: "math-planepath-archimedeanchords"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-archimedeanchords/"
description: "Math::PlanePath::ArchimedeanChords – radial spiral chords"
---

<p>Math::PlanePath::ArchimedeanChords -- radial spiral chords</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::ArchimedeanChords;
 my $path = Math::PlanePath::ArchimedeanChords-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path puts points at unit chord steps along an Archimedean spiral. The spiral goes outwards by 1 unit each revolution and the points are spaced 1 apart.</p>

<pre>    R = theta/(2*pi)
</pre>
<p>The result is roughly</p>

<pre>                         31              
                   32          30         ...                3
             33                   29
                      14
       34       15          13          28    50             2
                                  12
             16        3
    35                       2             27    49          1
                    4                11
          17
    36           5        0     1          26    48     &lt;- Y=0
                                     10
          18
    37              6                      25    47         -1
                                   9
             19        7     8          24    46
       38                                                   -2
                20                23
          39          21    22             45
                                                            -3
                40                   44
                   41    42    43
                          ^
       -3    -2    -1    X=0    1     2     3     4
</pre>
<p>X,Y positions returned are fractional. Each revolution is about 2*pi longer than the previous, so the effect is a kind of 6.28 increment looping.</p>
<p>Because the spacing is by unit chords, adjacent unit circles centred on each N position touch but don't overlap. The spiral spacing of 1 unit per revolution means they don't overlap radially either.</p>
<p>The unit chords here are a little like the &quot;TheodorusSpiral&quot;. But the &quot;TheodorusSpiral&quot; goes by unit steps at a fixed right-angle and approximates an Archimedean spiral (of 3.14 radial spacing). Whereas this &quot;ArchimedeanChords&quot; is an actual Archimedean spiral (of radial spacing 1), with unit steps angling along that.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::ArchimedeanChords-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. <p>$n can be any value &quot;$n &gt;= 0&quot; and fractions give positions on the chord between the integer points (ie. straight line between the points). &quot;$n==0&quot; is the origin 0,0.</p> <p>For &quot;$n &lt; 0&quot; the return is an empty list, it being considered there are no negative points in the spiral.</p> </dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return an integer point number for coordinates &quot;$x,$y&quot;. Each integer N is considered the centre of a circle of diameter 1 and an &quot;$x,$y&quot; within that circle returns N. <p>The unit spacing of the spiral means those circles don't overlap, but they also don't cover the plane and if &quot;$x,$y&quot; is not within one then the return is &quot;undef&quot;.</p> <p>The current implementation is a bit slow.</p> </dd> 
<dt>&quot;$n = $path-&gt;n_start ()&quot;</dt> 
<dd>Return 0, the first $n on the path.</dd> 
<dt>&quot;$str = $path-&gt;figure ()&quot;</dt> 
<dd>Return &quot;circle&quot;.</dd>
</dl> <h2>FORMULAS</h2> <h3>N to X,Y</h3>
<p>The current code keeps a position as a polar angle t and calculates an increment u needed to move along by a unit chord. If dist(u) is the straight-line distance between t and t+u, then squared is the hypotenuse</p>

<pre>    dist^2(u) =   ((t+u)/2pi*cos(t+u) - t/2pi*cos(t))^2     # X
                + ((t+u)/2pi*sin(t+u) - t/2pi*sin(t))^2     # Y
</pre>
<p>which simplifies to</p>

<pre>    dist^2(u) = [ (t+u)^2 + t^2 - 2*t*(t+u)*cos(u) ] / (4*pi^2)
</pre>
<p>Switch from cos to sin using the half angle cos(u) = 1 - 2*sin^2(u/2) in case if u is small then the cos(u) near 1.0 might lose floating point accuracy, and also as a slight simplification,</p>

<pre>    dist^2(u) = [ u^2 + 4*t*(t+u)*sin^2(u/2) ] / (4*pi^2)
</pre>
<p>Then want the u which has dist(u)=1 for a unit chord. The u*sin(u) part probably doesn't have a good closed form inverse, so the current code is a Newton/Raphson iteration on f(u) = dist^2(u)-1, seeking f(u)=0</p>

<pre>    f(u) = u^2 + 4*t*(t+u)*sin^2(u/2) - 4*pi^2
</pre>
<p>Derivative f'(u) for the slope from the cos form is</p>

<pre>    f'(u) = 2*(t+u) - 2*t*[ cos(u) - (t+u)*sin(u) ]
</pre>
<p>And again switching from cos to sin in case u is small,</p>

<pre>    f'(u) = 2*[ u + t*[2*sin^2(u/2) + (t+u)*sin(u)] ]
</pre> <h3>X,Y to N</h3>
<p>A given x,y point is at a fraction of a revolution</p>

<pre>    frac = atan2(y,x) / 2pi     # -.5 &lt;= frac &lt;= .5
    frac += (frac &lt; 0)          # 0 &lt;= frac &lt; 1
</pre>
<p>And the nearest spiral arm measured radially from x,y is then</p>

<pre>    r = int(hypot(x,y) + .5 - frac) + frac
</pre>
<p>Perl's &quot;atan2&quot; is the same as the C library and gives -pi &lt;= angle &lt;= pi, hence allowing for frac&lt;0. It may also be &quot;unspecified&quot; for x=0,y=0, and give +/-pi for x=negzero, which has to be a special case so 0,0 gives r=0. The &quot;int&quot; rounds towards zero, so frac&gt;.5 ends up as r=0.</p>
<p>So the N point just before or after that spiral position may cover the x,y, but how many N chords it takes to get around to there is 's not so easily calculated.</p>
<p>The current code looks in saved &quot;n_to_xy()&quot; positions for an N below the target, and searches up from there until past the target and thus not covering x,y. With &quot;n_to_xy()&quot; points saved 500 apart this means searching somewhere between 1 and 500 points.</p>
<p>One possibility for calculating a lower bound for N, instead of the saved positions, and both for &quot;xy_to_n()&quot; and &quot;rect_to_n_range()&quot;, would be to add up chords in circles. A circle of radius k fits pi/arcsin(1/2k) many unit chords, so</p>

<pre>             k=floor(r)     pi
    total = sum         ------------
             k=0        arcsin(1/2k)
</pre>
<p>and this is less than the chords along the spiral. Is there a good polynomial over-estimate of arcsin, to become an under-estimate total, without giving away so much?</p> <h3>Rectangle to N Range</h3>
<p>For the &quot;rect_to_n_range()&quot; upper bound, the current code takes the arc length along with spiral with the usual formula</p>

<pre>    arc = 1/4pi * (theta*sqrt(1+theta^2) + asinh(theta))
</pre>
<p>Written in terms of the r radius (theta = 2pi*r) as calculated from the biggest of the rectangle x,y corners,</p>

<pre>    arc = pi*r^2*sqrt(1+1/r^2) + asinh(2pi*r)/4pi
</pre>
<p>The arc length is longer than chords, so N=ceil(arc) is an upper bound for the N range.</p>
<p>An upper bound can also be calculated simply from the circumferences of circles 1 to r, since a spiral loop from radius k to k+1 is shorter than a circle of radius k.</p>

<pre>             k=ceil(r)
    total = sum         2pi*k
             k=1
          = pi*r*(r+1)
</pre>
<p>This is bigger than the arc length, thus a poorer upper bound, but an easier calculation. (Incidentally, for smallish r have arc length &lt;= pi*(r^2+1) which is a tighter bound and an easy calculation, but it only holds up to somewhere around r=10^7.)</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::TheodorusSpiral, Math::PlanePath::SacksSpiral</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
