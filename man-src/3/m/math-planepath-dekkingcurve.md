---
title: "Math::PlanePath::DekkingCurve(3)"
name: "math-planepath-dekkingcurve"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-dekkingcurve/"
description: "Math::PlanePath::DekkingCurve – 5x5 self-similar edge curve"
---

<p>Math::PlanePath::DekkingCurve -- 5x5 self-similar edge curve</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::DekkingCurve;
 my $path = Math::PlanePath::DekkingCurve-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is an integer version of a 5x5 self-similar curve from</p>

<p>F. M. Dekking, &quot;Recurrent Sets&quot;, Advances in Mathematics, volume 44, 1982, pages 79-104, section 4.9 &quot;Gosper-Type Curves&quot;</p>
<p>This is also a horizontal mirror image of the E-curve from</p>

<p>Douglas M. McKenna, &quot;SquaRecurves, E-Tours, Eddies, and Frenzies: Basic Families of Peano Curves on the Square Grid&quot;, in &quot;The Lighter Side of Mathematics: Proceedings of the Eugene Strens Memorial Conference on Recreational Mathematics and its History&quot;, Mathematical Association of America, 1994, pages 49-73, ISBN 0-88385-516-X</p>
<p>The base pattern is N=0 to N=25. It repeats with rotations or reversals which make the ends join. For example N=75 to N=100 is the base pattern in reverse, ie. from N=25 down to N=0. Or N=50 to N=75 is reverse and also rotate by -90.</p>

<pre>    10 |             123-124-125-...      86--85
       |               |                   |   |
     9 | 115-116-117 122-121  90--89--88--87  84
       |   |       |       |   |               |
     8 | 114-113 118-119-120  91--92--93  82--83
       |       |                       |   |
     7 |     112 107-106 103-102  95--94  81  78--77
       |       |   |   |   |   |   |       |   |   |
     6 |     111 108 105-104 101  96--97  80--79  76
       |       |   |           |       |           |
     5 |     110-109  14--15 100--99--98  39--40  75          66--65
       |               |   |               |   |   |           |   |
     4 |  10--11--12--13  16  35--36--37--38  41  74  71--70  67  64
       |   |               |   |               |   |   |   |   |   |
     3 |   9---8---7  18--17  34--33--32  43--42  73--72  69--68  63
       |           |   |               |   |                       |
     2 |       5---6  19  22--23  30--31  44  47--48  55--56--57  62--61
       |       |       |   |   |   |       |   |   |   |       |       |
     1 |       4---3  20--21  24  29--28  45--46  49  54--53  58--59--60
       |           |           |       |           |       |
    Y=0|   0---1---2          25--26--27          50--51--52
       +----------------------------------------------------------------
         X=0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15
</pre>
<p>The curve segments correspond to edges of squares in a 5x5 arrangement.</p>

<pre>     +     +     +    14----15     +
                       |  v  |&gt;     
        ^     ^       &lt;|     |
    10----11----12----13    16     +
     |              v        |&gt;     
     |&gt;       ^           ^  |
     9-----8-----7    18----17     +
        v  |     |     |&gt;           
              ^  |&gt;    |        ^
     +     5-----6    19    22----23
           |          &lt;|     |    &lt;|
          &lt;|  ^        |    &lt;|     |
     +     4-----3    20----21 -- 24
                 |       v        &lt;|
        ^     ^  |&gt;                |
     0-----1-----2     +     +    25
</pre>
<p>The little notch marks show which square each edge represents and which it expands into at the next level. For example N=1 to N=2 has its notch on the left so the next level N=25 to N=50 expands on the left.</p>
<p>All the directions are made by rotating the base pattern. When the expansion is on the right the segments go in reverse. For example N=2 to N=3 expands on the right and is made by rotating the base pattern clockwise 90 degrees. This means that N=2 becomes the 25 end, and following the curve to the 0 start at N=3.</p>
<p>Dekking writes these directions as a sequence of 25 symbols s(i,j) where i=0 for left plain or i=1 for right reversal and j=0,1,2,3 direction j*90 degrees anti-clockwise so E,N,W,S.</p> <h3>Arms</h3>
<p>The optional &quot;arms&quot; parameter can give up to four copies of the curve, each advancing successively. Each copy is in a successive quadrant.</p>

