---
title: "Math::PlanePath::MPeaks(3)"
name: "math-planepath-mpeaks"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-mpeaks/"
description: "Math::PlanePath::MPeaks – points in expanding M shape"
---

<p>Math::PlanePath::MPeaks -- points in expanding M shape</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::MPeaks;
 my $path = Math::PlanePath::MPeaks-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path puts points in layers of an &quot;M&quot; shape</p>

<pre>         41                              49         7
         40  42                      48  50         6
         39  22  43              47  28  51         5
         38  21  23  44      46  27  29  52         4
         37  20   9  24  45  26  13  30  53         3
         36  19   8  10  25  12  14  31  54         2
         35  18   7   2  11   4  15  32  55         1
         34  17   6   1   3   5  16  33  56     &lt;- Y=0
                          ^
         -4  -3  -2  -1  X=0  1   2   3   4
</pre>
<p>N=1 to N=5 is the first &quot;M&quot; shape, then N=6 to N=16 on top of that, etc. The centre goes half way down. Reckoning the N=1 to N=5 as layer d=1 then</p>

<pre>    Xleft = -d
    Xright = d
    Ypeak = 2*d - 1
    Ycentre = d - 1
</pre>
<p>Each &quot;M&quot; is 6 points longer than the preceding. The verticals are each 2 longer, and the centre diagonals each 1 longer. This step 6 is similar to the &quot;HexSpiral&quot;.</p>
<p>The octagonal numbers N=1,8,21,40,65,etc k*(3k-2) are a straight line of slope 2 going up to the left. The octagonal numbers of the second kind N=5,16,33,56,etc k*(3k+2) are along the X axis to the right.</p> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start, in the same pattern. For example to start at 0,</p>

<pre>    n_start =&gt; 0
    40                              48
    39  41                      47  49
    38  21  42              46  27  50
    37  20  22  43      45  26  28  51
    36  19   8  23  44  25  12  29  52
    35  18   7   9  24  11  13  30  53
    34  17   6   1  10   3  14  31  54
    33  16   5   0   2   4  15  32  55
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::MPeaks-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. <p>For &quot;$n &lt; 0.5&quot; the return is an empty list, it being considered there are no negative points.</p> </dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. $x and $y are each rounded to the nearest integer which has the effect of treating points as a squares of side 1, so the half-plane y&gt;=-0.5 is entirely covered.</dd>
</dl> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A045944&gt; (etc)</p>

<pre>    n_start=1 (the default)
      A045944    N on X axis &gt;= 1, extra initial 0
                   being octagonal numbers second kind
      A056106    N on Y axis, extra initial 1
      A056109    N on X negative axis &lt;= -1
    n_start=0
      A049450    N on Y axis, extra initial 0, 2*pentagonal
    n_start=2
      A027599    N on Y axis, extra initial 6,2
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::PyramidSides</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
