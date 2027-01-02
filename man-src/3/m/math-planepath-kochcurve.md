---
title: "Math::PlanePath::KochCurve(3)"
name: "math-planepath-kochcurve"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-kochcurve/"
description: "Math::PlanePath::KochCurve – horizontal Koch curve"
---

<p>Math::PlanePath::KochCurve -- horizontal Koch curve</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::KochCurve;
 my $path = Math::PlanePath::KochCurve-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is an integer version of the self-similar Koch curve,</p>

<p>Helge von Koch, &quot;Une Méthode Géométrique Élémentaire pour l'Étude de Certaines Questions de la Théorie des Courbes Planes&quot;, Acta Arithmetica, volume 30, 1906, pages 145-174. &lt;http://archive.org/details/actamathematica11lefgoog&gt;</p>
<p>It goes along the X axis and makes triangular excursions upwards.</p>

<pre>                               8                                   3
                             /  \
                      6---- 7     9----10                18-...    2
                       \              /                    \
             2           5          11          14          17     1
           /  \        /              \        /  \        /
     0----1     3---- 4                12----13    15----16    &lt;- Y=0
     ^
    X=0   2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19
</pre>
<p>The replicating shape is the initial N=0 to N=4,</p>

<pre>            *
           / \
      *---*   *---*
</pre>
<p>which is rotated and repeated 3 times in the same pattern to give sections N=4 to N=8, N=8 to N=12, and N=12 to N=16. Then that N=0 to N=16 is itself replicated three times at the angles of the base pattern, and so on infinitely.</p>
<p>The X,Y coordinates are arranged on a square grid using every second point, per &quot;Triangular Lattice&quot; in Math::PlanePath. The result is flattened triangular segments with diagonals at a 45 degree angle.</p> <h3>Level Ranges</h3>
<p>Each replication adds 3 copies of the existing points and is thus 4 times bigger, so if N=0 to N=4 is reckoned as level 1 then a given replication level goes from</p>

<pre>    Nstart = 0
    Nlevel = 4^level   (inclusive)
</pre>
<p>Each replication is 3 times the width. The initial N=0 to N=4 figure is 6 wide and in general a level runs from</p>

<pre>    Xstart = 0
    Xlevel = 2*3^level   at N=Nlevel
</pre>
<p>The highest Y is 3 times greater at each level similarly. The peak is at the midpoint of each level,</p>

<pre>    Npeak = (4^level)/2
    Ypeak = 3^level
    Xpeak = 3^level
</pre>
<p>It can be seen that the N=6 point backtracks horizontally to the same X as the start of its section N=4 to N=8. This happens in the further replications too and is the maximum extent of the backtracking.</p>
<p>The Nlevel is multiplied by 4 to get the end of the next higher level. The same 4*N can be applied to all points N=0 to N=Nlevel to get the same shape but a factor of 3 bigger X,Y coordinates. The in-between points 4*N+1, 4*N+2 and 4*N+3 are then new finer structure in the higher level.</p> <h3>Fractal</h3>
<p>Koch conceived the curve as having a fixed length and infinitely fine structure, making it continuous everywhere but differentiable nowhere. The code here can be pressed into use for that sort of construction for a given level of granularity by scaling</p>

<pre>    X/3^level
    Y/3^level
</pre>
<p>which makes it a fixed 2 wide by 1 high. Or for unit-side equilateral triangles then apply further factors 1/2 and <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3)/2, as noted in &quot;Triangular Lattice&quot; in Math::PlanePath.</p>

<pre>    (X/2) / 3^level
    (Y*sqrt(3)/2) / 3^level
</pre> <h3>Area</h3>
<p>The area under the curve to a given level can be calculated from its self-similar nature. The curve at level+1 is 3 times wider and higher and adds a triangle of unit area onto each line segment. So reckoning the line segment N=0 to N=1 as level=0 (which is area[0]=0),</p>

<pre>    area[level] = 9*area[level-1] + 4^(level-1)
                = 4^(level-1) + 9*4^(level-2) + ... + 9^(level-1)*4^0
                  9^level - 4^level
                = -----------------
                          5
                = 0, 1, 13, 133, 1261, 11605, 105469, ...  (A016153)
</pre>
<p>The sides are 6 different angles. The triangles added on the sides are always the same shape either pointing up or down. Base width=2 and height=1 gives area=1.</p>

<pre>       *            *-----*   ^
      / \            \   /    | height=1
     /   \            \ /     |
    *-----*            *      v     triangle area = 2*1/2 = 1
    &lt;-----&gt; width=2
