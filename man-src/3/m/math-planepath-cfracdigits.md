---
title: "Math::PlanePath::CfracDigits(3)"
name: "math-planepath-cfracdigits"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-cfracdigits/"
description: "Math::PlanePath::CfracDigits – continued fraction terms encoded by digits"
---

<p>Math::PlanePath::CfracDigits -- continued fraction terms encoded by digits</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::CfracDigits;
 my $path = Math::PlanePath::CfracDigits-&gt;new (tree_type =&gt; 'Kepler');
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path enumerates reduced fractions 0 &lt; X/Y &lt; 1 with X,Y no common factor using a method by Jeffrey Shallit encoding continued fraction terms in digit strings, as per</p>

<p>Jeffrey Shallit, &quot;Number Theory and Formal Languages&quot;, part 3, &lt;https://cs.uwaterloo.ca/~shallit/Papers/ntfl.ps&gt;</p>
<p>Fractions up to a given denominator are covered by roughly N=den^2.28. This is a much smaller N range than the run-length encoding in &quot;RationalsTree&quot; and &quot;FractionsTree&quot; (but is more than &quot;GcdRationals&quot;).</p>

<pre>    15  |    25  27      91          61 115         307     105 104
    14  |    23      48      65             119     111     103
    13  |    22  24  46  29  66  59 113 120 101 109  99  98
    12  |    17              60     114              97
    11  |    16  18  30  64  58 112 118 102  96  95
    10  |    14      28             100      94
     9  |    13  15      20  38      36  35
     8  |     8      21      39      34
     7  |     7   9  19  37  33  32
     6  |     5              31
     5  |     4   6  12  11
     4  |     2      10
     3  |     1   3
     2  |     0
     1  |
    Y=0 |
         ----------------------------------------------------------
        X=0   1   2   3   4   5   6   7   8   9  10  11  12  13  14
</pre>
<p>A fraction 0 &lt; X/Y &lt; 1 has a finite continued fraction of the form</p>

<pre>                      1
    X/Y = 0 + ---------------------
                            1
              q[1] + -----------------
                                  1
                     q[2] + ------------
                         ....
                                      1
                            q[k-1] + ----
                                     q[k]
    where each  q[i] &gt;= 1
    except last q[k] &gt;= 2
</pre>
<p>The terms are collected up as a sequence of integers &gt;=0 by subtracting 1 from each and 2 from the last.</p>

<pre>    # each &gt;= 0
    q[1]-1,  q[2]-1, ..., q[k-2]-1, q[k-1]-1, q[k]-2
</pre>
<p>These integers are written in base-2 using digits 1,2. A digit 3 is written between each term as a separator.</p>

<pre>    base2(q[1]-1), 3, base2(q[2]-1), 3, ..., 3, base2(q[k]-2)
</pre>
<p>If a term q[i]-1 is zero then its base-2 form is empty and there's adjacent 3s in that case. If the high q[1]-1 is zero then a bare high 3, and if the last q[k]-2 is zero then a bare final 3. If there's just a single term q[1] and q[1]-2=0 then the string is completely empty. This occurs for X/Y=1/2.</p>
<p>The resulting string of 1s,2s,3s is reckoned as a base-3 value with digits 1,2,3 and the result is N. All possible strings of 1s,2s,3s occur (including the empty string) and so all integers N&gt;=0 correspond one-to-one with an X/Y fraction with no common factor.</p>
<p>Digits 1,2 in base-2 means writing an integer in the form</p>

<pre>    d[k]*2^k + d[k-1]*2^(k-1) + ... + d[2]*2^2 + d[1]*2 + d[0]
    where each digit d[i]=1 or 2
</pre>
<p>Similarly digits 1,2,3 in base-3 which is used for N,</p>

<pre>    d[k]*3^k + d[k-1]*3^(k-1) + ... + d[2]*3^2 + d[1]*3 + d[0]
    where each digit d[i]=1, 2 or 3
</pre>
<p>This is not the same as the conventional binary and ternary radix representations by digits 0,1 or 0,1,2 (ie. 0 to radix-1). The effect of digits 1 to R is to change any 0 digit to instead R and decrement the value above that position to compensate.</p> <h3>Axis Values</h3>
<p>N=0,1,2,4,5,7,etc in the X=1 column is integers with no digit 0s in ternary. N=0 is considered no digits at all and so no digit 0. These points are fractions 1/Y which are a single term q[1]=Y-1 and hence no &quot;3&quot; separators, only a run of digits 1,2. These N values are also those which are the same when written in digits 0,1,2 as when written in digits 1,2,3, since there's no 0s or 3s.</p>
<p>N=0,3,10,11,31,etc along the diagonal Y=X+1 are integers which are ternary &quot;10www...&quot; where the w's are digits 1 or 2, so no digit 0s except the initial &quot;10&quot;. These points Y=X+1 points are X/(X+1) with continued fraction</p>

