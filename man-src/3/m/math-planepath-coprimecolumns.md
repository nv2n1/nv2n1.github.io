---
title: "Math::PlanePath::CoprimeColumns(3)"
name: "math-planepath-coprimecolumns"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-coprimecolumns/"
description: "Math::PlanePath::CoprimeColumns – coprime X,Y by columns"
---

<p>Math::PlanePath::CoprimeColumns -- coprime X,Y by columns</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::CoprimeColumns;
 my $path = Math::PlanePath::CoprimeColumns-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path visits points X,Y which are coprime, ie. no common factor so gcd(X,Y)=1, in columns from Y=0 to Y&lt;=X.</p>

<pre>    13 |                                          63
    12 |                                       57
    11 |                                    45 56 62
    10 |                                 41    55
     9 |                              31 40    54 61
     8 |                           27    39    53
     7 |                        21 26 30 38 44 52
     6 |                     17          37    51
     5 |                  11 16 20 25    36 43 50 60
     4 |                9    15    24    35    49
     3 |             5  8    14 19    29 34    48 59
     2 |          3     7    13    23    33    47
     1 |    0  1  2  4  6 10 12 18 22 28 32 42 46 58
    Y=0|
       +---------------------------------------------
       X=0  1  2  3  4  5  6  7  8  9 10 11 12 13 14
</pre>
<p>Since gcd(X,0)=0 the X axis itself is never visited, and since gcd(K,K)=K the leading diagonal X=Y is not visited except X=1,Y=1.</p>
<p>The number of coprime pairs in each column is Euler's totient function phi(X). Starting N=0 at X=1,Y=1 means N=0,1,2,4,6,10,etc horizontally along row Y=1 are the cumulative totients</p>

<pre>                          i=K
    cumulative totient = sum   phi(i)
                          i=1
</pre>
<p>Anything making a straight line etc in the path will probably be related to totient sums in some way.</p>
<p>The pattern of coprimes or not within a column is the same going up as going down, since X,X-Y has the same coprimeness as X,Y. This means coprimes occur in pairs from X=3 onwards. When X is even the middle point Y=X/2 is not coprime since it has common factor 2 from X=4 onwards. So there's an even number of points in each column from X=2 onwards and those cumulative totient totals horizontally along X=1 are therefore always even likewise.</p> <h3>Direction Down</h3>
<p>Option &quot;direction =&gt; 'down'&quot; reverses the order within each column to go downwards to the X axis.</p>

<pre>    direction =&gt; &quot;down&quot;
     8 |                           22
     7 |                        18 23        numbering
     6 |                     12              downwards
     5 |                  10 13 19 24            |
     4 |                6    14    25            |
     3 |             4  7    15 20               v
     2 |          2     8    16    26
     1 |    0  1  3  5  9 11 17 21 27
    Y=0|
       +-----------------------------
       X=0  1  2  3  4  5  6  7  8  9
</pre> <h3>N Start</h3>
<p>The default is to number points starting N=0 as shown above. An optional &quot;n_start&quot; can give a different start with the same shape, For example to start at 1,</p>

<pre>    n_start =&gt; 1
     8 |                           28
     7 |                        22 27
     6 |                     18
     5 |                  12 17 21 26
     4 |               10    16    25
     3 |             6  9    15 20
     2 |          4     8    14    24
     1 |    1  2  3  5  7 11 13 19 23
    Y=0|
       +------------------------------
       X=0  1  2  3  4  5  6  7  8  9
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::CoprimeColumns-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::CoprimeColumns-&gt;new (direction =&gt; $str, n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new path object. &quot;direction&quot; (a string) can be  <pre>    &quot;up&quot;       (the default)
    &quot;down&quot;
    </pre> </dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd> 
<dt>&quot;$bool = $path-&gt;xy_is_visited ($x,$y)&quot;</dt> 
<dd>Return true if &quot;$x,$y&quot; is visited. This means $x and $y have no common factor. This is tested with a GCD and is much faster than the full &quot;xy_to_n()&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>The current implementation is fairly slack and is slow on medium to large N. A table of cumulative totients is built and retained up to the highest X column number used.</p> <h2>OEIS</h2>
<p>This pattern is in Sloane's Online Encyclopedia of Integer Sequences in a couple of forms,</p>

<p>&lt;http://oeis.org/A002088&gt; (etc)</p>

<pre>    n_start=0 (the default)
      A038567    X coordinate, reduced fractions denominator
      A020653    X-Y diff, fractions denominator by diagonals
                   skipping N=0 initial 1/1
      A002088    N on X axis, cumulative totient
      A127368    by columns Y coordinate if coprime, 0 if not
      A054521    by columns 1 if coprime, 0 if not
      A054427    permutation columns N -&gt; RationalsTree SB N X/Y&lt;1
      A054428      inverse, SB X/Y&lt;1 -&gt; columns
      A121998    Y of skipped X,Y among 2&lt;=Y&lt;=X, those not coprime
      A179594    X column position of KxK square unvisited
    n_start=1
      A038566    Y coordinate, reduced fractions numerator
      A002088    N on X=Y+1 diagonal, cumulative totient
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::DiagonalRationals, Math::PlanePath::RationalsTree, Math::PlanePath::PythagoreanTree, Math::PlanePath::DivisibleColumns</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
