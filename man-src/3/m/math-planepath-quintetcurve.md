---
title: "Math::PlanePath::QuintetCurve(3)"
name: "math-planepath-quintetcurve"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-quintetcurve/"
description: "Math::PlanePath::QuintetCurve – self-similar \"plus\" shaped curve"
---

<p>Math::PlanePath::QuintetCurve -- self-similar &quot;plus&quot; shaped curve</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::QuintetCurve;
 my $path = Math::PlanePath::QuintetCurve-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path is Mandelbrot's &quot;quartet&quot; trace of spiralling self-similar &quot;+&quot; shape.</p>

<p>Benoit B. Mandelbrot, &quot;The Fractal Geometry of Nature&quot;, W. H. Freeman and Co., 1983, ISBN 0-7167-1186-9, section 7, &quot;Harnessing the Peano Monster Curves&quot;, pages 72-73.</p>

<pre>            125--...                 93--92                      11
              |                       |   |
        123-124                      94  91--90--89--88          10
          |                           |               |
        122-121-120 103-102          95  82--83  86--87           9
                  |   |   |           |   |   |   |
        115-116 119 104 101-100--99  96  81  84--85               8
          |   |   |   |           |   |   |
    113-114 117-118 105  32--33  98--97  80--79--78               7
      |               |   |   |                   |
    112-111-110-109 106  31  34--35--36--37  76--77               6
                  |   |   |               |   |
                108-107  30  43--42  39--38  75                   5
                          |   |   |   |       |
                 25--26  29  44  41--40  73--74                   4
                  |   |   |   |           |
             23--24  27--28  45--46--47  72--71--70--69--68       3
              |                       |                   |
             22--21--20--19--18  49--48  55--56--57  66--67       2
                              |   |       |       |   |
              5---6---7  16--17  50--51  54  59--58  65           1
              |       |   |           |   |   |       |
      0---1   4   9---8  15          52--53  60--61  64       &lt;- Y=0
          |   |   |       |                       |   |
          2---3  10--11  14                      62--63          -1
                      |   |
                     12--13                                      -2
      ^
     X=0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 ...
</pre>
<p>Mandelbrot calls this a &quot;quartet&quot;, taken as 4 parts around a further middle part (like 4 players around a table). The module name &quot;quintet&quot; here is a mistake, though it does suggest the base-5 nature of the curve.</p>
<p>The base figure is the initial N=0 to N=5.</p>

<pre>              5
              |
              |
      0---1   4      base figure
          |   |
          |   |
          2---3
</pre>
<p>It corresponds to a traversal of the following &quot;+&quot; shape,</p>

<pre>         .... 5
         .    ^
         .   &lt;|
              |
    0---&gt;1 .. 4 ....
      v  ^    |    .
    .    |&gt;   |&gt;   .
    .    |    v    .
    .... 2---&gt;3 ....
         . v  .
         .    .
         .    .
         . .. .
</pre>
<p>The &quot;v&quot; and &quot;&gt;&quot; notches are the side the figure is directed at the higher replications. The 0, 2 and 3 sub-curves are the right hand side of the line and are a plain repetition of the base figure. The 1 and 4 parts are to the left and are a reversal (rotate the base figure 180 degrees). The first such reversal is seen in the sample above as N=5 to N=10.</p>

<pre>        .....
        .   .
    5---6---7 ...
    .   .   |   .
    .       |   .   reversed figure
    ... 9---8 ...
        |   .
        |   .
       10 ...
</pre>
<p>Mandelbrot gives the expansion without designating start and end. The start is chosen here so the expansion has sub-curve 0 forward (not reverse). This ensures the next expansion has the curve the same up to the preceding level, and extending from there.</p>
<p>In the base figure it can be seen the N=5 endpoint is rotated up around from the N=0 to N=1 direction. This makes successive higher levels slowly spiral around.</p>

<pre>    base b = 2 + i
    N = 5^level
    angle = level * arg(b) = level*atan(1/2)
          = level * 26.56 degrees
