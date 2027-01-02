---
title: "Math::PlanePath::KochelCurve(3)"
name: "math-planepath-kochelcurve"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-kochelcurve/"
description: "Math::PlanePath::KochelCurve – 3x3 self-similar R and F"
---

<p>Math::PlanePath::KochelCurve -- 3x3 self-similar R and F</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::KochelCurve;
 my $path = Math::PlanePath::KochelCurve-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is an integer version of the Kochel curve by</p>

<p>Herman Haverkort, &quot;Recursive Tilings and Space-Filling Curves with Little Fragmentation&quot;, Journal of Computational Geometry, volume 2, number 1, 2011, pages 92-127.</p><p>&lt;http://jocg.org/index.php/jocg/article/view/68&gt;, &lt;http://jocg.org/index.php/jocg/article/download/68/20&gt;, &lt;http://arxiv.org/abs/1002.1843&gt;</p>
<p>&lt;http://alexandria.tue.nl/openaccess/Metis239505.pdf&gt; (slides), &lt;http://www.win.tue.nl/~hermanh/stack/h-rtslf-eurocg2010-talk.pdf&gt; (short form)</p> <p>It fills the first quadrant in a 3x3 self-similar pattern made from two base shapes.</p>

<pre>            |
      8    80--79  72--71--70--69  60--59--58
                |   |           |   |       |
      7    77--78  73  66--67--68  61  56--57
            |       |   |           |   |
      6    76--75--74  65--64--63--62  55--54
                                            |
      5    11--12  17--18--19--20  47--48  53
            |   |   |           |   |   |   |
      4    10  13  16  25--24  21  46  49  52
            |   |   |   |   |   |   |   |   |
      3     9  14--15  26  23--22  45  50--51
            |           |           |
      2     8-- 7-- 6  27--28--29  44--43--42
                    |           |           |
      1     1-- 2   5  32--31--30  37--38  41
            |   |   |   |           |   |   |
    Y=0-&gt;   0   3-- 4  33--34--35--36  39--40
            X=0  1   2   3   4   5   6   7   8   9  10  11  12  13  14
</pre>
<p>The base shapes are an &quot;R&quot; and an &quot;F&quot;. The R goes along an edge, the F goes diagonally across.</p>

<pre>          R pattern                      F pattern   ^
    +------+-----+-----+           +------+-----+----|+
    |2   | |3\   |4    |           |2   | |3\   |8   ||
    |  R | |  F  |   R |           |  R | |  F  |  R ||
    |    | |   \ |-----|           |    | |   \ |    ||
    +------+-----+-----+           +------+-----+-----+
    |1  /  |6    |5  / |           |1  /  |4  / |7  / |
    |  F   | Rrev|  F  |           |  F   |  F  |  F  |
    | /    |-----| /   |           | /    | /   | /   |
    +------+-----+-----+           +------+-----+-----+
    |0|    |7\   |8    |           |0|    |5\   ||6   |
    | |Rrev|  F  |  R  |           | |Rrev|  F  ||Rrev|
    | o    |   \ |------&gt;          | o    |   \ ||    |
    +------+-----+-----+           +------+-----+-----+
</pre>
<p>&quot;Rrev&quot; means the R pattern followed in reverse, which is</p>

<pre>    +------+-----+-----+
    |8&lt;----|7\   |6    |    Rrev pattern
    |   R  |  F  | Rrev|
    |      |   \ |-----|    turned -90 degrees
    +------+-----+-----+    so as to start at
    |1  /  ||2   |5  / |    bottom left
    |  F   || R  |  F  |
    | /    ||    | /   |
    +------+-----+-----+
    |0|    |3\   ||4   |
    | |Rrev|  F  ||Rrev|
    | o    |   \ ||    |
    +------+-----+-----+
</pre>
<p>The F pattern is symmetric, the same forward or reverse, including its sub-parts taken in reverse, so there's no separate &quot;Frev&quot; pattern.</p>
<p>The initial N=0 to N=8 is the Rrev turned -90, then N=9 to N=17 is the F shape. The next higher level N=0,N=9,N=18 to N=72 is the Rrev too, as is any N=9^k to N=8*9^k.</p> <h3>Fractal</h3>
<p>The curve is conceived by Haverkort for filling a unit square by descending into ever-smaller replacements, similar to other space-filling curves. For that, the top-level can be any of the patterns. But for the outward expanding version here, the starting pattern must occur at the start of its next higher level, which means Rrev is the only choice as it's the only start in any of the three patterns.</p>
<p>All the patterns can be found in the path at any desired size. For example the &quot;1&quot; part of Rrev is an F, which means F to a desired level can be found at</p>

<pre>    NFstart = 1 * 9^level
    NFlast = NFstart + 9^level - 1
           = 2 * 9^level - 1
    XFstart = 3^level
    YFstart = 0
</pre>
<p>level=3 for N=729 to N=1457 is a 27x27 which is the level-three F shown in Haverkort's paper, starting at XFstart=27,YFstart=0.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::KochelCurve-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 9**$level - 1)&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::PeanoCurve, Math::PlanePath::WunderlichMeander</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
