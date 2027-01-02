---
title: "Math::PlanePath::Diagonals(3)"
name: "math-planepath-diagonals"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-diagonals/"
description: "Math::PlanePath::Diagonals – points in diagonal stripes"
---

<p>Math::PlanePath::Diagonals -- points in diagonal stripes</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::Diagonals;
 my $path = Math::PlanePath::Diagonals-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path follows successive diagonals going from the Y axis down to the X axis.</p>

<pre>      6  |  22
      5  |  16  23
      4  |  11  17  24
      3  |   7  12  18  ...
      2  |   4   8  13  19
      1  |   2   5   9  14  20
    Y=0  |   1   3   6  10  15  21
         +-------------------------
           X=0   1   2   3   4   5
</pre>
<p>N=1,3,6,10,etc on the X axis is the triangular numbers. N=1,2,4,7,11,etc on the Y axis is the triangular plus 1, the next point visited after the X axis.</p> <h3>Direction</h3>
<p>Option &quot;direction =&gt; 'up'&quot; reverses the order within each diagonal to count upward from the X axis.</p>

<pre>    direction =&gt; &quot;up&quot;
      5  |  21
      4  |  15  20
      3  |  10  14  19 ...
      2  |   6   9  13  18  24
      1  |   3   5   8  12  17  23
    Y=0  |   1   2   4   7  11  16  22
         +-----------------------------
           X=0   1   2   3   4   5   6
</pre>
<p>This is merely a transpose changing X,Y to Y,X, but it's the same as in &quot;DiagonalsOctant&quot; and can be handy to control the direction when combining &quot;Diagonals&quot; with some other path or calculation.</p> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start, in the same diagonals sequence. For example to start at 0,</p>

<pre>    n_start =&gt; 0,                    n_start=&gt;0
    direction=&gt;&quot;down&quot;                direction=&gt;&quot;up&quot;
      4  |  10                       |  14
      3  |   6 11                    |   9 13
      2  |   3  7 12                 |   5  8 12
      1  |   1  4  8 13              |   2  4  7 11
    Y=0  |   0  2  5  9 14           |   0  1  3  6 10
         +-----------------          +-----------------
           X=0  1  2  3  4             X=0  1  2  3  4
</pre>
<p>N=0,1,3,6,10,etc on the Y axis of &quot;down&quot; or the X axis of &quot;up&quot; is the triangular numbers Y*(Y+1)/2.</p> <h3>X,Y Start</h3>
<p>Options &quot;x_start =&gt; $x&quot; and &quot;y_start =&gt; $y&quot; give a starting position for the diagonals. For example to start at X=1,Y=1</p>

<pre>      7  |   22               x_start =&gt; 1,
      6  |   16 23            y_start =&gt; 1
      5  |   11 17 24
      4  |    7 12 18 ...
      3  |    4  8 13 19
      2  |    2  5  9 14 20
      1  |    1  3  6 10 15 21
    Y=0  |
         +------------------
         X=0  1  2  3  4  5
</pre>
<p>The effect is merely to add a fixed offset to all X,Y values taken and returned, but it can be handy to have the path do that to step through non-negatives or similar.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::Diagonals-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::Diagonals-&gt;new (direction =&gt; $str, n_start =&gt; $n, x_start =&gt; $x, y_start =&gt; $y)&quot;</dt> 
<dd>Create and return a new path object. The &quot;direction&quot; option (a string) can be  <pre>    direction =&gt; &quot;down&quot;       the default
    direction =&gt; &quot;up&quot;         number upwards from the X axis
    </pre> </dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. <p>For &quot;$n &lt; 0.5&quot; the return is an empty list, it being considered the path begins at 1.</p> </dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. $x and $y are each rounded to the nearest integer, which has the effect of treating each point $n as a square of side 1, so the quadrant x&gt;=-0.5, y&gt;=-0.5 is entirely covered.</dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>The returned range is exact, meaning $n_lo and $n_hi are the smallest and biggest in the rectangle.</dd>
</dl> <h2>FORMULAS</h2> <h3>X,Y to N</h3>
<p>The sum d=X+Y numbers each diagonal from d=0 upwards, corresponding to the Y coordinate where the diagonal starts (or X if direction=up).</p>

<pre>    d=2
        \
    d=1  \
        \ \
    d=0  \ \
        \ \ \
</pre>
<p>N is then given by</p>

<pre>    d = X+Y
    N = d*(d+1)/2 + X + Nstart
