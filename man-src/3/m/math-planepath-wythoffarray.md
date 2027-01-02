---
title: "Math::PlanePath::WythoffArray(3)"
name: "math-planepath-wythoffarray"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-wythoffarray/"
description: "Math::PlanePath::WythoffArray – table of Fibonacci recurrences"
---

<p>Math::PlanePath::WythoffArray -- table of Fibonacci recurrences</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::WythoffArray;
 my $path = Math::PlanePath::WythoffArray-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path is the Wythoff array by David R. Morrison</p>

<p>&quot;A Stolarsky Array of Wythoff Pairs&quot;, in Collection of Manuscripts Related to the Fibonacci Sequence, pages 134 to 136, The Fibonacci Association, 1980. &lt;http://www.math.ucsb.edu/~drm/papers/stolarsky.pdf&gt;</p>
<p>It's an array of Fibonacci recurrences which positions each N according to Zeckendorf base trailing zeros.</p>

<pre>     15  |  40   65  105  170  275  445  720 1165 1885 3050 4935
     14  |  38   62  100  162  262  424  686 1110 1796 2906 4702
     13  |  35   57   92  149  241  390  631 1021 1652 2673 4325
     12  |  33   54   87  141  228  369  597  966 1563 2529 4092
     11  |  30   49   79  128  207  335  542  877 1419 2296 3715
     10  |  27   44   71  115  186  301  487  788 1275 2063 3338
      9  |  25   41   66  107  173  280  453  733 1186 1919 3105
      8  |  22   36   58   94  152  246  398  644 1042 1686 2728
      7  |  19   31   50   81  131  212  343  555  898 1453 2351
      6  |  17   28   45   73  118  191  309  500  809 1309 2118
      5  |  14   23   37   60   97  157  254  411  665 1076 1741
      4  |  12   20   32   52   84  136  220  356  576  932 1508
      3  |   9   15   24   39   63  102  165  267  432  699 1131
      2  |   6   10   16   26   42   68  110  178  288  466  754
      1  |   4    7   11   18   29   47   76  123  199  322  521
    Y=0  |   1    2    3    5    8   13   21   34   55   89  144
         +-------------------------------------------------------
           X=0    1    2    3    4    5    6    7    8    9   10
</pre>
<p>All rows have the Fibonacci style recurrence</p>

<pre>    W(X+1) = W(X) + W(X-1)
    eg. X=4,Y=2 is N=42=16+26, sum of the two values to its left
</pre>
<p>X axis N=1,2,3,5,8,etc is the Fibonacci numbers. The row Y=1 above them N=4,7,11,18,etc is the Lucas numbers.</p>
<p>Y axis N=1,4,6,9,12,etc is the &quot;spectrum&quot; of the golden ratio, meaning its multiples rounded down to an integer.</p>

<pre>    phi = (sqrt(5)+1)/2
    spectrum(k) = floor(phi*k)
    N on Y axis = Y + spectrum(Y+1)
    Eg. Y=5  N=5+floor((5+1)*phi)=14
</pre>
<p>The recurrence in each row starts as if the row was preceded by two values Y,spectrum(Y+1) which can be thought of adding to be Y+spectrum(Y+1) on the Y axis, then Y+2*spectrum(Y+1) in the X=1 column, etc.</p>
<p>If the first two values in a row have a common factor then that factor remains in all subsequent sums. For example the Y=2 row starts with two even numbers N=6,N=10 so all N values in the row are even.</p>
<p>Every N from 1 upwards occurs precisely once in the table. The recurrence means that in each row N grows roughly as a power phi^X, the same as the Fibonacci numbers. This means they become large quite quickly.</p> <h3>Zeckendorf Base</h3>
<p>The N values are arranged according to trailing zero bits when N is represented in the Zeckendorf base. The Zeckendorf base expresses N as a sum of Fibonacci numbers, choosing at each stage the largest possible Fibonacci. For example</p>

<pre>    Fibonacci numbers F[0]=1, F[1]=2, F[2]=3, F[3]=5, etc
    45 = 34 + 8 + 3
       = F[7] + F[4] + F[2]
       = 10010100        1-bits at 7,4,2
