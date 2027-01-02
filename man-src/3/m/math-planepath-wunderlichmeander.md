---
title: "Math::PlanePath::WunderlichMeander(3)"
name: "math-planepath-wunderlichmeander"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-wunderlichmeander/"
description: "Math::PlanePath::WunderlichMeander – 3x3 self-similar \"R\" shape"
---

<p>Math::PlanePath::WunderlichMeander -- 3x3 self-similar &quot;R&quot; shape</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::WunderlichMeander;
 my $path = Math::PlanePath::WunderlichMeander-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is an integer version of the 3x3 self-similar meander from</p>

<p>Walter Wunderlich, &quot;Uber Peano-Kurven&quot;, Elemente der Mathematik, volume 28, number 1, 1973, pages 1-10. &lt;http://sodwana.uni-ak.ac.at/geom/mitarbeiter/wallner/wunderlich/&gt;, &lt;http://sodwana.uni-ak.ac.at/geom/mitarbeiter/wallner/wunderlich/pdf/125.pdf&gt;</p>

<pre>      8     20--21--22  29--30--31  38--39--40
             |       |   |       |   |       |
      7     19  24--23  28  33--32  37  42--41
             |   |       |   |       |   |
      6     18  25--26--27  34--35--36  43--44
             |                               |
      5     17  14--13  56--55--54--53--52  45
             |   |   |   |               |   |
      4     16--15  12  57  60--61  50--51  46
                     |   |   |   |   |       |
      3      9--10--11  58--59  62  49--48--47
             |                   |
      2      8   5-- 4  65--64--63  74--75--76
             |   |   |   |           |       |
      1      7-- 6   3  66  69--70  73  78--77
                     |   |   |   |   |   |
    Y=0-&gt;    0-- 1-- 2  67--68  71--72  79--80-...
            X=0  1   2   3   4   5   6   7   8
</pre>
<p>The base pattern is the N=0 to N=8 section. It works as a traversal of a 3x3 square starting in one corner and going along one side. The base figure goes upwards and it's then used rotated by 180 degrees and/or transposed to go in other directions,</p>

<pre>    +----------------+----------------+---------------+
    | ^              |              * | ^             |
    | |              |  rotate 180  | | |   base      |
    | |     8        |       5      | | |     4       |
    | |   base       |              | | |             |
    | *              |              v | *             |
    +----------------+----------------+---------------+
    | &lt;------------* | &lt;------------* | ^             |
    |                |                | |             |
    |       7        |       6        | |     3       |
    |   rotate 180   |   rotate 180   | |   base      |
    |  + transpose   |  + transpose   | *             |
    +----------------+----------------+---------------+
    |                |                | ^             |
    |                |                | |             |
    |       0        |       1        | |     2       |
    |   transpose    |   transpose    | |   base      |
    | *-----------&gt;  | *------------&gt; | *             |
    +----------------+----------------+---------------+
</pre>
<p>The base 0 to 8 goes upwards, so the across sub-parts are an X,Y transpose. The transpose in the 0 part means the higher levels go alternately up or across. So N=0 to N=8 goes up, then the next level N=0,9,18,.,72 goes right, then N=81,162,..,648 up again, etc.</p>
<p>Wunderlich's conception is successive lower levels of detail as a space-filling curve. The transposing in that case applies to ever smaller parts. But for the integer version here, the start direction is held fixed and the successively higher levels alternate. The first move N=0 to N=1 is rightwards per the &quot;Schema&quot; shown in Wunderlich's paper (and like various other &quot;PlanePath&quot; curves).</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::WunderlichMeander-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>The returned range is exact, meaning $n_lo and $n_hi are the smallest and biggest in the rectangle.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 9**$level - 1)&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::PeanoCurve</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
