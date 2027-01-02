---
title: "Math::PlanePath::CellularRule54(3)"
name: "math-planepath-cellularrule54"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-cellularrule54/"
description: "Math::PlanePath::CellularRule54 – cellular automaton points"
---

<p>Math::PlanePath::CellularRule54 -- cellular automaton points</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::CellularRule54;
 my $path = Math::PlanePath::CellularRule54-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is the pattern of Stephen Wolfram's &quot;rule 54&quot; cellular automaton</p>

<p>&lt;http://mathworld.wolfram.com/Rule54.html&gt;</p>
<p>arranged as rows,</p>

<pre>    29 30 31  . 32 33 34  . 35 36 37  . 38 39 40     7
       25  .  .  . 26  .  .  . 27  .  .  . 28        6
          16 17 18  . 19 20 21  . 22 23 24           5
             13  .  .  . 14  .  .  . 15              4
                 7  8  9  . 10 11 12                 3
                    5  .  .  .  6                    2
                       2  3  4                       1
                          1                      &lt;- Y=0
    -7 -6 -5 -4 -3 -2 -1 X=0 1  2  3  4  5  6  7
</pre>
<p>The initial figure N=1,2,3,4 repeats in two-row groups with 1 cell gap between figures. Each two-row group has one extra figure, for a step of 4 more points than the previous two-row.</p>
<p>The rightmost N on the even rows Y=0,2,4,6 etc is the hexagonal numbers N=1,6,15,28, etc k*(2k-1). The hexagonal numbers of the &quot;second kind&quot; 1, 3, 10, 21, 36, etc j*(2j+1) are a steep sloping line upwards in the middle too. Those two taken together are the triangular numbers 1,3,6,10,15 etc, k*(k+1)/2.</p>
<p>The 18-gonal numbers 18,51,100,etc are the vertical line at X=-3 on every fourth row Y=5,9,13,etc.</p> <h3>Row Ranges</h3>
<p>The left end of each row is</p>

<pre>    Nleft = Y*(Y+2)/2 + 1     if Y even
            Y*(Y+1)/2 + 1     if Y odd
</pre>
<p>The right end is</p>

<pre>    Nright = (Y+1)*(Y+2)/2    if Y even
             (Y+1)*(Y+3)/2    if Y odd
           = Nleft(Y+1) - 1   ie. 1 before next Nleft
</pre>
<p>The row width Xmax-Xmin is 2*Y but with the gaps the number of visited points in a row is less than that, being either about 1/4 or 3/4 of the width on even or odd rows.</p>

<pre>    rowpoints = Y/2 + 1        if Y even
                3*(Y+1)/2      if Y odd
</pre>
<p>For any Y of course the Nleft to Nright difference is the number of points in the row too</p>

<pre>    rowpoints = Nright - Nleft + 1
</pre> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start, in the same pattern. For example to start at 0,</p>

<pre>    n_start =&gt; 0
    15 16 17    18 19 20    21 22 23           5 
       12          13          14              4 
           6  7  8     9 10 11                 3 
              4           5                    2 
                 1  2  3                       1 
                    0                      &lt;- Y=0
    -5 -4 -3 -2 -1 X=0 1  2  3  4  5
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::CellularRule54-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::CellularRule54-&gt;new (n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path.</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. $x and $y are each rounded to the nearest integer, which has the effect of treating each cell as a square of side 1. If &quot;$x,$y&quot; is outside the pyramid or on a skipped cell the return is &quot;undef&quot;.</dd>
</dl> <h2>OEIS</h2>
<p>This pattern is in Sloane's Online Encyclopedia of Integer Sequences in a couple of forms,</p>

<p>&lt;http://oeis.org/A118108&gt; (etc)</p>

<pre>    A118108    whole-row used cells as bits of a bignum
    A118109    1/0 used and unused cells across rows
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::CellularRule, Math::PlanePath::CellularRule57, Math::PlanePath::CellularRule190, Math::PlanePath::PyramidRows</p>
<p>Cellular::Automata::Wolfram</p>
<p>&lt;http://mathworld.wolfram.com/Rule54.html&gt;</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