</pre>
<p>If the Y coordinates are stretched to make equilateral triangles then the number of triangles is not changed and so the area increases by a factor of the area of the equilateral triangle, <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3)/4.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::KochCurve-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list. <p>Fractional positions give an X,Y position along a straight line between the integer positions.</p> </dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>The returned range is exact, meaning $n_lo and $n_hi are the smallest and biggest in the rectangle.</dd> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return 0, the first N in the path.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 4**$level)&quot;.</dd>
</dl> <h2>FORMULAS</h2> <h3>N to Turn</h3>
<p>The curve always turns either +60 degrees or -120 degrees, it never goes straight ahead. In the base 4 representation of N, the lowest non-zero digit gives the turn. The first turn is at N=1 so there's always a non-zero digit in N.</p>

<pre>   low digit
    base 4         turn
   ---------   ------------
      1         +60 degrees (left)
      2        -120 degrees (right)
      3         +60 degrees (left)
</pre>
<p>For example N=8 is 20 base 4, so lowest nonzero &quot;2&quot; means turn -120 degrees for the next segment.</p>
<p>If the least significant digit is non-zero then it determines the turn, making the base N=0 to N=4 shape. If the least significant is zero then the next level up is in control, eg. N=0,4,8,12,16, making a turn according to the base shape again at that higher level. The first and last segments of the base shape are &quot;straight&quot; so there's no extra adjustment to apply in those higher digits.</p>
<p>This base 4 digit rule is equivalent to counting low 0-bits. A low base-4 digit 1 or 3 is an even number of low 0-bits and a low digit 2 is an odd number of low 0-bits.</p>

<pre>    count low 0-bits         turn
    ----------------     ------------
         even             +60 degrees (left)
         odd             -120 degrees (right)
</pre>
<p>For example N=8 in binary &quot;1000&quot; has 3 low 0-bits and 3 is odd so turn -120 degrees (right).</p>
<p>See &quot;Turn&quot; in Math::PlanePath::GrayCode for a similar turn sequence arising from binary Gray code.</p> <h3>N to Next Turn</h3>
<p>The turn at N+1, ie the next turn, can be found from the base-4 digits by considering how the digits of N change when 1 is added, and the low-digit turn calculation is applied on those changed digits.</p>
<p>Adding 1 means low digit 0, 1 or 2 will become non-zero. Any low 3s wrap around to become low 0s. So the turn at N+1 can be found from the digits of N by seeking the lowest non-3</p>

<pre>   lowest non-3       turn
    digit of N       at N+1
   ------------   ------------
        0          +60 degrees (left)
        1         -120 degrees (right)
        2          +60 degrees (left)
</pre> <h3>N to Direction</h3>
<p>The total turn at a given N can be found by counting digits 1 and 2 in base 4.</p>

<pre>    direction = ((count of 1-digits in base 4)
                 - (count of 2-digits in base 4)) * 60 degrees
</pre>
<p>For example N=11 is &quot;23&quot; in base 4, so 60*(0-1) = -60 degrees.</p>
<p>In this formula the count of 1s and 2s can go past 360 degrees, representing a spiralling around which occurs at progressively higher replication levels. The direction can be taken mod 360 degrees, or the count mod 6, for a direction 0 to 5 if desired.</p> <h3>N to abs(dX),abs(dY)</h3>
<p>The direction expressed as abs(dX) and abs(dY) can be calculated simply from N modulo 3. abs(dX) is a repeating pattern 2,1,1 and abs(dY) repeating 0,1,1.</p>

<pre>    N mod 3     abs(dX),abs(dY)
    -------     ---------------
       0             2,0            horizontal, East or West
       1             1,1            slope North-East or South-West
       2             1,1            slope North-West or South-East
</pre>
<p>This works because the direction calculation above corresponds to N mod 3. Each N digit in base 4 becomes</p>

<pre>    N digit
    base 4    direction add
    -------   -------------
       0            0
       1            1
       2           -1
       3            0
</pre>
<p>Notice that direction == Ndigit mod 3. Then because 4==1 mod 3 the power-of-4 for each digit reduces down to 1,</p>

<pre>    N = 4^k * digit_k + ... 4^0 * digit_0
    N mod 3 = 1 * digit_k + ... 1 * digit_0
            = digit_k + ... digit_0
    same as
    direction = digit_k + ... + digit_0    taken mod 3
</pre> <h3>Rectangle to N Range -- Level</h3>
<p>An easy over-estimate of the N values in a rectangle can be had from the Xlevel formula above. If Xlevel&gt;rectangleX then Nlevel is past the rectangle extent.</p>

<pre>    X = 2*3^level
</pre>
<p>so</p>