<pre>    arms =&gt; 3                |
                      67-70-73       42-45                  5
                       |              |  |
             43-46-49 64-61 30-33-36-39 48                  4
              |     |     |  |           |
             40-37 52-55-58 27-24-21 54-51                  3
                 |                 |  |
                34 19-16  7--4 15-18 57 66-69               2
                 |  |  |  |  |  |     |  |  |
                31 22 13-10  1 12--9 60-63 72               1
                 |  |              |        |
        ...--74 28-25  5--2  0--3--6       75-...     &lt;-- Y=0
              |        |
             71 62-59  8-11                                -1
              |  |  |     |
             68-65 56 17-14                                -2
                    |  |
                50-53 20-23-26                             -3
                 |           |
                47 38-35-32-29                             -4
                 |  |
                44-41                                      -5
                             ^
         ... -5 -4 -3 -2 -1 X=0 1  2  3  4  5 ...
</pre>
<p>The origin is N=0 and is on the first arm only. The second and subsequent arms begin 1,2,etc. The curves interleave perfectly on the axes where the arms meet. The result is that arms=4 fills the plane visiting each integer X,Y exactly once and not touching or crossing.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for the behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::DekkingCurve-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::DekkingCurve-&gt;new (arms =&gt; $a)&quot;</dt> 
<dd>Create and return a new path object. <p>The optional &quot;arms&quot; parameter gives between 1 and 4 copies of the curve successively advancing.</p> </dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 25**$level)&quot;, or for multiple arms return &quot;(0, $arms * 25**$level)&quot;. <p>There are 25^level + 1 points in a level, numbered starting from 0. On the second and third arms the origin is omitted (so as not to repeat that point) and so just 25^level for them, giving 25^level+1 + (arms-1)*25^level = arms*25^level + 1 many points starting from 0.</p> </dd>
</dl> <h2>FORMULAS</h2> <h3>X Axis Segments</h3>
<p>In the sample points above there are some line segments on the X axis. A segment X to X+1 is traversed or not according to</p>

<pre>    X digits in base 5
    traversed        if X==0
    traversed        if low digit 1
    not-traversed    if low digit 2 or 3 or 4
    when low digit == 0
      traversed      if lowest non-zero 1 or 2
      not-traversed  if lowest non-zero 3 or 4
    XsegPred(X) = 1,1,0,0,0,1,1,0,0,0,1,1,0,0,0,0,1,0,...
     =1 at 0,1,5,6,10,11,16,21,25,26,30,31,35,36,41,...
</pre>
<p>In the samples the segments at X=1, X=6 and X=11 segments traversed are low digit 1. Their preceding X=5 and X=10 segments are low digit==0 and the lowest non-zero 1 or 2 (respectively). At X=15 however the lowest non-zero is 3 and so not-traversed there.</p>
<p>In general in groups of 5 there is always X==1 mod 5 traversed but its preceding X==0 mod 5 is traversed or not according to lowest non-zero 1,2 or 3,4.</p>
<p>This pattern is found by considering how the base pattern expands. The plain base pattern has its south edge on the X axis. The first two sub-parts of that south edge are the base pattern unrotated, so the south edge again, but the other parts rotated. In general the sides are</p>

<pre>           0 1 2 3 4
    S  -&gt;  S,S,E,N,W
    E  -&gt;  S,S,E,N,N
    N  -&gt;  W,S,E,N,N
    W  -&gt;  W,S,E,N,W
</pre>
<p>Starting in S and taking digits high to low a segment is traversed when the final state is S again.</p>
<p>Any digit 1,2,3 goes to S,E,N respectively. If no 1,2,3 at all then S start. At the lowest 1,2,3 there are only digits 0,4 below. If no such digits then only digit 1 which is S, or no digits at all for N=0, is traversed. If one or more 0s below then E goes to S so a lowest non-zero 2 means traversed too. If there is any 4 then it goes to N or W and in those states both 0,4 stay in N or W so not-traversed.</p>
<p>The transitions from the lowest 1,2,3 can be drawn in a state diagram,</p>

<pre>               +--+
               v  |4                           base 5 digits of X
               North  &lt;---+    &lt;-------+       high to low
             /            |            |
            /0            |4           |
           /              |            |3
    +-&gt;   v               |       2    |  
    |   West             East  &lt;--- start lowest 1,2,3
    +--   ^               |            |
    0,4    \              |            |1
            \4            |0           |or no 1,2,3 at all
             \            |            |
               South  &lt;---+    &lt;-------+
               ^  |0
               +--+
</pre>
<p>The full diagram, starting from the top digit, is less clear</p>