<pre>                     1
    X/(X+1) =  0 + -------
                        1
                   1 + ---
                        X
</pre>
<p>so q0=1 and q1=X, giving N=&quot;3,X-1&quot; in digits 1,2,3, which is N=&quot;1,0,X-1&quot; in normal ternary. For example N=34 is ternary &quot;1021&quot; which is leading &quot;10&quot; and then X-1=7 ternary &quot;21&quot;.</p> <h3>Radix</h3>
<p>The optional &quot;radix&quot; parameter can select another base for the continued fraction terms, and corresponding radix+1 for the resulting N. The default is radix=2 as described above. Any integer radix&gt;=1 can be selected. For example,</p>

<pre>    radix =&gt; 5
    11  |    10   30  114  469   75  255 1549 1374  240  225
    10  |     9       109                1369       224
     9  |     8   24        74  254       234  223
     8  |     7        78       258        41
     7  |     5   18   73  253  228   40
     6  |     4                  39
     5  |     3   12   42   38
     4  |     2        37
     3  |     1    6
     2  |     0
     1  |
    Y=0 |
         ----------------------------------------------------
        X=0   1    2    3    4    5    6    7    8    9   10
</pre>
<p>The X=1 column is integers with no digit 0 in base radix+1, so in radix=5 means no 0 digit in base-6.</p> <h3>Radix 1</h3>
<p>The radix=1 case encodes continued fraction terms using only digit 1, which means runs of q many &quot;1&quot;s to add up to q, and then digit &quot;2&quot; as separator.</p>

<pre>    N =  11111 2 1111 2 ... 2 1111 2 11111     base2 digits 1,2
         \---/   \--/         \--/   \---/
         q[1]-1  q[2]-1     q[k-1]-1 q[k]-2
</pre>
<p>which becomes in plain binary</p>

<pre>    N = 100000  10000   ...  10000  011111     base2 digits 0,1
        \----/  \---/        \---/  \----/
         q[1]    q[2]       q[k-1]  q[k]-1
</pre>
<p>Each &quot;2&quot; becomes &quot;0&quot; in plain binary and carry +1 into the run of 1s above it. That carry propagates through those 1s, turning them into 0s, and stops at the &quot;0&quot; above them (which had been a &quot;2&quot;). The low run of 1s from q[k]-2 has no &quot;2&quot; below it and is therefore unchanged.</p>

<pre>    radix =&gt; 1
    11  |   511  32  18  21  39  55  29  26  48 767
    10  |   255      17              25     383
     9  |   127  16      19  27      24 191
     8  |    63      10      14      95
     7  |    31   8   9  13  12  47
     6  |    15              23
     5  |     7   4   6  11
     4  |     3       5
     3  |     1   2
     2  |     0
     1  |
    Y=0 |
         -------------------------------------------
        X=0   1   2   3   4   5   6   7   8   9  10
</pre>
<p>The result is similar to &quot;HCS Continued Fraction&quot; in Math::PlanePath::RationalsTree. But the lowest run is &quot;0111&quot; here, instead of &quot;1000&quot; as it is in the HCS. So N-1 here, and a flip (Y-X)/X to map from X/Y&lt;1 here to instead all rationals for the HCS tree. For example</p>

<pre>    CfracDigits radix=1       RationalsTree tree_type=HCS
    X/Y = 5/6                 (Y-X)/X = 1/5
    is at                     is at
    N = 23 = 0b10111          N = 24 = 0b11000
                ^^^^                      ^^^^
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::CfracDigits-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::CfracDigits-&gt;new (radix =&gt; $radix)&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return 0, the first N in the path.</dd>
</dl> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A032924&gt; (etc)</p>

<pre>    radix=1
      A071766    X coordinate (numerator), except extra initial 1
    radix=2 (the default)
      A032924    N in X=1 column, ternary no digit 0 (but lacking N=0)
    radix=3
      A023705    N in X=1 column, base-4 no digit 0 (but lacking N=0)
    radix=4
      A023721    N in X=1 column, base-5 no digit 0 (but lacking N=0)
    radix=10
      A052382    N in X=1 column, decimal no digit 0 (but lacking N=0)
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::FractionsTree, Math::PlanePath::CoprimeColumns</p>
<p>Math::PlanePath::RationalsTree, Math::PlanePath::GcdRationals, Math::PlanePath::DiagonalRationals</p>
<p>Math::ContinuedFraction</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
