---
title: "Math::PlanePath::AlternateTerdragon(3)"
name: "math-planepath-alternateterdragon"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-alternateterdragon/"
description: "Math::PlanePath::AlternateTerdragon – alternate terdragon curve"
---

<p>Math::PlanePath::AlternateTerdragon -- alternate terdragon curve</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::AlternateTerdragon;
 my $path = Math::PlanePath::AlternateTerdragon-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is the alternate terdragon curve by Davis and Knuth,</p>

<p>Chandler Davis and Donald Knuth, &quot;Number Representations and Dragon Curves -- I&quot;, Journal Recreational Mathematics, volume 3, number 2 (April 1970), pages 66-81 and &quot;Number Representations and Dragon Curves -- II&quot;, volume 3, number 3 (July 1970), pages 133-149.</p><p>Reprinted with addendum in Knuth &quot;Selected Papers on Fun and Games&quot;, 2010, pages 571--614. &lt;http://www-cs-faculty.stanford.edu/~uno/fg.html&gt;</p> <p>Points are a triangular grid using every second integer X,Y as per &quot;Triangular Lattice&quot; in Math::PlanePath, beginning</p>

<pre>                                 \   /       \   /
    Y=2                          14,17 --- 15,24,33 --
                                     \       /   \
                                       \   /       \   /
    Y=1          2 ------- 3,12 ---- 10,13,34 -- 32,35,38
                   \       /   \       /   \       /   \
                     \   /       \   /       \   /
    Y=0    0 -------- 1,4 ----- 5,8,11 ----- 9,36 ----
                                 /   \
                               /       \
    Y=-1                     6 --------- 7
           ^     ^     ^     ^     ^     ^     ^     ^
          X=0    1     2     3     4     5     6     7
</pre>
<p>A segment 0 to 1 is unfolded to</p>

<pre>       2-----3
        \
         \
    0-----1
</pre>
<p>Then 0 to 3 is unfolded likewise, but the folds are the opposite way. Where 1-2 went on the left, for 3-6 goes to the right.</p>

<pre>       2-----3                   2-----3
        \   /                     \   /
         \ /                       \ /
    0----1,4----5             0----1,4---5,8----9
               /                         / \
              /                         /   \
             6                         6-----7
</pre>
<p>Successive unfolds go alternate ways. Taking two unfold at a time is segment replacement by the 0 to 9 figure (rotated as necessary). The curve never crosses itself. Vertices touch at triangular corners. Points can be visited 1, 2 or 3 times.</p>
<p>The two triangles have segment 4-5 between. In general points to a level N=3^k have a single segment between two blobs, for example N=0 to N=3^6=729 below. But as the curve continues it comes back to put further segments there (and a single segment between bigger blobs).</p>

<pre>                 * *
                * * * *
                 * * * *
              * * * * *   * *
             * * * * * * * * * *
              * * * * * * * * * *
             * * * * * * * * * *
              * * * * * * * * * * *
                 * * * * * * * * * *
        * *   * * * * * * * * * * *         * *
       * * * * * * * * * * * * *           * * * *
        * * * * * * * * * * * * *           * * * *
     * * * * * * * * * * * * * *   * *   * * * * *   * *
    O * * * * * * * * * * * * * * * * * * * * * * * * * * E
       * *   * * * * *   * *   * * * * * * * * * * * * * *
            * * * *           * * * * * * * * * * * * *
             * * * *           * * * * * * * * * * * * *
                * *         * * * * * * * * * * *   * *
                           * * * * * * * * * *
                            * * * * * * * * * * *
                               * * * * * * * * * *
                              * * * * * * * * * *
                               * * * * * * * * * *
                                  * *   * * * * *
                                       * * * *
                                        * * * *
                                           * *
</pre>
<p>The top boundary extent is at an angle +60 degrees and the bottom at -30 degrees,</p>

<pre>       / 60 deg
      /
     /
    O-------------------
     --__
         --__ 30 deg
