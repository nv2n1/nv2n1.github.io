---
title: "Math::PlanePath::ImaginaryBase(3)"
name: "math-planepath-imaginarybase"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-imaginarybase/"
description: "Math::PlanePath::ImaginaryBase – replications in four directions"
---

<p>Math::PlanePath::ImaginaryBase -- replications in four directions</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::ImaginaryBase;
 my $path = Math::PlanePath::ImaginaryBase-&gt;new (radix =&gt; 4);
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple pattern arising from complex numbers expressed in a base i*<b>sqrt</b>(2) or other i*sqrt(r) base. Or equivalently by negabinary encoded X,Y digits interleaved. The default radix=2 is</p>

<pre>    38   39   34   35   54   55   50   51        5
    36   37   32   33   52   53   48   49        4
    46   47   42   43   62   63   58   59        3
    44   45   40   41   60   61   56   57        2
     6    7    2    3   22   23   18   19        1
     4    5    0    1   20   21   16   17    &lt;- Y=0
    14   15   10   11   30   31   26   27       -1
    12   13    8    9   28   29   24   25       -2
               ^
    -2   -1   X=0   1    2    3    4    5
</pre>
<p>The pattern can be seen by dividing into blocks as follows,</p>

<pre>    +---------------------------------------+
    | 38   39   34   35   54   55   50   51 |
    |                                       |
    | 36   37   32   33   52   53   48   49 |
    |                                       |
    | 46   47   42   43   62   63   58   59 |
    |                                       |
    | 44   45   40   41   60   61   56   57 |
    +---------+---------+-------------------+
    |  6    7 |  2    3 | 22   23   18   19 |
    |         +----+----+                   |
    |  4    5 |  0 |  1 | 20   21   16   17 |
    +---------+----+----+                   |
    | 14   15   10   11 | 30   31   26   27 |
    |                   |                   |
    | 12   13    8    9 | 28   29   24   25 |
    +-------------------+-------------------+
</pre>
<p>After N=0 at the origin, N=1 replicates that single point to the right. Then that pair repeats above as N=2 and N=3. Then that 2x2 block repeats to the left as N=4 to N=7, then 4x2 repeated below as N=8 to N=16. Then 4x4 to the right as N=16 to N=31, etc. Each repeat is 90 degrees further around. The relative layout and orientation of a sub-part is unchanged when replicated.</p> <h3>Complex Base</h3>
<p>This pattern arises from representing a complex number in &quot;base&quot; i*sqrt(r). For an integer X,Y,</p>

<pre>    base b = i*sqrt(r)
    a[j] = digit 0 to r-1
    X + Y*i*sqrt(r) = a[k]*b^k + ... + a[2]*b^2 + a[1]*b + a[0]
</pre>
<p>and N is the a[j] digits in base r</p>

<pre>    N = a[k]*r^k + ... + a[2]*r^2 + a[1]*r + a[0]
</pre>
<p>The sum has imaginary part with a factor sqrt(r). Dividing that out gives an integer Y. For actual use as a number base, that factor can be omitted and instead fractional digits a[-1]*r^-1 etc used to reach smaller Y values, as for example in Knuth's &quot;quater-imaginary&quot; system of base 2*i, being i*<b>sqrt</b>(4), with digits 0,1,2,3. (Knuth Seminumerical Algorithms section 4.1 and CACM 1960 pp245-247.)</p>
<p>The powers of i in the base give the replication direction, so i^0=1 right, i^1=i up, i^2=-1 right, i^3=-i down, etc. The power of sqrt(r) then spreads the replication in the respective direction. Two steps repeat horizontally and sqrt(r)^2=r hence the doubling of 1x1 to the right, 2x2 to the left, 4x4 to the right, etc, and similarly vertically.</p> <h3>Negabinary</h3>
<p>The way blocks repeat horizontally first to the right and then to the left is per the negabinary system base b=-2.</p>

<pre>    X = x[k]*(-2)^k + ... + x[2]*(-2)^2 + x[1]*(-2) + x[0]
</pre>
<p>The effect is to represent any positive or negative X by a positive integer index NX.</p>

<pre>    X, negabinary: ... -1 -2  0  1  2  3  4  5 ...
    index NX:           2  3  0  1  6  7  4  5
