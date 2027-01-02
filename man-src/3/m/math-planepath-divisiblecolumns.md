---
title: "Math::PlanePath::DivisibleColumns(3)"
name: "math-planepath-divisiblecolumns"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-divisiblecolumns/"
description: "Math::PlanePath::DivisibleColumns – X divisible by Y in columns"
---

<p>Math::PlanePath::DivisibleColumns -- X divisible by Y in columns</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::DivisibleColumns;
 my $path = Math::PlanePath::DivisibleColumns-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path visits points X,Y where X is divisible by Y going by columns from Y=1 to Y&lt;=X.</p>

<pre>    18 |                                                      57
    17 |                                                   51
    16 |                                                49
    15 |                                             44
    14 |                                          40
    13 |                                       36
    12 |                                    34
    11 |                                 28
    10 |                              26
     9 |                           22                         56
     8 |                        19                      48
     7 |                     15                   39
     6 |                  13                33                55
     5 |                9             25             43
     4 |             7          18          32          47
     3 |          4       12       21       31       42       54
     2 |       2     6    11    17    24    30    38    46    53
     1 |    0  1  3  5  8 10 14 16 20 23 27 29 35 37 41 45 50 52
    Y=0|
       +---------------------------------------------------------
       X=0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18
</pre>
<p>Starting N=0 at X=1,Y=1 means the values 1,3,5,8,etc horizontally on Y=1 are the sums</p>

<pre>     i=K
    sum   numdivisors(i)
     i=1
</pre>
<p>The current implementation is fairly slack and is slow on medium to large N.</p> <h2>Proper Divisors</h2>
<p>&quot;divisor_type =&gt; 'proper'&quot; gives only proper divisors of X, meaning that Y=X itself is excluded.</p>

<pre>     9 |                                                      39
     8 |                                                33
     7 |                                          26
     6 |                                    22                38
     5 |                              16             29
     4 |                        11          21          32
     3 |                   7       13       20       28       37
     2 |             3     6    10    15    19    25    31    36
     1 |       0  1  2  4  5  8  9 12 14 17 18 23 24 27 30 34 35
    Y=0|
       +---------------------------------------------------------
       X=0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18
</pre>
<p>The pattern is the same, but the X=Y line skipped. The high line going up is at Y=X/2, when X is even, that being the highest proper divisor.</p> <h3>N Start</h3>
<p>The default is to number points starting N=0 as shown above. An optional &quot;n_start&quot; can give a different start with the same shape, For example to start at 1,</p>

<pre>    n_start =&gt; 1
     9 |                           23
     8 |                        20
     7 |                     16
     6 |                  14
     5 |               10
     4 |             8          19
     3 |          5       13       22
     2 |       3     7    12    18
     1 |    1  2  4  6  9 11 15 17 21
    Y=0|
       +------------------------------
       X=0  1  2  3  4  5  6  7  8  9
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::DivisibleColumns-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::DivisibleColumns-&gt;new (divisor_type =&gt; $str, n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new path object. &quot;divisor_type&quot; (a string) can be  <pre>    &quot;all&quot;       (the default)
    &quot;proper&quot;
    </pre> </dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd>
</dl> <h2>FORMULAS</h2> <h3>Rectangle to N Range</h3>
<p>The cumulative divisor count up to and including a given X column can be calculated from the fairly well-known sqrt formula, a sum from 1 to sqrt(X).</p>

<pre>    S = floor(sqrt(X))
                              /   i=S             \
    numdivs cumulative = 2 * |   sum  floor(X/i)   | - S^2
                              \   i=1             /
</pre>
<p>This means the N range for 0 to X can be calculated without working out all each column count up to X. In the current code if column counts have been worked out then they're used, otherwise this formula.</p> <h2>OEIS</h2>
<p>This pattern is in Sloane's Online Encyclopedia of Integer Sequences in the following forms,</p>

<p>&lt;http://oeis.org/A061017&gt; (etc)</p>

<pre>    n_start=0 (the default)
      A006218    N on Y=1 row, cumulative count of divisors
      A077597    N on X=Y diagonal, cumulative count divisors - 1
    n_start=1
      A061017    X coord, each n appears countdivisors(n) times
      A027750    Y coord, list divisors of successive k
      A056538    X/Y, divisors high to low
    divisor_type=proper (and default n_start=0)
      A027751    Y coord divisor_type=proper, divisors of successive n
                   (extra initial 1)
    divisor_type=proper, n_start=2
      A208460    X-Y, being X subtract each proper divisor
</pre>
<p>A208460 has &quot;offset&quot; 2, hence &quot;n_start=2&quot; to match that. The same with all divisors would simply insert an extra 0 for the difference at X=Y.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::CoprimeColumns</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