</pre>
<p>An even expansion level is within a rectangle with endpoint at X=2*3^(k/2),Y=0.</p> <h3>Arms</h3>
<p>The curve fills a sixth of the plane and six copies rotated by 60, 120, 180, 240 and 300 degrees mesh together perfectly. The &quot;arms&quot; parameter can choose 1 to 6 such curve arms successively advancing.</p>
<p>For example &quot;arms =&gt; 6&quot; begins as follows. N=0,6,12,18,etc is the first arm (the same shape as the plain curve above), then N=1,7,13,19 the second, N=2,8,14,20 the third, etc.</p>

<pre>                  \         /             \           /
                   \       /               \         /
                --- 7,8,26 ----------------- 1,12,19 ---
                  /        \               /         \
     \           /          \             /           \          /
      \         /            \           /             \        /
    --- 3,14,21 ------------- 0,1,2,3,4,5 -------------- 6,11,24 ---
      /         \            /           \             /        \
     /           \          /             \           /          \
                  \        /               \         /
               ---- 9,10,28 ---------------- 5,16,23 ---
                  /        \               /         \
                 /          \             /           \
</pre>
<p>With six arms every X,Y point is visited three times, except the origin 0,0 where all six begin. Every edge between points is traversed once.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::AlternateTerdragon-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::AlternateTerdragon-&gt;new (arms =&gt; 6)&quot;</dt> 
<dd>Create and return a new path object. <p>The optional &quot;arms&quot; parameter can make 1 to 6 copies of the curve, each arm successively advancing.</p> </dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list. <p>Fractional positions give an X,Y position along a straight line between the integer positions.</p> </dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. If there's nothing at &quot;$x,$y&quot; then return &quot;undef&quot;. <p>The curve can visit an &quot;$x,$y&quot; up to three times. &quot;xy_to_n()&quot; returns the smallest of the these N values.</p> </dd> 
<dt>&quot;@n_list = $path-&gt;xy_to_n_list ($x,$y)&quot;</dt> 
<dd>Return a list of N point numbers for coordinates &quot;$x,$y&quot;. <p>The origin 0,0 has &quot;arms_count()&quot; many N since it's the starting point for each arm. Other points have up to 3 Ns for a given &quot;$x,$y&quot;. If arms=6 then every even &quot;$x,$y&quot; except the origin has exactly 3 Ns.</p> </dd>
</dl> <h3>Descriptive Methods</h3>
<dl> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return 0, the first N in the path.</dd> 
<dt>&quot;$dx = $path-&gt;dx_minimum()&quot;</dt> 
 
<dt>&quot;$dx = $path-&gt;dx_maximum()&quot;</dt> 
 
<dt>&quot;$dy = $path-&gt;dy_minimum()&quot;</dt> 
 
<dt>&quot;$dy = $path-&gt;dy_maximum()&quot;</dt> 
<dd>The dX,dY values on the first arm take three possible combinations, being 120 degree angles.  <pre>    dX,dY   for arms=1
    -----
     2, 0        dX minimum = -1, maximum = +2
    -1, 1        dY minimum = -1, maximum = +1
     1,-1
    </pre> <p>For 2 or more arms the second arm is rotated by 60 degrees so giving the following additional combinations, for a total six. This changes the dX minimum.</p>  <pre>    dX,dY   for arms=2 or more
    -----
    -2, 0        dX minimum = -2, maximum = +2
     1, 1        dY minimum = -1, maximum = +1
    -1,-1
    </pre> </dd> 
<dt>&quot;$sum = $path-&gt;sumxy_minimum()&quot;</dt> 
 