<pre>    floorlevel = floor log_base_3(X/2)
    Nhi = 4^(floorlevel+1) - 1
</pre>
<p>For example a rectangle extending to X=13 has floorlevel = floor(log3(13/2))=1 and so Nhi=4^(1+1)-1=15.</p>
<p>The rounding-down of the log3 ensures a point such as X=18 which is the first in the next Nlevel will give that next level. So floorlevel=log3(18/2)=2 (exactly) and Nhi=4^(2+1)-1=63.</p>
<p>The worst case for this over-estimate is when rectangleX==Xlevel, ie. the rectangle is just into the next level. In that case Nhi is nearly a factor 4 bigger than it needs to be.</p> <h3>Rectangle to N Range -- Exact</h3>
<p>The exact Nlo and Nhi in a rectangle can be found by searching along the curve. For Nlo search forward from the origin N=0. For Nhi search backward from the Nlevel over-estimate described above.</p>
<p>At a given digit position in the prospective N the sub-part of the curve comprising the lower digits has a certain triangular extent. If it's outside the target rectangle then step to the next digit value, and to the next of the digit above when past digit=3 (or below digit=0 when searching backwards).</p>
<p>There's six possible orientations for the curve sub-part. In the following pictures &quot;o&quot; is the start and the surrounding lines show the triangular extent. There's just four curve parts shown in each, but these triangles bound a sub-curve of any level.</p>

<pre>   rot=0   -+-               +-----------------+
         --   --              - .-+-*   *-+-o -
       --   *   --             --    \ /    --
     --    / \    --             --   *   --
    - o-+-*   *-+-. -              --   --
   +-----------------+       rot=3   -+-
   rot=1
   +---------+               rot=4    /+
   |      . /                        / |
   |     / /                        / o|
   |*-+-* /                        / / |
   | \   /                        / *  |
   |  * /                        /   \ |
   | / /                        / *-+-*|
   |o /                        / /     |
   | /                        / .      |
   +/                        +---------+
   +\  rot=2                 +---------+
   | \                        \ o      |
   |. \                        \ \     |
   | \ \                        \ *-+-*|
   |  * \                        \   / |
   | /   \                        \ *  |
   |*-+-* \                        \ \ |
   |     \ \                        \ .|
   |      o \                rot=5   \ |
   +---------+                        \+
</pre>
<p>The &quot;.&quot; is the start of the next sub-curve. It belongs to the next digit value and so can be excluded. For rot=0 and rot=3 this means simply shortening the X range permitted. For rot=1 and rot=4 similarly the Y range. For rot=2 and rot=5 it would require a separate test.</p>
<p>Tight sub-part extent checking reduces the sub-parts which are examined, but it works perfectly well with a looser check, such as a square box for the sub-curve extents. Doing that might be easier if the target region is not a rectangle but instead some trickier shape.</p> <h2>OEIS</h2>
<p>The Koch curve is in Sloane's Online Encyclopedia of Integer Sequences in various forms,</p>

<p>&lt;http://oeis.org/A035263&gt; (etc)</p>

<pre>    A335358   (X-Y)/2 diagonal coordinate
    A335359   Y coordinate
    A035263   turn 1=left,0=right, by morphism
    A096268   turn 0=left,1=right, period doubling sequence
    A056832   turn 1=left,2=right, by replicate and flip last
    A309873   turn 1=left,-1=right
    A029883   turn +/-1=left,0=right, Thue-Morse first differences
    A089045   turn +/-1=left,0=right, by +/- something
    A177702   abs(dX) from N=1 onwards, being 1,1,2 repeating
    A011655   abs(dY), being 0,1,1 repeating
    A003159   N positions of left turns, ending even number 0 bits
    A036554   N positions of right turns, ending odd number 0 bits
    A332206   N on X axis
    A001196   N segments on X axis (N and N+1 on X axis)
    A065359   segment direction, *60 degrees
    A229216   segment direction, 1,2,3,-1,-2,-3
    A050292   num left turns 1 to N
    A123087   num right turns 1 to N
    A020988   num left turns 1 to 4^k-1, being 2*(4^k-1)/3
    A002450   num right turns 1 to 4^k-1, being (4^k-1)/3
    A016153   area under the curve, (9^k-4^k)/5
</pre>
<p>For reference, A217586 is not quite the same as A096268 right turn. A217586 differs by a 0&lt;-&gt;1 flip at N=2^k due to different initial a(1)=1.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::PeanoCurve, Math::PlanePath::HilbertCurve, Math::PlanePath::KochPeaks, Math::PlanePath::KochSnowflakes, Math::PlanePath::CCurve</p>
<p>Math::Fractal::Curve</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
