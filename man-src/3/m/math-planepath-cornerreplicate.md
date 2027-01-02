---
title: "Math::PlanePath::CornerReplicate(3)"
name: "math-planepath-cornerreplicate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-cornerreplicate/"
description: "Math::PlanePath::CornerReplicate – replicating U parts"
---

<p>Math::PlanePath::CornerReplicate -- replicating U parts</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::CornerReplicate;
 my $path = Math::PlanePath::CornerReplicate-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path is a self-similar replicating corner fill with 2x2 blocks. It's sometimes called a &quot;U order&quot; since the base N=0 to N=3 is like a &quot;U&quot; (sideways).</p>

<pre>     7  | 63--62  59--58  47--46  43--42
        |      |       |       |       |
     6  | 60--61  56--57  44--45  40--41
        |          |               |
     5  | 51--50  55--54  35--34  39--38
        |      |       |       |       |
     4  | 48--49  52--53  32--33  36--37
        |                  |
     3  | 15--14  11--10  31--30  27--26
        |      |       |       |       |
     2  | 12--13   8-- 9  28--29  24--25
        |          |               |
     1  |  3-- 2   7-- 6  19--18  23--22
        |      |       |       |       |
    Y=0 |  0-- 1   4-- 5  16--17  20--21
        +--------------------------------
          X=0  1   2   3   4   5   6   7
</pre>
<p>The pattern is the initial N=0 to N=3 section,</p>

<pre>    +-------+-------+
    |       |       |
    |   3   |   2   |
    |       |       |
    +-------+-------+
    |       |       |
    |   0   |   1   |
    |       |       |
    +-------+-------+
</pre>
<p>It repeats as 2x2 blocks arranged in the same pattern, then 4x4 blocks, etc. There's no rotations or reflections within sub-parts.</p>
<p>X axis N=0,1,4,5,16,17,etc is all the integers which use only digits 0 and 1 in base 4. For example N=17 is 101 in base 4.</p>
<p>Y axis N=0,3,12,15,48,etc is all the integers which use only digits 0 and 3 in base 4. For example N=51 is 303 in base 4.</p>
<p>The X=Y diagonal N=0,2,8,10,32,34,etc is all the integers which use only digits 0 and 2 in base 4.</p>
<p>The X axis is the same as the &quot;ZOrderCurve&quot;. The Y axis here is the X=Y diagonal of the &quot;ZOrderCurve&quot;, and conversely the X=Y diagonal here is the Y axis of the &quot;ZOrderCurve&quot;.</p>
<p>The N value at a given X,Y is converted to or from the &quot;ZOrderCurve&quot; by transforming base-4 digit values 2&lt;-&gt;3. This can be done by a bitwise &quot;X xor Y&quot;. When Y has a 1-bit the xor swaps 2&lt;-&gt;3 in N.</p>

<pre>    ZOrder X  = CRep X xor CRep Y
    ZOrder Y  = CRep Y
    CRep X  = ZOrder X xor ZOrder Y
    CRep Y  = ZOrder Y
</pre>
<p>See Math::PlanePath::LCornerReplicate for a rotating corner form.</p> <h3>Level Ranges</h3>
<p>A given replication extends to</p>

<pre>    Nlevel = 4^level - 1
    0 &lt;= X &lt; 2^level
    0 &lt;= Y &lt; 2^level
</pre> <h3>Hamming Distance</h3>
<p>The Hamming distance between two integers X and Y is the number of bit positions where the two values differ when written in binary. In this corner replicate each bit-pair of N becomes a bit of X and a bit of Y,</p>

<pre>       N      X   Y
    ------   --- ---
    0 = 00    0   0
    1 = 01    1   0     &lt;- difference 1 bit
    2 = 10    1   1
    3 = 11    0   1     &lt;- difference 1 bit
</pre>
<p>So the Hamming distance is the number of base4 bit-pairs of N which are 01 or 11. Counting bit positions from 0 for least significant bit, this is the 1-bits in even positions,</p>

<pre>    HammingDist(X,Y) = count 1-bits at even bit positions in N
                     = 0,1,0,1, 1,2,1,2, 0,1,0,1, 1,2,1,2, ... (A139351)
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::CornerReplicate-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>The returned range is exact, meaning $n_lo and $n_hi are the smallest and biggest in the rectangle.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 4**$level - 1)&quot;.</dd>
</dl> <h2>FORMULAS</h2> <h3>N to dX,dY</h3>
<p>The change dX,dY is given by N in base 4 count trailing 3s and the digit above those trailing 3s.</p>

<pre>    N = ...[d]333...333      base 4
              \--exp--/
</pre>
<p>When N to N+1 crosses between 4^k blocks it goes as follows. Within a block the pattern is the same, since there's no rotations or transposes etc.</p>

<pre>    N, N+1        X      Y        dX       dY       dSum     dDiffXY
    --------   -----  -------   -----  --------    ------    -------
    033..33       0    2^k-1      2^k  -(2^k-1)        +1    2*2^k-1
    100..00      2^k       0
    133..33      2^k    2^k-1       0       +1         +1       -1
    200..00      2^k    2^k
    133..33      2^k  2*2^k-1    -2^k     1-2^k   -(2^k-1)      -1
    200..00       0     2^k
    133..33       0   2*2^k-1   2*2^k -(2*2^k-1)       +1    4*2^k-1
    200..00    2*2^k      0
</pre>
<p>It can be noted dSum=dX+dY the change in X+Y is at most +1, taking values 1, -1, -3, -7, -15, etc. The crossing from block 2 to 3 drops back, such as at N=47=&quot;233&quot; to N=48=&quot;300&quot;. Everywhere else it advances by +1 anti-diagonal.</p>
<p>The difference dDiffXY=dX-dY the change in X-Y decreases at most -1, taking similar values -1, 1, 3, 7, 15, etc but in a different order to dSum.</p> <h2>OEIS</h2>
<p>This path is in Sloane's Online Encyclopedia of Integer Sequences as</p>

<p>&lt;http://oeis.org/A000695&gt; (etc)</p>

<pre>    A059906    Y coordinate
    A059905    X xor Y, being ZOrderCurve X
    A139351    HammingDist(X,Y), count 1-bits at even positions in N
    A000695    N on X axis, base 4 digits 0,1 only
    A001196    N on Y axis, base 4 digits 0,3 only
    A062880    N on diagonal, base 4 digits 0,2 only
    A163241    permutation base-4 flip 2&lt;-&gt;3,
                 converts N to ZOrderCurve N, and back
    A048647    permutation N at transpose Y,X
                 base4 digits 1&lt;-&gt;3
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::LTiling, Math::PlanePath::SquareReplicate, Math::PlanePath::GosperReplicate, Math::PlanePath::ZOrderCurve, Math::PlanePath::GrayCode</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