<dt>&quot;$sum = $path-&gt;sumxy_maximum()&quot;</dt> 
<dd>Return the minimum or maximum values taken by coordinate sum X+Y reached by integer N values in the path. If there's no minimum or maximum then return &quot;undef&quot;. <p>S=X+Y is an anti-diagonal. The first arm is entirely above a line 135deg -- -45deg, per the +60deg to -30deg extents shown above. Likewise the second arm which is to 60+60=120deg. They have &quot;sumxy_minimum = 0&quot;. More arms and all &quot;sumxy_maximum&quot; are unbounded so &quot;undef&quot;.</p> </dd> 
<dt>&quot;$diffxy = $path-&gt;diffxy_minimum()&quot;</dt> 
 
<dt>&quot;$diffxy = $path-&gt;diffxy_maximum()&quot;</dt> 
<dd>Return the minimum or maximum values taken by coordinate difference X-Y reached by integer N values in the path. If there's no minimum or maximum then return &quot;undef&quot;. <p>D=X-Y is a leading diagonal. The first arm is entirely right of a line 45deg -- -135deg, per the +60deg to -30deg extents shown above, so it has &quot;diffxy_minimum = 0&quot;. More arms and all &quot;diffxy_maximum&quot; are unbounded so &quot;undef&quot;.</p> </dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 3**$level)&quot;, or for multiple arms return &quot;(0, $arms * 3**$level + ($arms-1))&quot;. <p>There are 3^level segments in a curve level, so 3^level+1 points numbered from 0. For multiple arms there are arms*(3^level+1) points, numbered from 0 so n_hi = arms*(3^level+1)-1.</p> </dd>
</dl> <h2>FORMULAS</h2> <h3>Turn</h3>
<p>At each point N the curve always turns 120 degrees either to the left or right, it never goes straight ahead. If N is written in ternary then the lowest non-zero digit at its position gives the turn. Positions are counted from 0 for the least significant digit and up from there.</p>

<pre>   turn          ternary lowest non-zero digit
   -----     ---------------------------------------
   left      1 at even position or 2 at odd position
   right     2 at even position or 1 at odd position
</pre>
<p>The flip of turn at odd positions is the &quot;alternating&quot; in the curve.</p>

<pre>   next turn         ternary lowest non-2 digit
   ---------    ---------------------------------------
     left       0 at even position or 1 at odd position
     right      1 at even position or 0 at odd position
</pre> <h3>Total Turn</h3>
<p>The direction at N, ie. the total cumulative turn, is given by the 1 digits of N written in ternary.</p>

<pre>    direction = 120deg * sum / +1  if digit=1 at even position
                             \ -1  if digit=1 at odd position
</pre>
<p>This is used mod 3 for &quot;n_to_dxdy()&quot;.</p> <h3>X,Y to N</h3>
<p>The current code is roughly the same as &quot;TerdragonCurve&quot; &quot;xy_to_n()&quot;, but with a conjugate (negate Y, reverse direction d) after each digit low to high.</p> <h3>X,Y Visited</h3>
<p>When arms=6 all &quot;even&quot; points of the plane are visited. As per the triangular representation of X,Y this means</p>

<pre>    X+Y mod 2 == 0        &quot;even&quot; points
</pre> <h2>OEIS</h2>
<p>Sequences in Sloane's Online Encyclopedia of Integer Sequences related to the alternate terdragon include,</p>

<p>&lt;http://oeis.org/A156595&gt; (etc)</p>

<pre>    A156595   next turn 0=left, 1=right (morphism)
    A189715   N positions of left turns
    A189716   N positions of right turns
    A189717   count right turns so far
</pre> <h2>HOUSE OF GRAPHS</h2>
<p>House of Graphs entries for the alternate terdragon curve as a graph include</p>

<p>&lt;https://hog.grinvin.org/ViewGraphInfo.action?id=19655&gt; etc</p>

<pre>    19655     level=0 (1-segment path)
    594       level=1 (3-segment path)
    30397     level=2
    30399     level=3
    33575     level=4
    33577     level=5
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::TerdragonCurve</p>
<p>Math::PlanePath::DragonCurve, Math::PlanePath::AlternatePaper</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
