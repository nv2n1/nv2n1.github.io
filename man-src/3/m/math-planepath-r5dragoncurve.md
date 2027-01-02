---
title: "Math::PlanePath::R5DragonCurve(3)"
name: "math-planepath-r5dragoncurve"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-r5dragoncurve/"
description: "Math::PlanePath::R5DragonCurve – radix 5 dragon curve"
---

<p>Math::PlanePath::R5DragonCurve -- radix 5 dragon curve</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::R5DragonCurve;
 my $path = Math::PlanePath::R5DragonCurve-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path is a &quot;DDUU&quot; turn pattern similar in nature to the terdragon but on a square grid and with 5 segments instead of 3.</p>

<pre>             31-----30     27-----26                                  5
              |      |      |      |
             32---29/33--28/24----25                                  4
                     |      |
             35---34/38--39/23----22     11-----10      7------6      3
              |      |             |      |      |      |      |
             36---37/41--20/40--21/17--16/12---13/9----8/4-----5      2
                     |      |      |      |      |      |
    --50     47---42/46--19/43----18     15-----14      3------2      1
       |      |      |      |                                  |
    49/53--48/64  45/65--44/68    69                    0------1  &lt;-Y=0
       ^      ^      ^      ^      ^      ^      ^      ^      ^
      -7     -6     -5     -4     -3     -2     -1     X=0     1
</pre>
<p>The name &quot;R5&quot; is by Jorg Arndt. The base figure is an &quot;S&quot; shape</p>

<pre>    4----5
    |
    3----2
         |
    0----1
</pre>
<p>which then repeats in self-similar style, so N=5 to N=10 is a copy rotated +90 degrees, as per the direction of the N=1 to N=2 segment.</p>

<pre>    10    7----6
     |    |    |  &lt;- repeat rotated +90
     9---8,4---5
          |
          3----2
               |
          0----1
</pre>
<p>Like the terdragon there are no reversals or mirroring. Each replication is the plain base curve.</p>
<p>The shape of N=0,5,10,15,20,25 repeats the initial N=0 to N=5,</p>

<pre>           25                          4
          /
         /           10__              3
        /           /    ----___
      20__         /            5      2
          ----__  /            /
                15            /        1
                            /
                           0       &lt;-Y=0
       ^    ^    ^    ^    ^    ^
      -4   -3   -2   -1   X=0   1
</pre>
<p>The curve never crosses itself. The vertices touch at corners like N=4 and N=8 above, but no edges repeat.</p> <h3>Spiralling</h3>
<p>The first step N=1 is to the right along the X axis and the path then slowly spirals anti-clockwise and progressively fatter. The end of each replication is</p>

<pre>    Nlevel = 5^level
</pre>
<p>Each such point is at arctan(2/1)=63.43 degrees further around from the previous,</p>

<pre>    Nlevel     X,Y     angle (degrees)
    ------    -----    -----
      1        1,0         0
      5        2,1        63.4
     25       -3,4      2*63.4 = 126.8
    125      -11,-2     3*63.4 = 190.3
</pre> <h3>Arms</h3>
<p>The curve fills a quarter of the plane and four copies mesh together perfectly rotated by 90, 180 and 270 degrees. The &quot;arms&quot; parameter can choose 1 to 4 such curve arms successively advancing.</p>
<p>&quot;arms =&gt; 4&quot; begins as follows. N=0,4,8,12,16,etc is the first arm (the same shape as the plain curve above), then N=1,5,9,13,17 the second, N=2,6,10,14 the third, etc.</p>

<pre>    arms =&gt; 4
                    16/32---20/63
                      |
    21/60    9/56----5/12----8/59
      |       |       |       |
    17/33--- 6/13--0/1/2/3---4/15---19/35
              |       |       |       |
            10/57----7/14---11/58   23/62
                      |
            22/61---18/34
