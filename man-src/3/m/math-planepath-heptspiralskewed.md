---
title: "Math::PlanePath::HeptSpiralSkewed(3)"
name: "math-planepath-heptspiralskewed"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-heptspiralskewed/"
description: "Math::PlanePath::HeptSpiralSkewed – integer points around a skewed seven sided spiral"
---

<p>Math::PlanePath::HeptSpiralSkewed -- integer points around a skewed seven sided spiral</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::HeptSpiralSkewed;
 my $path = Math::PlanePath::HeptSpiralSkewed-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path makes a seven-sided spiral by cutting one corner of a square</p>

<pre>    31-30-29-28                       3
     |         \
    32 14-13-12 27                    2
     |  |      \  \
    33 15  4--3 11 26                 1
     |  |  |   \  \  \
    34 16  5  1--2 10 25         &lt;- Y=0
     |  |  |        |  |
    35 17  6--7--8--9 24             -1
     |  |              |
    36 18-19-20-21-22-23             -2
     |
    37-38-39-40-41-...               -3
              ^
    -3 -2 -1 X=0 1  2  3
</pre>
<p>The path is as if around a heptagon, with the left and bottom here as two sides of the heptagon straightened out, and the flat top here skewed across to fit a square grid.</p> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start, in the same pattern. For example to start at 0,</p>

<pre>    30 29 28 27              n_start =&gt; 0
    31 13 12 11 26
    32 14  3  2 10 25
    33 15  4  0  1  9 24
    34 16  5  6  7  8 23
    35 17 18 19 20 21 22
    36 37 38 39 40 ...
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::HeptSpiralSkewed-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::HeptSpiralSkewed-&gt;new (n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. $x and $y are each rounded to the nearest integer, which has the effect of treating each N in the path as centred in a square of side 1, so the entire plane is covered.</dd>
</dl> <h2>FORMULAS</h2> <h3>N to X,Y</h3>
<p>It's convenient to work in terms of Nstart=0 and to take each loop as beginning on the South-West diagonal,</p>

<pre>              top length = d
              30-29-28-27
               |         \
              31          26    diagonal length = d
   left        |            \
   length     32             25
    = 2*d      |               \
              33        0       24
               |                 |    right
              34     .          23    length = d-1
               |                 |
              35 17-18-19-20-21-22
               |
               .    bottom length = 2*d-1
</pre>
<p>The SW diagonal is N=0,5,17,36,etc which is</p>

<pre>    N = (7d-11)*d/2 + 2           # starting d=1 first loop
</pre>
<p>This can be inverted to get d from N</p>

<pre>    d = floor( (sqrt(56*N+9)+11)/14 )
</pre>
<p>The side lengths are as shown above. The first loop is d=1 and for it the &quot;right&quot; vertical length is zero, so no such side on that first loop 0 &lt;= N &lt; 5.</p> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A192136&gt; (etc)</p>

<pre>    n_start=1
      A140065    N on Y axis
    n_start=0
      A001106    N on X axis, 9-gonal numbers
      A218471    N on Y axis
      A022265    N on X negative axis
      A179986    N on Y negative axis, second 9-gonals
      A195023    N on X=Y diagonal
      A022264    N on North-West diagonal
      A186029    N on South-West diagonal
      A024966    N on South-East diagonal
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::SquareSpiral, Math::PlanePath::PentSpiralSkewed, Math::PlanePath::HexSpiralSkewed</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