</pre>
<p>Notice how the 0 point replicates to the right as 1 and then that pair 0,1 replicates to the left as 2,3. Then the block 2,3,0,1 repeats to the right as 6,7,4,5 which the same order with 4 added to each. Then the resulting block of eight repeats to the left similarly, in the same order with 8 added to each.</p>
<p>&quot;ImaginaryBase&quot; takes the indexes NX and NY of these negabinary forms and forms N by interleaving the digits (bits) of NX and NY. That interleaving is in the style of the &quot;ZOrderCurve&quot;.</p>

<pre>    zX,zY = ZOrderCurve n_to_xy(N)
    X = to_negabinary(zX)
    Y = to_negabinary(zY)
    X,Y equals ImaginaryBase n_to_xy(N)
</pre>
<p>The &quot;ZOrderCurve&quot; replicates blocks alternately right and up, whereas for &quot;ImaginaryBase&quot; here it's right,up,left,down, and so on repeating.</p> <h3>Radix</h3>
<p>The &quot;radix&quot; parameter controls the radix used to break N into X,Y. For example radix 3 replicates to make 3x1, 3x3, 9x3, 9x9, etc blocks. The replications are radix-1=2 copies of the preceding level at each stage,</p>

<pre>    radix =&gt; 3
    +------------------------+-----------+
    | 24  25  26  15  16  17 | 6   7   8 |      2
    |                        |           |
    | 21  22  23  12  13  14 | 3   4   5 |      1
    |                        +-----------+
    | 18  19  20   9  10  11 | 0   1   2 |  &lt;- Y=0
    +------------------------+-----------+
    | 51  52  53  42  43  44  33  34  35 |     -1
    |                                    |
    | 48  49  50  39  40  41  30  31  32 |     -2
    |                                    |
    | 45  46  47  36  37  38  27  28  29 |     -3
    |                                    |
    | 78  79  80  69  70  71  60  61  62 |     -4
    |                                    |
    | 75  76  77  66  67  68  57  58  59 |     -5
    |                                    |
    | 72  73  74  63  64  65  54  55  56 |     -6
    +------------------------------------+
                               ^
      -6  -5  -4  -3  -2  -1  X=0  1   2
</pre>
<p>X,Y are &quot;negaternary&quot; in this case, and similar negaradix base=-radix for higher values.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::ImaginaryBase-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::ImaginaryBase-&gt;new (radix =&gt; $r)&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>The returned range is exact, meaning $n_lo and $n_hi are the smallest and biggest in the rectangle.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, $radix**$level - 1)&quot;.</dd>
</dl> <h2>FORMULAS</h2> <h3>Rectangle to N Range</h3>
<p>The X and Y ranges can be treated separately and then interleaved,</p>

<pre>    NXmin,NXmax = negaradix range to cover x1..x2
    NYmin,NYmax = negaradix range to cover y1..y2
    Nmin = interleave digits NXmin, NYmin
    Nmax = interleave digits NXmax, NYmax
</pre>
<p>If the NX,NY ranges are exact then the resulting Nmin,Nmax range is exact.</p>
<p>An exact negaradix range can be calculated by digits high to low by considering the range taken by the negaradix form. For example two negaternary digits,</p>

<pre>    N digit              2         1         0
                   +---------+---------+---------+
    N index        | 6  7  8 | 3  4  5 | 0  1  2 |
                   +---------+---------+---------+
    X negaternary   -6 -5 -4  -3 -2 -1   0  1  2
                    ^
                   base
</pre>
<p>Taking the base=-90909...90 which is the lowest taken (where 9 is the radix digit R-1), then the next digit of N is the position from X-base, taken alternately reverse 2,1,0 as shown here or forward 0,1,2.</p> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include,</p>

<p>&lt;http://oeis.org/A057300&gt; (etc)</p>

<pre>    radix=2
      A057300    permutation N at transpose Y,X (swap bit pairs)
    radix=3
      A163327    permutation N at transpose Y,X (swap trit pairs)
    radix=4
      A126006    permutation N at transpose Y,X (swap digit pairs)
    radix=16
      A217558    permutation N at transpose Y,X (swap digit pairs)
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::ImaginaryHalf, Math::PlanePath::CubicBase, Math::PlanePath::ZOrderCurve</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
