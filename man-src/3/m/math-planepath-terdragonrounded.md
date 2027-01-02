---
title: "Math::PlanePath::TerdragonRounded(3)"
name: "math-planepath-terdragonrounded"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-terdragonrounded/"
description: "Math::PlanePath::TerdragonRounded – triangular dragon curve, with rounded corners"
---

<p>Math::PlanePath::TerdragonRounded -- triangular dragon curve, with rounded corners</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::TerdragonRounded;
 my $path = Math::PlanePath::TerdragonRounded-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);
 # or another radix digits ...
 my $path5 = Math::PlanePath::TerdragonRounded-&gt;new (radix =&gt; 5);</code></pre><h2>DESCRIPTION</h2>
<p>This is a version of the terdragon curve with rounded-off corners,</p>

<pre>    ...         44----43                                   14
      \        /        \
       46----45     .    42                                13
                        /
           .    40----41                                   12
               /
             39     .    24----23          20----19        11
               \        /        \        /        \
           .    38    25     .    22----21     .    18     10
               /        \                          /
       36----37     .    26----27     .    16----17         9
      /                          \        /
    35     .    32----31     .    28    15     .            8
      \        /        \        /        \
       34----33          30----29     .    14               7
                                          /
                             .    12----13     .            6
                                 /
                               11     .     8-----7         5
                                 \        /        \
                                  10-----9     .     6      4
                                                   /
                                      .     4-----5         3
                                          /
                                         3                  2
                                          \
                                      .     2               1
                                          /
                             .     0-----1     .       &lt;- Y=0
     ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^
    -8 -7 -6 -5 -4 -3 -2 -1 X=0 1  2  3  4  5  6  7  8
</pre>
<p>The plain &quot;TerdragonCurve&quot; is tripled in size and two points on each 3-long edge are visited by the &quot;TerdragonRounded&quot; here.</p> <h3>Arms</h3>
<p>Multiple copies of the curve can be selected, each advancing successively. The curve is 1/6 of the plane (like the plain terdragon) and 6 arms rotated by 60, 120, 180, 240 and 300 degrees mesh together perfectly.</p>
<p>&quot;arms =&gt; 6&quot; begins as follows. N=0,6,12,18,etc is the first arm (the curve shown above), then N=1,7,13,19 the second copy rotated 60 degrees, N=2,8,14,20 the third rotated 120, etc.</p>

<pre>    arms=&gt;6              43----37          72--...
                        /        \        /
               ...    49          31    66          48----42
               /        \        /        \        /        \
             73          55    25          60----54          36
               \        /        \                          /
                67----61          19----13          24----30
                                          \        /
       38----32          14-----8           7    18          71---...
      /        \        /        \        /        \        /
    44          26----20           2     1          12    65
      \                                            /        \
       50----56           9-----3     .     0-----6          59----53
               \        /                                            \
    ...         62    15           4     5          23----29          47
      \        /        \        /        \        /        \        /
       74----68          21    10          11----17          35----41
                        /        \
                33----27          16----22          64----70
               /                          \        /        \
             39          57----63          28    58          76
               \        /        \        /        \        /
                45----51          69    34          52    ...
                                 /        \        /
                          ...--75          40----46
     ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^  ^
    -11-10-9 -8 -7 -6 -5 -4 -3 -2 -1 X=0 1  2  3  4  5  6  7  8  9 10 11
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for the behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::TerdragonRounded-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::TerdragonRounded-&gt;new (arms =&gt; $count)&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list. <p>Fractional positions give an X,Y position along a straight line between the integer positions.</p> </dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 2 * 3**$level - 1)&quot;, or for multiple arms return &quot;(0, 2 * $arms * 3**$level - 1)&quot;. <p>These level ranges are like &quot;TerdragonMidpoint&quot; but with 2 points on each line segment terdragon line segment instead of 1.</p> </dd>
</dl> <h2>FORMULAS</h2> <h3>X,Y Visited</h3>
<p>When arms=6 all &quot;hex centred&quot; points of the plane are visited, being those points with</p>

<pre>    X+3Y mod 6 == 2 or 4        &quot;hex_centred&quot;
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::TerdragonCurve, Math::PlanePath::TerdragonMidpoint, Math::PlanePath::DragonRounded</p>
<p>Jorg Arndt &quot;http://www.jjj.de/fxt/#fxtbook&quot; section 1.31.4 &quot;Terdragon and Hexdragon&quot;, where this rounded terdragon is called hexdragon.</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