</pre>
<p>With four arms every X,Y point is visited twice, except the origin 0,0 where all four begin. Every edge between the points is traversed once.</p> <h3>Tiling</h3>
<p>The little &quot;S&quot; shapes of the N=0to5 base shape tile the plane with 2x1 bricks and 1x1 holes in the following pattern,</p>

<pre>    +--+-----|  |--+--+-----|  |--+--+---
    |  |     |  |  |  |     |  |  |  |
    |  |-----+-----|  |-----+-----|  |---
    |  |  |  |     |  |  |  |     |  |  |
    +-----|  |-----+-----|  |-----+-----+
    |     |  |  |  |     |  |  |  |     |
    +-----+-----|  |-----+-----|  |-----+
    |  |  |     |  |  |  |     |  |  |  |
    ---|  |-----+-----|  |-----+-----|  |
       |  |  |  |     |  |  |  |     |  |
    ---+-----|  |-----o-----|  |-----+---
    |  |     |  |  |  |     |  |  |  |
    |  |-----+-----|  |-----+-----|  |---
    |  |  |  |     |  |  |  |     |  |  |
    +-----|  |-----+-----|  |-----+-----+
    |     |  |  |  |     |  |  |  |     |
    +-----+-----|  |-----+-----|  |-----+
    |  |  |     |  |  |  |     |  |  |  |
    ---|  |-----+-----|  |-----+-----|  |
       |  |  |  |     |  |  |  |     |  |
    ---+--+--|  |-----+--+--|  |-----+--+
</pre>
<p>This is the curve with each segment N=2mod5 to N=3mod5 omitted. A 2x1 block has 6 edges but the &quot;S&quot; traverses just 4 of them. The way the blocks mesh meshes together mean the other 2 edges are traversed by another brick, possibly a brick on another arm of the curve.</p>
<p>This tiling is also found for example at</p>

<p>&lt;http://tilingsearch.org/HTML/data182/AL04.html&gt;</p><p>Or with enlarged square part, &lt;http://tilingsearch.org/HTML/data149/L3010.html&gt;</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::R5DragonCurve-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::R5DragonCurve-&gt;new (arms =&gt; 4)&quot;</dt> 
<dd>Create and return a new path object. <p>The optional &quot;arms&quot; parameter can make 1 to 4 copies of the curve, each arm successively advancing.</p> </dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list. <p>Fractional $n gives an X,Y position along a straight line between the integer positions.</p> </dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. If there's nothing at &quot;$x,$y&quot; then return &quot;undef&quot;. <p>The curve can visit an &quot;$x,$y&quot; twice. The smallest of the these N values is returned.</p> </dd> 
<dt>&quot;@n_list = $path-&gt;xy_to_n_list ($x,$y)&quot;</dt> 
<dd>Return a list of N point numbers for coordinates &quot;$x,$y&quot;. <p>The origin 0,0 has &quot;arms_count()&quot; many N since it's the starting point for each arm. Other points have up to two Ns for a given &quot;$x,$y&quot;. If arms=4 then every &quot;$x,$y&quot; except the origin has exactly two Ns.</p> </dd> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return 0, the first N in the path.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 5**$level)&quot;, or for multiple arms return &quot;(0, $arms * 5**$level + ($arms-1))&quot;. <p>There are 5^level segments in a curve level, so 5^level+1 points numbered from 0. For multiple arms there are arms*(5^level+1) points, numbered from 0 so n_hi = arms*(5^level+1)-1.</p> </dd>
</dl> <h2>FORMULAS</h2>
<p>Various formulas for boundary length, area, and more, can be found in the author's mathematical write-up</p>

<p>&lt;http://user42.tuxfamily.org/r5dragon/index.html&gt;</p> <h3>Turn</h3>
<p>At each point N the curve always turns 90 degrees either to the left or right, it never goes straight ahead. As per the code in Jorg Arndt's fxtbook, if N is written in base 5 then the lowest non-zero digit gives the turn</p>

