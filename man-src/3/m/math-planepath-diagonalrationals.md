---
title: "Math::PlanePath::DiagonalRationals(3)"
name: "math-planepath-diagonalrationals"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-diagonalrationals/"
description: "Math::PlanePath::DiagonalRationals – rationals X/Y by diagonals"
---

<p>Math::PlanePath::DiagonalRationals -- rationals X/Y by diagonals</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::DiagonalRationals;
 my $path = Math::PlanePath::DiagonalRationals-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path enumerates positive rationals X/Y with no common factor, going in diagonal order from Y down to X.</p>

<pre>    17  |    96...
    16  |    80
    15  |    72 81
    14  |    64    82
    13  |    58 65 73 83 97
    12  |    46          84
    11  |    42 47 59 66 74 85 98
    10  |    32    48          86
     9  |    28 33    49 60    75 87
     8  |    22    34    50    67    88
     7  |    18 23 29 35 43 51    68 76 89 99
     6  |    12          36    52          90
     5  |    10 13 19 24    37 44 53 61    77 91
     4  |     6    14    25    38    54    69    92
     3  |     4  7    15 20    30 39    55 62    78 93
     2  |     2     8    16    26    40    56    70    94
     1  |     1  3  5  9 11 17 21 27 31 41 45 57 63 71 79 95
    Y=0 |
        +---------------------------------------------------
         X=0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16
</pre>
<p>The order is the same as the &quot;Diagonals&quot; path, but only those X,Y with no common factor are numbered.</p>

<pre>    1/1,                      N = 1
    1/2, 1/2,                 N = 2 .. 3
    1/3, 1/3,                 N = 4 .. 5
    1/4, 2/3, 3/2, 4/1,       N = 6 .. 9
    1/5, 5/1,                 N = 10 .. 11
</pre>
<p>N=1,2,4,6,10,etc at the start of each diagonal (in the column at X=1) is the cumulative totient,</p>

<pre>    totient(i) = count numbers having no common factor with i
                             i=K
    cumulative_totient(K) =  sum   totient(i)
                             i=1
</pre> <h3>Direction Up</h3>
<p>Option &quot;direction =&gt; 'up'&quot; reverses the order within each diagonal to count upward from the X axis.</p>

<pre>    direction =&gt; &quot;up&quot;
     8 |   27
     7 |   21 26
     6 |   17
     5 |   11 16 20 25
     4 |    9    15    24
     3 |    5  8    14 19
     2 |    3     7    13    23
     1 |    1  2  4  6 10 12 18 22
    Y=0|
       +---------------------------
       X=0  1  2  3  4  5  6  7  8
</pre> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start with the same shape, For example to start at 0,</p>

<pre>    n_start =&gt; 0
     8 |   21
     7 |   17 22
     6 |   11
     5 |    9 12 18 23
     4 |    5    13    24
     3 |    3  6    14 19
     2 |    1     7    15    25
     1 |    0  2  4  8 10 16 20 26
    Y=0|
       +---------------------------
       X=0  1  2  3  4  5  6  7  8
</pre> <h3>Coprime Columns</h3>
<p>The diagonals are the same as the columns in &quot;CoprimeColumns&quot;. For example the diagonal N=18 to N=21 from X=0,Y=8 down to X=8,Y=0 is the same as the &quot;CoprimeColumns&quot; vertical at X=8. In general the correspondence is</p>

<pre>   Xdiag = Ycol
   Ydiag = Xcol - Ycol
   Xcol = Xdiag + Ydiag
   Ycol = Xdiag
</pre>
<p>&quot;CoprimeColumns&quot; has an extra N=0 at X=1,Y=1 which is not present in &quot;DiagonalRationals&quot;. (It would be Xdiag=1,Ydiag=0 which is 1/0.)</p>
<p>The points numbered or skipped in a column up to X=Y is the same as the points numbered or skipped on a diagonal, simply because X,Y no common factor is the same as Y,X+Y no common factor.</p>
<p>Taking the &quot;CoprimeColumns&quot; as enumerating fractions F = Ycol/Xcol with 0 &lt; F &lt; 1 the corresponding diagonal rational 0 &lt; R &lt; infinity is</p>

<pre>           1         F
    R = -------  =  ---
        1/F - 1     1-F
           1         R
    F = -------  =  ---
        1/R + 1     1+R
</pre>
<p>which is a one-to-one mapping between the fractions F &lt; 1 and all rationals.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::DiagonalRationals-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::DiagonalRationals-&gt;new (direction =&gt; $str, n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new path object. &quot;direction&quot; (a string) can be  <pre>    &quot;down&quot;     (the default)
    &quot;up&quot;
    </pre> </dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 1 and if &quot;$n &lt; 1&quot; then the return is an empty list.</dd>
</dl> <h2>BUGS</h2>
<p>The current implementation is fairly slack and is slow on medium to large N. A table of cumulative totients is built and retained for the diagonal d=X+Y.</p> <h2>OEIS</h2>
<p>This enumeration of rationals is in Sloane's Online Encyclopedia of Integer Sequences in the following forms</p>

<p>&lt;http://oeis.org/A020652&gt; (etc)</p>

<pre>    direction=down, n_start=1  (the defaults)
      A020652   X, numerator
      A020653   Y, denominator
      A038567   X+Y sum, starting from X=1,Y=1
      A054431   by diagonals 1=coprime, 0=not
                  (excluding X=0 row and Y=0 column)
      A054430   permutation N at Y/X
                  reverse runs of totient(k) many integers
      A054424   permutation DiagonalRationals -&gt; RationalsTree SB
      A054425     padded with 0s at non-coprimes
      A054426     inverse SB -&gt; DiagonalRationals
      A060837   permutation DiagonalRationals -&gt; FactorRationals
    direction=down, n_start=0
      A157806   abs(X-Y) difference
</pre>
<p>direction=up swaps X,Y.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::CoprimeColumns, Math::PlanePath::RationalsTree, Math::PlanePath::PythagoreanTree</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
