---
title: "Math::PlanePath::AR2W2Curve(3)"
name: "math-planepath-ar2w2curve"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-ar2w2curve/"
description: "Math::PlanePath::AR2W2Curve – 2x2 self-similar curve of four patterns"
---

<p>Math::PlanePath::AR2W2Curve -- 2x2 self-similar curve of four patterns</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::AR2W2Curve;
 my $path = Math::PlanePath::AR2W2Curve-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is an integer version of the AR2W2 curve per</p>

<p>Asano, Ranjan, Roos, Welzl and Widmayer &quot;Space-Filling Curves and Their Use in the Design of Geometric Data Structures&quot;, Theoretical Computer Science, volume 181, issue 1, pages 3-15, July 1997.</p><p>And in LATIN'95 Theoretical Informatics which is at Google Books &lt;http://books.google.com.au/books?id=_aKhJUJunYwC&amp;pg=PA36&gt;</p> <p>It traverses the first quadrant in self-similar 2x2 blocks which are a mixture of &quot;U&quot; and &quot;Z&quot; shapes. The mixture is designed to improve some locality measures (how big the N range for a given region).</p>

<pre>                                         |
      7     42--43--44  47--48--49  62--63
              \      |   |       |   |
      6     40--41  45--46  51--50  61--60
             |               |           |
      5     39  36--35--34  52  55--56  59
             |   |    /      |   |   |   |
      4     38--37  33--32  53--54  57--58
                          \
      3      6-- 7-- 8  10  31  28--27--26
             |       |/  |   |   |       |
      2      5-- 4   9  11  30--29  24--25
                 |       |           |
      1      2-- 3  13--12  17--18  23--22
              \      |       |   |       |
    Y=0 -&gt;   0-- 1  14--15--16  19--20--21
            X=0  1   2   3   4   5   6   7
</pre> <h3>Shape Parts</h3>
<p>There's four base patterns A to D. A2 is a mirror image of A1, B2 a mirror of B1, etc. The start is A1, and above that D2, then A1 again, alternately.</p>

<pre>                       ^----&gt;                                ^
         2---3      C1 |  B2            1   3       C2    D1 |
    A1     \           |            A2  | \ |      ----&gt;     |
         0---1          ^               0   2      ^    ----&gt;
                    D2  | B1                       |B1    B2
                   ----&gt;|                          |
         1---2      C2    B1             1---2      B2    C1
    B1   |   |     ----&gt;----&gt;        B2  |   |     ----&gt;----&gt;
         0   3     ^        |            0   3     ^        |
                   |D1    B2|                      |B1    D2|
                   |        v                      |        v
                      ^  \                            ^ |
         1---2      B1|   \A1            1---2     A2/  | B2
    C1   |   |        |    v         C2  |   |      /   v
         0   3       ^      |            0   3     ^      \
                    /A2   B2|                      |B1     \A1
                   /        v                      |        v
                      ^ |                              ^ \
        1---2      A2/  | C2              1---2     C1|  \A1
    D1  |   |       /   v            D2   |   |       |   v
        0   3      ^     \                0   3      ^      |
                   |D1    \A2                       /A1   D2|
                   |       v                       /        v
</pre>
<p>For parts which fill on the right such as the B1 and B2 sub-parts of A1, the numbering must be reversed. This doesn't affect the shape of the curve as such, but it matters for enumerating it as done here.</p> <h3>Start Shape</h3>
<p>The default starting shape is the A1 &quot;Z&quot; part, and above it D2. Notice the starting sub-part of D2 is A1 and in turn the starting sub-part of A1 is D2, so those two alternate at successive higher levels. Their sub-parts reach all other parts (in all directions, and forward or reverse).</p>
<p>The &quot;start_shape =&gt; $str&quot; option can select a different starting shape. The choices are</p>

<pre>    &quot;A1&quot;       \ pair
    &quot;D2&quot;       /
    &quot;B2&quot;       \ pair
    &quot;B1rev&quot;    /
    &quot;D1rev&quot;    \ pair
    &quot;A2rev&quot;    /
</pre>
<p>B2 begins with a reversed B1 and in turn a B1 reverse begins with B2 (no reverse), so those two alternate. Similarly D1 reverse starts with A2 reverse, and A2 reverse starts with D1 reverse.</p>
<p>The curve is conceived by the authors as descending into ever-smaller sub-parts and for that any of the patterns can be a top-level start. But to expand outwards as done here the starting part must be the start of the pattern above it, and that's so only for the 6 listed. The descent graph is</p>

<pre>              D2rev -----&gt;  D2 &lt;--&gt; A1
              B2rev -----&gt;
    C2rev --&gt; A1rev -----&gt;  B2 &lt;--&gt; B1rev  &lt;----- C2
              C1rev -----&gt;                 &lt;----- A2 &lt;-- C1
              B1 -----&gt;  D1rev &lt;--&gt; A2rev
              D1 -----&gt;
</pre>
<p>So for example B1 is not at the start of anything. Or A1rev is at the start of C2rev, but then nothing starts with C2rev. Of the 16 total only the three pairs shown &quot;&lt;--&gt;&quot; are cycles and can thus extend upwards indefinitely.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::AR2W2Curve-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>The returned range is exact, meaning $n_lo and $n_hi are the smallest and largest in the rectangle.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 4**$level - 1)&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::HilbertCurve, Math::PlanePath::PeanoCurve</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