<pre>    lowest non-0 digit     turn
    ------------------     ----
            1              left
            2              left
            3              right
            4              right
</pre>
<p>At a point N=digit*5^level for digit=1,2,3,4 the turn follows the shape at that digit, so two lefts then two rights,</p>

<pre>    4*5^k----5^(k+1)
     |
     |
    2*5^k----2*5^k
              |
              |
     0------1*5^k
</pre>
<p>The first and last unit segments in each level are the same direction, so at those endpoints it's the next level up which gives the turn.</p> <h3>Next Turn</h3>
<p>The turn at N+1 can be calculated in a similar way but from the lowest non-4 digit.</p>

<pre>    lowest non-4 digit     turn
    ------------------     ----
            0              left
            1              left
            2              right
            3              right
</pre>
<p>This works simply because in N=...z444 becomes N+1=...(z+1)000 and so the turn at N+1 is given by digit z+1.</p> <h3>Total Turn</h3>
<p>The direction at N, ie. the total cumulative turn, is given by the direction of each digit when N is written in base 5,</p>

<pre>    digit       direction
      0             0
      1             1
      2             2
      3             1
      4             0
    direction = (sum direction for each digit) * 90 degrees
</pre>
<p>For example N=13 in base 5 is &quot;23&quot; so digit=2 direction=2 plus digit=3 direction=1 gives direction=(2+1)*90 = 270 degrees, ie. south.</p>
<p>Because there's no reversals etc in the replications there's no state to maintain when considering the digits, just a plain sum of direction for each digit.</p> <h2>OEIS</h2>
<p>The R5 dragon is in Sloane's Online Encyclopedia of Integer Sequences as,</p>

<p>&lt;http://oeis.org/A175337&gt; (etc)</p>

<pre>    A175337    next turn 0=left,1=right
                 (n=0 is the turn at N=1)
    A006495    level end X, Re(b^k)
    A006496    level end Y, Re(b^k)
    A079004    boundary length N=0 to 5^k, skip initial 7,10
                 being 4*3^k - 2
    A048473    boundary/2 (one side), N=0 to 5^k
                 being half whole, 2*3^n - 1
    A198859    boundary/2 (one side), N=0 to 25^k
                 being even levels, 2*9^n - 1
    A198963    boundary/2 (one side), N=0 to 5*25^k
                 being odd levels, 6*9^n - 1
    A052919,A100702  U part boundary length, N=0 to 5^k
    A007798    1/2 * area enclosed N=0 to 5^k
    A016209    1/4 * area enclosed N=0 to 5^k
    A005058    1/2 * new area N=5^k to N=5^(k+1)
                 being area increments, 5^n - 3^n
    A005059    1/4 * new area N=5^k to N=5^(k+1)
                 being area increments, (5^n - 3^n)/2
    A125831    N middle segment of level k, (5^k-1)/2
    A008776    count single-visited points N=0 to 5^k, being 2*3^k
    A146086    count visited points N=0 to 5^k
    A024024    C[k] boundary lengths, 3^k-k
    A104743    E[k] boundary lengths, 3^k+k
    A135518    1/4 * sum distinct abs(n-other(n)) in level N=0 to 5^k
    arms=1 and arms=3
      A059841    abs(dX), being simply 1,0 repeating
      A000035    abs(dY), being simply 0,1 repeating
    arms=4
      A165211    abs(dY), being 0,1,0,1,1,0,1,0 repeating
</pre> <h2>HOUSE OF GRAPHS</h2>
<p>House of Graphs entries for the R5 dragon curve as a graph include</p>

<p>&lt;https://hog.grinvin.org/ViewGraphInfo.action?id=19655&gt; etc</p>

<pre>    19655     level=0 (1-segment path)
    568       level=1 (5-segment path)
    25149     level=2
    25147     level=3
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::DragonCurve, Math::PlanePath::TerdragonCurve</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
