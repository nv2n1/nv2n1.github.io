---
title: "Math::PlanePath::CellularRule190(3)"
name: "math-planepath-cellularrule190"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-cellularrule190/"
description: "Math::PlanePath::CellularRule190 – cellular automaton 190 and 246 points"
---

<p>Math::PlanePath::CellularRule190 -- cellular automaton 190 and 246 points</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::CellularRule190;
 my $path = Math::PlanePath::CellularRule190-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is the pattern of Stephen Wolfram's &quot;rule 190&quot; cellular automaton</p>

<p>&lt;http://mathworld.wolfram.com/Rule190.html&gt;</p>
<p>arranged as rows,</p>

<pre>    66 67 68    69 70 71    72 73 74    75 76 77    78 79 80      9
       53 54 55    56 57 58    59 60 61    62 63 64    65         8
          41 42 43    44 45 46    47 48 49    50 51 52            7
             31 32 33    34 35 36    37 38 39    40               6
                22 23 24    25 26 27    28 29 30                  5
                   15 16 17    18 19 20    21                     4
                       9 10 11    12 13 14                        3
                          5  6  7     8                           2
                             2  3  4                              1
                                1                             &lt;- Y=0
    -9 -8 -7 -6 -5 -4 -3 -2 -1 X=0 1  2  3  4  5  6  7  8  9
</pre>
<p>Each row is 3 out of 4 cells. Even numbered rows have one point on its own at the end. Each two-row group has a step of 6 more points than the previous two-row.</p>
<p>The of rightmost N=1,4,8,14,21,etc are triangular plus quarter square, ie.</p>

<pre>    Nright = triangular(Y+1) + quartersquare(Y+1)
      triangular(t)    = t*(t+1)/2
      quartersquare(t) = floor(t^2/4)
</pre>
<p>The rightmost N=1,8,21,40,65,etc on even rows Y=0,2,4,6,etc are the octagonal numbers k*(3k-2). The octagonal numbers of the &quot;second kind&quot; N=5,16,33,56,85, etc, k*(3k+2) are a straight-ish line upwards to the left.</p> <h3>Mirror</h3>
<p>The &quot;mirror =&gt; 1&quot; option gives the mirror image pattern which is &quot;rule 246&quot;. It differs only in the placement of the gaps on the even rows. The point on its own is at the left instead of the right. The numbering is still left to right.</p>

<pre>    66 67 68    69 70 71    72 73 74    75 76 77    78 79 80      9
       53    54 55 56    57 58 59    60 61 62    63 64 65         8
          41 42 43    44 45 46    47 48 49    50 51 52            7
             31    32 33 34    35 36 37    38 39 40               6
                22 23 24    25 26 27    28 29 30                  5
                   15    16 17 18    19 20 21                     4
                       9 10 11    12 13 14                        3
                          5     6  7  8                           2
                             2  3  4                              1
                                1                             &lt;- Y=0
    -9 -8 -7 -6 -5 -4 -3 -2 -1 X=0 1  2  3  4  5  6  7  8  9
</pre>
<p>Sometimes this small change to the pattern helps things line up better. For example plotting the Klaner-Rado sequence gives some unplotted lines up towards the right in the mirror 246 which are not visible in the plain 190.</p> <h3>Row Ranges</h3>
<p>The left end of each row, both ordinary and mirrored, is</p>

<pre>    Nleft = ((3Y+2)*Y + 4)/4     if Y even
            ((3Y+2)*Y + 3)/4     if Y odd
</pre>
<p>The right end is</p>

<pre>    Nright = ((3Y+8)*Y + 4)/4    if Y even
             ((3Y+8)*Y + 5)/4    if Y odd
           = Nleft(Y+1) - 1   ie. 1 before next Nleft
</pre>
<p>The row width Xmax-Xmin = 2*Y but with the gaps the number of visited points in a row is less than that,</p>

<pre>    rowpoints = 3*Y/2 + 1        if Y even
                3*(Y+1)/2        if Y odd
</pre>
<p>For any Y of course the Nleft to Nright difference is the number of points in the row too</p>

<pre>    rowpoints = Nright - Nleft + 1
</pre> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start, in the same pattern. For example to start at 0,</p>

<pre>    n_start =&gt; 0
    21 22 23    24 25 26    27 28 29          5 
       14 15 16    17 18 19    20             4 
           8  9 10    11 12 13                3 
              4  5  6     7                   2 
                 1  2  3                      1 
                    0                     &lt;- Y=0
    -5 -4 -3 -2 -1 X=0 1  2  3  4  5
</pre>
<p>The effect is to push each N rightwards by 1, and wrapping around. So the N=0,1,4,8,14,etc on the left were on the right of the default n_start=1. This also has the effect of removing the +1 in the Nright formula given above, so</p>

<pre>    Nleft = triangular(Y) + quartersquare(Y)
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::CellularRule190-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::CellularRule190-&gt;new (mirror =&gt; 1, n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path.</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. $x and $y are each rounded to the nearest integer, which has the effect of treating each cell as a square of side 1. If &quot;$x,$y&quot; is outside the pyramid or on a skipped cell the return is &quot;undef&quot;.</dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>The returned range is exact, meaning $n_lo and $n_hi are the smallest and biggest in the rectangle.</dd>
</dl> <h2>OEIS</h2>
<p>This pattern is in Sloane's Online Encyclopedia of Integer Sequences in a couple of forms,</p>

<p>&lt;http://oeis.org/A037576&gt; (etc)</p>

<pre>    A037576     whole-row used cells as bits of a bignum
    A265688       and in binary
    A071039     1/0 used and unused cells across rows
    A118111       same
    A071041     1/0 used and unused of mirrored rule 246 
    n_start=0
      A006578   N at left of each row (X=-Y),
                  and at right of each row when mirrored,
                  being triangular+quartersquare
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::CellularRule, Math::PlanePath::CellularRule54, Math::PlanePath::CellularRule57, Math::PlanePath::PyramidRows</p>
<p>Cellular::Automata::Wolfram</p>
<p>&lt;http://mathworld.wolfram.com/Rule190.html&gt;</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