</pre>
<p>Here F[] is indexed by bit positions starting 0 for the least signficiant (which would be <b>Fibonacci</b>(2) in the usual Fibonacci indexing).</p>
<p>The Wythoff array written in Zeckendorf base bits is</p>

<pre>      8 | 1000001 10000010 100000100 1000001000 10000010000
      7 |  101001  1010010  10100100  101001000  1010010000
      6 |  100101  1001010  10010100  100101000  1001010000
      5 |  100001  1000010  10000100  100001000  1000010000
      4 |   10101   101010   1010100   10101000   101010000
      3 |   10001   100010   1000100   10001000   100010000
      2 |    1001    10010    100100    1001000    10010000
      1 |     101     1010     10100     101000     1010000
    Y=0 |       1       10       100       1000       10000
        +---------------------------------------------------
              X=0        1         2          3           4
</pre>
<p>The X coordinate is the number of trailing zeros, or equivalently the index of the lowest Fibonacci used in the sum. For example in the X=3 column all the N's there have F[3]=5 as their lowest term.</p>
<p>The Y coordinate is formed by removing the trailing &quot;0100..00&quot;, ie. all trailing zeros plus the &quot;01&quot; above them. For example,</p>

<pre>    N = 45 = Zeck 10010100
                      ^^^^ strip low zeros and &quot;01&quot; above them
    Y = Zeck(1001) = F[3]+F[0] = 5+1 = 6
</pre>
<p>The Zeckendorf form never has consecutive &quot;11&quot; bits, because after subtracting an F[k] the remainder is smaller than the next lower F[k-1]. Numbers with no concecutive &quot;11&quot; bits are sometimes called the fibbinary numbers (see Math::NumSeq::Fibbinary).</p>
<p>Stripping low zeros is similar to what the &quot;PowerArray&quot; does with low zero digits in an ordinary base such as binary (see Math::PlanePath::PowerArray). Doing it in the Zeckendorf base is like taking out powers of the golden ratio phi=1.618.</p> <h3>Turn Sequence</h3>
<p>The path turns</p>

<pre>    straight     at N=2 and N=10
    right        N=&quot;...101&quot; in Zeckendorf base
    left         otherwise
</pre>
<p>For example at N=12 the path turns to the right, since N=13 is on the right hand side of the vector from N=11 to N=12. It's almost 180-degrees around and back, but on the right hand side.</p>

<pre>      4  | 12
      3  | 
      2  | 
      1  |       11   
    Y=0  |                13
         +--------------------
          X=0  1  2  3  4  5
</pre>
<p>This happens because N=12 is Zeckendorf &quot;10101&quot; which ends &quot;..101&quot;. For such an ending N-1 is &quot;..100&quot; and N+1 is &quot;..1000&quot;. So N+1 has more trailing zeros and hence bigger X smaller Y than N-1 has. The way the curve grows in a &quot;concave&quot; fashion means that therefore N+1 is on the right-hand side.</p>

<pre>    | N                        N ending &quot;..101&quot;
    |  
    |                          N+1 bigger X smaller Y
    |      N-1                     than N-1
    |               N+1   
    +--------------------
</pre>
<p>Cases for N ending &quot;..000&quot;, &quot;..010&quot; and &quot;..100&quot; can be worked through to see that everything else turns left (or the initial N=2 and N=10 go straight ahead).</p>
<p>On the Y axis all N values end &quot;..01&quot;, with no trailing 0s. As noted above stripping that &quot;01&quot; from N gives the Y coordinate. Those N ending &quot;..101&quot; are therefore at Y coordinates which end &quot;..1&quot;, meaning &quot;odd&quot; Y in Zeckendorf base.</p> <h3>X,Y Start</h3>
<p>Options &quot;x_start =&gt; $x&quot; and &quot;y_start =&gt; $y&quot; give a starting position for the array. For example to start at X=1,Y=1</p>

<pre>      4  |    9  15  24  39  63         x_start =&gt; 1
      3  |    6  10  16  26  42         y_start =&gt; 1
      2  |    4   7  11  18  29 
      1  |    1   2   3   5   8 
    Y=0  | 
         +----------------------
         X=0  1   2   3   4   5