</pre>
<p>The d*(d+1)/2 shows how the triangular numbers fall on the Y axis when X=0 and Nstart=0. For the default Nstart=1 it's 1 more than the triangulars, as noted above.</p>
<p>d can be expanded out to the following quite symmetric form. This almost suggests something parabolic but is still the straight line diagonals.</p>

<pre>        X^2 + 3X + 2XY + Y + Y^2
    N = ------------------------ + Nstart
                   2
        (X+Y)^2 + 3X + Y
      = ---------------- + Nstart       (using one square)
                2
</pre> <h3>N to X,Y</h3>
<p>The above formula N=d*(d+1)/2 can be solved for d as</p>

<pre>    d = floor( (sqrt(8*N+1) - 1)/2 )
    # with n_start=0
</pre>
<p>For example N=12 is d=floor((sqrt(8*12+1)-1)/2)=4 as that N falls in the fifth diagonal. Then the offset from the Y axis NY=d*(d-1)/2 is the X position,</p>

<pre>    X = N - d*(d+1)/2
    Y = X - d
</pre>
<p>In the code, fractional N is handled by imagining each diagonal beginning 0.5 back from the Y axis. That's handled by adding 0.5 into the sqrt, which is +4 onto the 8*N.</p>

<pre>    d = floor( (sqrt(8*N+5) - 1)/2 )
    # N&gt;=-0.5
</pre>
<p>The X and Y formulas are unchanged, since N=d*(d-1)/2 is still the Y axis. But each diagonal d begins up to 0.5 before that and therefore X extends back to -0.5.</p> <h3>Rectangle to N Range</h3>
<p>Within each row increasing X is increasing N, and in each column increasing Y is increasing N. So in a rectangle the lower left corner is minimum N and the upper right is maximum N.</p>

<pre>    |            \     \ N max
    |       \ ----------+
    |        |     \    |\
    |        |\     \   |
    |       \| \     \  |
    |        +----------
    |  N min  \  \     \
    +-------------------------
</pre> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A002262&gt; (etc)</p>

<pre>    direction=down (the default)
      A002262    X coordinate, runs 0 to k
      A025581    Y coordinate, runs k to 0
      A003056    X+Y coordinate sum, k repeated k+1 times
      A114327    Y-X coordinate diff
      A101080    HammingDist(X,Y)
      A127949    dY, change in Y coordinate
      A000124    N on Y axis, triangular numbers + 1
      A001844    N on X=Y diagonal
      A185787    total N in row to X=Y diagonal
      A185788    total N in row to X=Y-1
      A100182    total N in column to Y=X diagonal
      A101165    total N in column to Y=X-1
      A185506    total N in rectangle 0,0 to X,Y
    either direction=up,down
      A097806    turn 0=straight, 1=not straight
    direction=down, x_start=1, y_start=1
      A057555    X,Y pairs
      A057046    X at N=2^k
      A057047    Y at N=2^k
    direction=down, n_start=0
      A057554    X,Y pairs
      A023531    dSum = dX+dY, being 1 at N=triangular+1 (and 0)
      A000096    N on X axis, X*(X+3)/2
      A000217    N on Y axis, the triangular numbers
      A129184    turn 1=left,0=right
      A103451    turn 1=left or right,0=straight, but extra initial 1
      A103452    turn 1=left,0=straight,-1=right, but extra initial 1
    direction=up, n_start=0
      A129184    turn 0=left,1=right
    direction=up, n_start=-1
      A023531    turn 1=left,0=right
    direction=down, n_start=-1
      A023531    turn 0=left,1=right
    in direction=up the X,Y coordinate forms are the same but swap X,Y
    either direction=up,down
      A038722    permutation N at transpose Y,X
                   which is direction=down &lt;-&gt; direction=up
    either direction, x_start=1, y_start=1
      A003991    X*Y coordinate product
      A003989    GCD(X,Y) greatest common divisor starting (1,1)
      A003983    min(X,Y)
      A051125    max(X,Y)
    either direction, n_start=0
      A049581    abs(X-Y) coordinate diff
      A004197    min(X,Y)
      A003984    max(X,Y)
      A004247    X*Y coordinate product
      A048147    X^2+Y^2
      A109004    GCD(X,Y) greatest common divisor starting (0,0)
      A004198    X bit-and Y
      A003986    X bit-or Y
      A003987    X bit-xor Y
      A156319    turn 0=straight,1=left,2=right
      A061579    permutation N at transpose Y,X
                   which is direction=down &lt;-&gt; direction=up
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::DiagonalsAlternating, Math::PlanePath::DiagonalsOctant, Math::PlanePath::Corner, Math::PlanePath::Rows, Math::PlanePath::Columns</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