</pre>
<p>In the sample shown above N=125 is level=3 and has spiralled around to angle 3*26.56=79.7 degrees. The next level goes to X negative in the second quadrant. A full circle around the plane is approximately level 14.</p> <h3>Arms</h3>
<p>The optional &quot;arms =&gt; $a&quot; parameter can give 1 to 4 copies of the curve, each advancing successively. For example &quot;arms=&gt;4&quot; is as follows. N=4*k points are the plain curve, and N=4*k+1, N=4*k+2 and N=4*k+3 are rotated copies of it.</p>

<pre>                    69--65                      ...
                     |   |                       |
    ..-117-113-109  73  61--57--53--49         120
                 |   |               |           |
           101-105  77  25--29  41--45 100-104 116
             |       |   |   |   |       |   |   |
            97--93  81  21  33--37  92--96 108-112
                 |   |   |           |
        50--46  89--85  17--13-- 9  88--84--80--76--72
         |   |                   |                   |
        54  42--38  10-- 6   1-- 5  20--24--28  64--68
         |       |   |   |           |       |   |
        58  30--34  14   2   0-- 4  16  36--32  60
         |   |       |           |   |   |       |
    66--62  26--22--18   7-- 3   8--12  40--44  56
     |                   |                   |   |
    70--74--78--82--86  11--15--19  87--91  48--52
                     |           |   |   |
       110-106  94--90  39--35  23  83  95--99
         |   |   |       |   |   |   |       |
       114 102--98  47--43  31--27  79 107-103
         |           |               |   |
       118          51--55--59--63  75 111-115-119-..
         |                       |   |
        ...                     67--71
</pre>
<p>The curve is essentially an ever expanding &quot;+&quot; shape with one corner at the origin. Four such shapes pack as follows. O is the origin and each * is the end of the part on its right.</p>

<pre>                +---+
                |   |
        +---*---    +---+
        |   |     B     |
    +---+   +---+   +---*
    |     C     |   |   |
    +---+   +---O---+   +---+
        |   |   |     A     |
        *---+   +---+   +---+
        |     D     |   |
        +---+   +---*---+
            |   |
            +---+
</pre>
<p>At higher replication levels the sides are wiggly and spiralling and the centres of each rotate around, but their sides are symmetric and mesh together perfectly to fill the plane.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::QuintetCurve-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::QuintetCurve-&gt;new (arms =&gt; $a)&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list. <p>Fractional positions give an X,Y position along a straight line between the integer positions.</p> </dd> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return 0, the first N in the path.</dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>In the current code the returned range is exact, meaning $n_lo and $n_hi are the smallest and biggest in the rectangle, but don't rely on that yet since finding the exact range is a touch on the slow side. (The advantage of which though is that it helps avoid very big ranges from a simple over-estimate.)</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 5**$level)&quot;, or for multiple arms return &quot;(0, $arms * 5**$level)&quot;. <p>There are 5^level + 1 points in a level, numbered starting from 0. On the second and subsequent arms the origin is omitted (so as not to repeat that point) and so just 5^level for them, giving 5^level+1 + (arms-1)*5^level = arms*5^level + 1 many points starting from 0.</p> </dd>
</dl> <h2>FORMULAS</h2>
<p>Various properties are in my R5 Dragon mathematical write-up in section &quot;Quartet Curve&quot;,</p>

<p>&lt;http://user42.tuxfamily.org/r5dragon/index.html&gt;</p> <h3>X,Y to N</h3>
<p>The current approach uses the &quot;QuintetCentres&quot; &quot;xy_to_n()&quot;. Because the tiling in &quot;QuintetCurve&quot; and &quot;QuintetCentres&quot; is the same, the X,Y coordinates for a given N are no more than 1 away in the grid.</p>
<p>The way the two lowest shapes are arranged in fact means that for a &quot;QuintetCurve&quot; N at X,Y then the same N on the &quot;QuintetCentres&quot; is at one of three locations</p>

<pre>    X, Y          same
    X, Y+1        up
    X-1, Y+1      up and left
    X-1, Y        left
</pre>
<p>This is so even when the &quot;arms&quot; multiple paths are in use (the same arms in both coordinates).</p>
<p>Is there an easy way to know which of the four offsets is right? The current approach is to give each to &quot;QuintetCentres&quot; to make an N, put that N back through &quot;n_to_xy()&quot; to see if it's the target $n.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::QuintetCentres, Math::PlanePath::QuintetReplicate, Math::PlanePath::Flowsnake</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