</pre>
<p>This can be helpful to work in rows and columns numbered from 1 instead of from 0. Numbering from X=1,Y=1 corresponds to the array in Morrison's paper above.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for the behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::WythoffArray-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::WythoffArray-&gt;new (x_start =&gt; $x, y_start =&gt; $y)&quot;</dt> 
<dd>Create and return a new path object. The default &quot;x_start&quot; and &quot;y_start&quot; are 0.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 1 and if &quot;$n &lt; 1&quot; then the return is an empty list.</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the N point number at coordinates &quot;$x,$y&quot;. If &quot;$x&lt;0&quot; or &quot;$y&lt;0&quot; (or the &quot;x_start&quot; or &quot;y_start&quot; options) then there's no N and the return is &quot;undef&quot;. <p>N values grow rapidly with $x. Pass in a bignum type such as &quot;Math::BigInt&quot; for full precision.</p> </dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>The returned range is exact, meaning $n_lo and $n_hi are the smallest and biggest in the rectangle.</dd>
</dl> <h2>FORMULAS</h2> <h3>Rectangle to N Range</h3>
<p>Within each row increasing X is increasing N, and in each column increasing Y is increasing N. So in any rectangle the minimum N is in the lower left corner and the maximum N is in the upper right corner.</p>

<pre>    |               N max
    |     ----------+
    |    |  ^       |
    |    |  |       |
    |    |   ----&gt;  |
    |    +----------
    |   N min
    +-------------------
</pre> <h2>OEIS</h2>
<p>The Wythoff array is in Sloane's Online Encyclopedia of Integer Sequences in various forms,</p>

<p>&lt;http://oeis.org/A035614&gt; (etc)</p>

<pre>    x_start=0,y_start=0 (the defaults)
      A035614     X, column numbered from 0
      A191360     X-Y, the diagonal containing N
      A019586     Y, the row containing N
      A083398     max diagonal X+Y+1 for points 1 to N
    x_start=1,y_start=1
      A035612     X, column numbered from 1
      A003603     Y, vertical para-budding sequence
      A143299     Zeckendorf bit count in row Y
      A185735     left-justified row addition
      A186007     row subtraction
      A173028     row multiples
      A173027     row of n * Fibonacci numbers
      A220249     row of n * Lucas numbers
    A003622     N on Y axis, odd Zeckendorfs &quot;..1&quot;
    A020941     N on X=Y diagonal
    A139764     N dropped down to X axis, ie. N value on the X axis,
                  being lowest Fibonacci used in the Zeckendorf form
    A000045     N on X axis, Fibonacci numbers skipping initial 0,1
    A000204     N on Y=1 row, Lucas numbers skipping initial 1,3
    A001950     N+1 of N on Y axis, anti-spectrum of phi
    A022342     N not on Y axis, even Zeckendorfs &quot;..0&quot;
    A000201     N+1 of N not on Y axis, spectrum of phi
    A003849     bool 1,0 if N on Y axis or not, being the Fibonacci word
    A035336     N in second column
    A160997     total N along anti-diagonals X+Y=k
    A188436     turn 1=right,0=left or straight, skip initial five 0s
    A134860     N positions of right turns, Zeckendorf &quot;..101&quot;
    A003622     Y coordinate of right turns, Zeckendorf &quot;..1&quot;
    A114579     permutation N at transpose Y,X
    A083412     permutation N by Diagonals from Y axis downwards
    A035513     permutation N by Diagonals from X axis upwards
    A064274       inverse permutation
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::PowerArray, Math::PlanePath::FibonacciWordFractal</p>
<p>Math::NumSeq::Fibbinary, Math::NumSeq::Fibonacci, Math::NumSeq::LucasNumbers, Math::Fibonacci, Math::Fibonacci::Phi</p>
<p>Ron Knott, &quot;Generalising the Fibonacci Series&quot;, &lt;http://www.maths.surrey.ac.uk/hosted-sites/R.Knott/Fibonacci/fibGen.html#wythoff&gt;</p>
<p>OEIS Classic Sequences, &quot;The Wythoff Array and The Para-Fibonacci Sequence&quot;, &lt;http://oeis.org/classic.html&gt;</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
