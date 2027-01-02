---
title: "Math::PlanePath::CellularRule(3)"
name: "math-planepath-cellularrule"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-cellularrule/"
description: "Math::PlanePath::CellularRule – cellular automaton points of binary rule"
---

<p>Math::PlanePath::CellularRule -- cellular automaton points of binary rule</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::CellularRule;
 my $path = Math::PlanePath::CellularRule-&gt;new (rule =&gt; 30);
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This is the patterns of Stephen Wolfram's bit-rule cellular automatons</p>

<p>&lt;http://mathworld.wolfram.com/ElementaryCellularAutomaton.html&gt;</p>
<p>Points are numbered left to right in rows so for example</p>

<pre>    rule =&gt; 30
    51 52    53 54 55 56    57 58       59          60 61 62       9
       44 45       46          47 48 49                50          8
          32 33    34 35 36 37       38 39 40 41 42 43             7
             27 28       29             30       31                6
                18 19    20 21 22 23    24 25 26                   5
                   14 15       16          17                      4
                       8  9    10 11 12 13                         3
                          5  6        7                            2
                             2  3  4                               1
                                1                              &lt;- Y=0
    -9 -8 -7 -6 -5 -4 -3 -2 -1 X=0 1  2  3  4  5  6  7  8  9
</pre>
<p>The automaton starts from a single point N=1 at the origin and grows into the rows above. The &quot;rule&quot; parameter controls how the 3 cells below and diagonally below produce a new cell,</p>

<pre>             +-----+
             | new |              next row, Y+1
             +-----+
            ^   ^   ^
          /     |     \
         /      |      \
    +-----+  +-----+  +-----+
    |  A  |  |  B  |  |  C  |     row Y
    +-----+  +-----+  +-----+
</pre>
<p>There's 8 combinations of ABC being each 0 or 1. Each such combination can become 0 or 1 in the &quot;new&quot; cell. Those 0 or 1 for &quot;new&quot; is encoded as 8 bits to make a rule number 0 to 255,</p>

<pre>    ABC cells below     new cell bit from rule
           1,1,1   -&gt;   bit7
           1,1,0   -&gt;   bit6
           1,0,1   -&gt;   bit5
           ...
           0,0,1   -&gt;   bit1
           0,0,0   -&gt;   bit0
</pre>
<p>When cells 0,0,0 become 1, ie. &quot;rule&quot; bit0 is 1 (an odd number), the &quot;off&quot; cells either side of the initial N=1 become all &quot;on&quot; infinitely to the sides. Or if rule bit7 for 1,1,1 is a 0 (ie. rule &lt; 128) then they turn on and off alternately in odd and even rows. In both cases only the pyramid portion part -Y&lt;=X&lt;=Y is considered for the N points but the infinite cells to the sides are included in the calculation.</p>
<p>The full set of patterns can be seen at the MathWorld page above, or can be printed with the <i>examples/cellular-rules.pl</i> here. The patterns range from simple to complex. For some, the N=1 cell doesn't grow at all such as rule 0 or rule 8. Some grow to mere straight lines such as rule 2 or rule 5. Others make columns or patterns with &quot;quadratic&quot; style stepping of 1 or 2 rows, or self-similar replications such as the Sierpinski triangle of rule 18 and 60. Some rules have complicated non-repeating patterns when there's feedback across from one half to the other, such as rule 30.</p>
<p>For some rules there's specific PlanePath code which this class dispatches to, such as &quot;CellularRule54&quot;, &quot;CellularRule57&quot;, &quot;CellularRule190&quot; or &quot;SierpinskiTriangle&quot; (with &quot;n_start=1&quot;).</p>
<p>For rules without specific code, the current implementation is not particularly efficient as it builds and holds onto the bit pattern for all rows through to the highest N or X,Y used. There's no doubt better ways to iterate an automaton, but this module offers the patterns in PlanePath style.</p> <h3>N Start</h3>
<p>The default is to number points starting N=1 as shown above. An optional &quot;n_start&quot; can give a different start, in the same pattern. For example to start at 0,</p>

<pre>    n_start =&gt; 0, rule =&gt; 62
    18 19    20 21    22    23 24 25          5
       13 14    15 16          17             4
           7  8     9 10 11 12                3
              4  5        6                   2
                 1  2  3                      1
                    0                     &lt;- Y=0
    -5 -4 -3 -2 -1 X=0 1  2  3  4  5
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::CellularRule-&gt;new (rule =&gt; 123)&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::CellularRule-&gt;new (rule =&gt; 123, n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new path object. &quot;rule&quot; should be an integer 0 to 255. A &quot;rule&quot; should be given always. There is a default, but it's secret and likely to change. <p>If there's specific PlanePath code implementing the pattern then the returned object is from that class and generally is not &quot;isa('Math::PlanePath::CellularRule')&quot;.</p> </dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. $x and $y are each rounded to the nearest integer, which has the effect of treating each cell as a square of side 1. If &quot;$x,$y&quot; is outside the pyramid or on a skipped cell the return is &quot;undef&quot;.</dd>
</dl> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path can be found in the OEIS index</p>

<p>&lt;http://oeis.org/wiki/Index_to_OEIS:_Section_Ce#cell&gt;</p>
<p>and in addition the following</p>

<p>&lt;http://oeis.org/A061579&gt; (etc)</p>

<pre>    rule=50,58,114,122,178,186,242,250, 179
      (solid every second cell)
      A061579     permutation N at -X,Y (mirror horizontal)
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::CellularRule54, Math::PlanePath::CellularRule57, Math::PlanePath::CellularRule190, Math::PlanePath::SierpinskiTriangle, Math::PlanePath::PyramidRows</p>
<p>Cellular::Automata::Wolfram</p>
<p>&lt;http://mathworld.wolfram.com/ElementaryCellularAutomaton.html&gt;</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
