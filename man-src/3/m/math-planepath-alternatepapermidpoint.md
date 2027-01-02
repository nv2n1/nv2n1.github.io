---
title: "Math::PlanePath::AlternatePaperMidpoint(3)"
name: "math-planepath-alternatepapermidpoint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-alternatepapermidpoint/"
description: "Math::PlanePath::AlternatePaperMidpoint – alternate paper folding midpoints"
---

<p>Math::PlanePath::AlternatePaperMidpoint -- alternate paper folding midpoints</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::AlternatePaperMidpoint;
 my $path = Math::PlanePath::AlternatePaperMidpoint-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is the midpoints of each alternate paper folding curve (Math::PlanePath::AlternatePaper).</p>

<pre>     8  |                        64-65-...
        |                         |
     7  |                        63
        |                         |
     6  |                  20-21 62
        |                   |  |  |
     5  |                  19 22 61-60-59
        |                   |  |        |
     4  |            16-17-18 23 56-57-58
        |             |        |  |
     3  |            15 26-25-24 55 50-49-48-47
        |             |  |        |  |        |
     2  |       4--5 14 27-28-29 54 51 36-37 46
        |       |  |  |        |  |  |  |  |  |
     1  |       3  6 13-12-11 30 53-52 35 38 45-44-43
        |       |  |        |  |        |  |        |
    Y=0 | 0--1--2  7--8--9-10 31-32-33-34 39-40-41-42
        +----------------------------------------------
        X=0  1  2  3  4  5  6  7  8  9 10 11 12 13 14
</pre>
<p>The &quot;AlternatePaper&quot; curve begins as follows and the midpoints are numbered from 0,</p>

<pre>                      |
                      9
                      |
                 --8--
                |     |
                7     |
                |     |
           --2-- --6--
          |     |     |
          1     3     5
          |     |     |
    *--0--       --4--
</pre>
<p>These midpoints are on fractions X=0.5,Y=0, X=1,Y=0.5, etc. For this &quot;AlternatePaperMidpoint&quot; they're turned 45 degrees and mirrored so the 0,1,2 upward diagonal becomes horizontal along the X axis, and the 2,3,4 downward diagonal becomes a vertical at X=2, extending to X=2,Y=2 at N=4.</p>
<p>The midpoints are distinct X,Y positions because the alternate paper curve traverses each edge only once.</p>
<p>The curve is self-similar in 2^level sections due to its unfolding. This can be seen in the midpoints as for example N=0 to N=16 above is the same shape as N=16 to N=32, but the latter rotated +90 degrees and numbered in reverse.</p> <h3>Arms</h3>
<p>The midpoints fill an eighth of the plane and eight copies can mesh together perfectly when mirrored and rotated by 90, 180 and 270 degrees. The &quot;arms&quot; parameter can choose 1 to 8 curve arms successively advancing.</p>
<p>For example &quot;arms =&gt; 8&quot; begins as follows. N=0,8,16,24,etc is the first arm, the same as the plain curve above. N=1,9,17,25 is the second, N=2,10,18,26 the third, etc.</p>

<pre>                      90-82 81-89                       7
    arms =&gt; 8          |  |  |  |
                     ... 74 73 ...                      6
                          |  |
                         66 65                          5
                          |  |
             43-35 42-50-58 57-49-41                    4
              |  |  |              |
    91-..    51 27 34-26-18 17-25-33                    3
     |        |  |        |  |
    83-75-67-59 19-11--3 10  9 32-40                    2
                          |  |  |  |
    84-76-68-60 20-12--4  2  1 24 48    ..-88           1
     |        |  |              |  |        |
    92-..    52 28  5  6  0--8-16 56-64-72-80      &lt;- Y=0
              |  |  |  |
             44-36 13 14  7-15-23 63-71-79-87          -1
                    |  |        |  |        |
             37-29-21 22-30-38 31 55    ..-95          -2
              |              |  |  |
             45-53-61 62-54-46 39-47                   -3
                    |  |
                   69 70                               -4
                    |  |
               ... 77 78 ...                           -5
                 |  |  |  |
                93-85 86-94                            -6
     ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^
    -7 -6 -5 -4 -3 -2 -1 X=0 1  2  3  4  5  6
</pre>
<p>With eight arms like this every X,Y point is visited exactly once, because the 8-arm &quot;AlternatePaper&quot; traverses every edge exactly once (&quot;Arms&quot; in Math::PlanePath::AlternatePaper).</p>
<p>The arm numbering doesn't correspond to the &quot;AlternatePaper&quot;, due to the rotate and reflect of the first arm. It ends up arms 0 and 1 of the &quot;AlternatePaper&quot; corresponding to arms 7 and 0 of the midpoints here, those two being a pair going horizontally corresponding to a pair in the &quot;AlternatePaper&quot; going diagonally into a quadrant.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::AlternatePaperMidpoint-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list. <p>Fractional positions give an X,Y position along a straight line between the integer positions.</p> </dd> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return 0, the first N in the path.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 2**$level - 1)&quot;, or for multiple arms return &quot;(0, $arms * (2**$level - 1)*$arms)&quot;. This is the same as the &quot;DragonMidpoint&quot;.</dd>
</dl> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A016116&gt; (etc)</p>

<pre>    A334576     X coordinate
    A334577     Y coordinate
    A016116     X/2 at N=2^k, being X/2=2^floor(k/2)
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::AlternatePaper</p>
<p>Math::PlanePath::DragonMidpoint, Math::PlanePath::R5DragonMidpoint, Math::PlanePath::TerdragonMidpoint</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