<pre>               +--+
               v  |3,4
        +---&gt;  North  &lt;---+
       3|    /  | ^  \    |3,4
        |   /0  1 |  2\   |              base 5 digits of X
        |  /    | |    \  |              high to low
    +-&gt; | v     | |     v |   &lt;-+
    |   West 2---------&gt; East   |        start in South,
    +-- | ^     | |     ^ |   --+        segment traversed
    0,4 |  \    | |    /  |    2         if end in South
        |   \4  | 3  2/   |
       1|    \  v |  /    |0,1
        +---&gt;  South  &lt;---+
               ^  |0,1
               +--+
</pre>
<p>but allows usual DFA state machine manipulations to reverse to go low to high.</p>

<pre>          +---------- start ----------+
          |       1    0|   2,3,4     |         base 5 digits of X
          |             |             |         low to high
          v       1,2   v   3,4       v
    traversed &lt;------- m1 -------&gt; not-traversed
                      0| ^
                       +-+
</pre>
<p>In state m1 a 0 digit loops back to m1 so finds the lowest non-zero. States start and m1 are the same except for the behaviour of digit 2 and so in the rules above the result for digit 2 differs according to whether there are any low 0s.</p> <h3>Y Axis Segments</h3>
<p>The Y axis can be treated similarly</p>

<pre>    Y digits in base 5  (with a single 0 digit if Y==0)
    traversed        if lowest digit 3
    not-traversed    if lowest digit 0 or 1 or 2
    when lowest digit == 4
      traversed      if lowest non-4 is 2 or 3
      not-traversed  if lowest non-4 is 0 or 1
    YsegPred(X) = 0,0,0,1,0,0,0,0,1,0,0,0,0,1,1,0,0,...
     =1 at 3,8,13,14,18,19,23,28,33,38,39,43,44,48,...
</pre>
<p>The Y axis goes around the base square clockwise, so the digits are reversed 0&lt;-&gt;4 from the X axis for the state transitions. The initial state is W.</p>

<pre>           0 1 2 3 4
    S  -&gt;  W,N,E,S,S
    E  -&gt;  N,N,E,S,S
    N  -&gt;  N,N,E,S,W
    W  -&gt;  W,N,E,S,W
</pre>
<p>N and W can be merged as equivalent. Their only difference is digit 0 going to N or W and both of those are final result not-traversed.</p>
<p>Final state S is reached if the lowest digit is 3, or if state S or E are reached by digit 2 or 3 and then only 4s below.</p> <h3>X,Y Axis Interleaving</h3>
<p>For arms=2 the second copy of the curve is rotated +90 degrees, and similarly a third or fourth copy in arms=3 or 4. This means each axis is a Y axis of the quadrant before and an X axis of the quadrant after. When this happens the segments do not overlap nor does the curve touch.</p>
<p>This is seen from the digit rules above. The 1 mod 5 segment is always traversed by X and never by Y. The 2 mod 5 segment is never traversed by either. The 3 mod 5 segment is always traversed by Y and never by X.</p>
<p>The 0 mod 5 segment is sometimes traversed by X, and never by Y. The 4 mod 5 segment is sometimes traversed by Y, and never by Y.</p>

<pre>        0       1       2       3       4
    *-------*-------*-------*-------*-------*
        X       X    neither    Y       Y
      maybe                            maybe
</pre>
<p>A 4 mod 5 segment has one or more trailing 4s and at +1 for the next segment they become 0s and increment the lowest non-4.</p>

<pre>    +--------+-----+-------+                 
    |  ...   |  d  | 4...4 |   N   == 4 mod 5    X never
    +--------+-----+-------+                     Y maybe
    +--------+-----+-------+
    |  ...   | d+1 | 0...0 |   N+1 == 0 mod 5    X maybe
    +--------+-----+-------+                     Y never
</pre>
<p>Per the Y rule, a 4 mod 5 segment is traversed when d=2,3. The following segment is then d+1=3,4 as lowest non-zero which in the X rule is not-traversed. Conversely in the Y rule not-traversed when d=0,1 which becomes d+1=1,2 which in the X rule is traversed.</p>
<p>So exactly one of two consecutive 4 mod 5 and 0 mod 5 segments are traversed.</p>

<pre>    XsegPred(X) or YsegPred = 1,1,0,1,0,1,1,0,1,0,1,1,0,1,1,...
     =1 at 0,1,3,5,6,8,10,11,13,14,16,18,19,21,23,25,...
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::DekkingCentres, Math::PlanePath::CincoCurve, Math::PlanePath::PeanoCurve</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
