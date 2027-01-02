---
title: "Math::PlanePath::DragonRounded(3)"
name: "math-planepath-dragonrounded"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-dragonrounded/"
description: "Math::PlanePath::DragonRounded – dragon curve, with rounded corners"
---

<p>Math::PlanePath::DragonRounded -- dragon curve, with rounded corners</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::DragonRounded;
 my $path = Math::PlanePath::DragonRounded-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is a version of the dragon curve by Harter, Heighway, et al, done with two points per edge and skipping vertices so as to make rounded-off corners,</p>

<pre>                          17-16              9--8                 6
                         /     \           /     \
                       18       15       10        7              5
                        |        |        |        |
                       19       14       11        6              4
                         \        \     /           \
                          20-21    13-12              5--4        3
                               \                          \
                                22                          3     2
                                 |                          |
                                23                          2     1
                               /                          /
        33-32             25-24                    .  0--1       Y=0
       /     \           /
     34       31       26                                        -1
      |        |        |
     35       30       27                                        -2
       \        \     /
        36-37    29-28    44-45                                  -3
             \           /     \
              38       43       46                               -4
               |        |        |
              39       42       47                               -5
                \     /        /
                 40-41    49-48                                  -6
                         /
                       50                                        -7
                        |
                       ...
      ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^
    -15-14-13-12-11-10 -9 -8 -7 -6 -5 -4 -3 -2 -1 X=0 1  2  3 ...
</pre>
<p>The two points on an edge have one of X or Y a multiple of 3 and the other Y or X at 1 mod 3 or 2 mod 3. For example N=19 and N=20 are on the X=-9 edge (a multiple of 3), and at Y=4 and Y=5 (1 and 2 mod 3).</p>
<p>The &quot;rounding&quot; of the corners ensures that for example N=13 and N=21 don't touch as they approach X=-6,Y=3. The curve always approaches vertices like this and never crosses itself.</p> <h3>Arms</h3>
<p>The dragon curve fills a quarter of the plane and four copies mesh together rotated by 90, 180 and 270 degrees. The &quot;arms&quot; parameter can choose 1 to 4 curve arms, successively advancing. For example &quot;arms =&gt; 4&quot; gives</p>

<pre>                36-32             59-...          6
               /     \           /
    ...      40       28       55                 5
     |        |        |        |
    56       44       24       51                 4
      \     /           \        \
       52-48    13--9    20-16    47-43           3
               /     \        \        \
             17        5       12       39        2
              |        |        |        |
             21        1        8       35        1
            /                 /        /
       29-25     6--2     0--4    27-31       &lt;- Y=0
      /        /                 /
    33       10        3       23                -1
     |        |        |        |
    37       14        7       19                -2
      \        \        \     /
       41-45    18-22    11-15    50-54          -3
            \        \           /     \
             49       26       46       58       -4
              |        |        |        |
             53       30       42       ...      -5
            /           \     /
      ...-57             34-38                   -6
     ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^
    -6 -5 -4 -3 -2 -1 X=0 1  2  3  4  5  6
</pre>
<p>With 4 arms like this all 3x3 blocks are visited, using 4 out of 9 points in each.</p> <h3>Midpoint</h3>
<p>The points of this rounded curve correspond to the &quot;DragonMidpoint&quot; with a little squish to turn each 6x6 block into a 4x4 block. For instance in the following N=2,3 are pushed to the left, and N=6 through N=11 shift down and squashes up horizontally.</p>

<pre>     DragonRounded               DragonMidpoint
        9--8                     
       /    \
     10      7                     9---8         
      |      |                     |   |         
     11      6                    10   7         
    /         \                    |   |         
               5--4      &lt;=&gt;     -11   6---5---4 
                   \                           | 
                    3                          3 
                    |                          | 
                    2                          2 
                   /                           | 
             . 0--1                        0---1
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::DragonRounded-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::DragonRounded-&gt;new (arms =&gt; $aa)&quot;</dt> 
<dd>Create and return a new path object. <p>The optional &quot;arms&quot; parameter makes a multi-arm curve. The default is 1 for just one arm.</p> </dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return 0, the first N in the path.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 2 * 2**$level - 1)&quot;, or for multiple arms return &quot;(0, $arms * 2 * 2**$level - 1)&quot;. <p>There are 2^level segments comprising the dragon, or arms*2^level when multiple arms. Each has 2 points in this rounded curve, numbered starting from 0.</p> </dd>
</dl> <h2>FORMULAS</h2> <h3>X,Y to N</h3>
<p>The correspondence with the &quot;DragonMidpoint&quot; noted above allows the method from that module to be used for the rounded &quot;xy_to_n()&quot;.</p>
<p>The correspondence essentially reckons each point on the rounded curve as the midpoint of a dragon curve of one greater level of detail, and segments on 45-degree angles.</p>
<p>The coordinate conversion turns each 6x6 block of &quot;DragonRounded&quot; to a 4x4 block of &quot;DragonMidpoint&quot;. There's no rotations or anything.</p>

<pre>    Xmid = X - floor(X/3) - Xadj[X%6][Y%6]
    Ymid = Y - floor(Y/3) - Yadj[X%6][Y%6]
    N = DragonMidpoint n_to_xy of Xmid,Ymid
    Xadj[][] is a 6x6 table of 0 or 1 or undef
    Yadj[][] is a 6x6 table of -1 or 0 or undef
</pre>
<p>The Xadj,Yadj tables are a handy place to notice X,Y points not on the &quot;DragonRounded&quot; style 4 of 9 points. Or 16 of 36 points since the tables are 6x6.</p> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include the various &quot;DragonCurve&quot; sequences at even N, and in addition</p>

<p>&lt;http://oeis.org/A152822&gt; (etc)</p>

<pre>    A152822   abs(dX), so 0=vertical,1=not, being 1,1,0,1 repeating
    A166486   abs(dY), so 0=horizontal,1=not, being 0,1,1,1 repeating
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::DragonCurve, Math::PlanePath::DragonMidpoint, Math::PlanePath::TerdragonRounded</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
