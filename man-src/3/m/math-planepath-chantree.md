---
title: "Math::PlanePath::ChanTree(3)"
name: "math-planepath-chantree"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-chantree/"
description: "Math::PlanePath::ChanTree – tree of rationals"
---

<p>Math::PlanePath::ChanTree -- tree of rationals</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::ChanTree;
 my $path = Math::PlanePath::ChanTree-&gt;new (k =&gt; 3, reduced =&gt; 0);
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path enumerates rationals X/Y in a tree as per</p>

<p>Song Heng Chan, &quot;Analogs of the Stern Sequence&quot;, Integers 2011, &lt;http://www.integers-ejcnt.org/l26/l26.pdf&gt;</p>
<p>The default k=3 visits X,Y with one odd, one even, and perhaps a common factor 3^m.</p>

<pre>     14 |    728              20                              12
     13 |         53      11      77      27
     12 |    242              14              18
     11 |
     10 |     80
      9 |         17      23       9                      15
      8 |     26                                              78
      7 |
      6 |      8                              24              28
      5 |          5       3                              19
      4 |      2               6              10              22
      3 |
      2 |      0               4              16              52
      1 |          1       7      25      79     241     727
    Y=0 |
        +--------------------------------------------------------
         X=0   1   2   3   4   5   6   7   8   9  10  11  12  13
</pre>
<p>There are 2 tree roots (so technically it's a &quot;forest&quot;) and each node has 3 children. The points are numbered by rows starting from N=0. This numbering corresponds to powers in a polynomial product generating function.</p>

<pre>    N=0 to 1               1/2                    2/1
                         /  |  \                /  |  \
    N=2 to 7          1/4  4/5   5/2         2/5  5/4  4/1
                     / | \  ...   ...      ...   ...  / | \
    N=8 to 25     1/6 6/9 9/4  ...            ...  5/9 9/6 6/1
    N=26 ...
</pre>
<p>The children of each node are</p>

<pre>                    X/Y
       ------------/ | \-----------
      |              |             |
    X/(2X+Y)   (2X+Y)/(X+2Y)   (X+2Y)/Y
</pre>
<p>Which as X,Y coordinates means vertical, 45-degree diagonal, and horizontal.</p>

<pre>    X,Y+2X      X+(X+Y),Y+(X+Y)
      |       /
      |     /
      |   /
      | /
     X,Y------- X+2Y,Y
</pre>
<p>The slowest growth is on the far left of the tree 1/2, 1/4, 1/6, 1/8, etc advancing by just 2 at each level. Similarly on the far right 2/1, 4/1, 6/1, etc. This means that to cover such an X or Y requires a power-of-3, N=3^(max(X,Y)/2).</p> <h3>GCD</h3>
<p>Chan shows that these top nodes and children visit all rationals X/Y with X,Y one odd, one even. But the X,Y are not in least terms, they may have a power-of-3 common factor GCD(X,Y)=3^m for some m.</p>
<p>The GCD is unchanged in the first and third children. The middle child GCD might gain an extra factor 3. This means the power is at most the number of middle legs taken, which is the count of ternary 1-digits of its position across the row.</p>

<pre>    GCD(X,Y) = 3^m
    m &lt;= count ternary 1-digits of N+1, excluding high digit
</pre>
<p>As per &quot;N Start&quot; below, N+1 in ternary has high digit 1 or 2 which indicates the tree root. Ignoring that high digit gives an offset into the row of that tree and the digits are 0,1,2 for left,middle,right.</p>
<p>For example the first GCD is at N=9 with X=6,Y=9 common factor GCD=3. N+1=10=&quot;101&quot; ternary, which without the high digit is &quot;01&quot; which has a single &quot;1&quot; so GCD &lt;= 3^1. The mirror image of this point is X=9,Y=6 at N=24 and there N+1=24+1=25=&quot;221&quot; ternary which without the high digit is &quot;21&quot; with a single 1-digit likewise.</p>
<p>For various points the power m is equal to the count of 1-digits.</p> <h3>k Parameter</h3>
<p>Parameter &quot;k =&gt; $integer&quot; controls the number of children and top nodes. There are k-1 top nodes and each node has k children. The top nodes are</p>

<pre>    k odd, k-1 many tops, with h=ceil(k/2)
    1/2  2/3  3/4  ... (h-1)/h       h/(h-1) ...  4/3  3/2  2/1
    k even, k-1 many tops, with h=k/2
    1/2  2/3  3/4  ... (h-1)/h  h/h  h/(h-1) ...  4/3  3/2  2/1
</pre>
<p>Notice the list for k odd or k even is the same except that for k even there's an extra middle term h/h. The first few tops are as follows. The list in each row is spread to show how successive bigger h adds terms in the middle.</p>

<pre>     k                 X/Y top nodes
    ---    ---------------------------------
    k=2                   1/1
    k=3              1/2       2/1
    k=4              1/2  2/2  2/1
    k=5         1/2  2/3       3/2  2/1
    k=6         1/2  2/3  3/3  3/2  2/1
    k=7    1/2  2/3  3/4       4/3  3/2  2/1
    k=8    1/2  2/3  3/4  4/4  4/3  3/2  2/1
</pre>
<p>As X,Y coordinates these tops are a run up along X=Y-1 and back down along X=Y+1, with a middle X=Y point if k even. For example,</p>

<pre>      7 |                         5         k=13 top nodes N=0 to N=11
      6 |                     4       6        total 12 top nodes
      5 |                 3       7
      4 |             2       8
      3 |         1       9
      2 |     0      10
      1 |        11
    Y=0 |
        +------------------------------
        X=0   1   2   3   4   5   6   7
                                            k=14 top nodes N=0 to N=12
      7 |                         5   6        total 13 top nodes
      6 |                     4       7
      5 |                 3       8         N=6 is the 7/7 middle term
      4 |             2       9
      3 |         1      10
      2 |     0      11
      1 |        12
    Y=0 |
        +------------------------------
        X=0   1   2   3   4   5   6   7
</pre>
<p>Each node has k children. The formulas for the children can be seen from sample cases k=5 and k=6. A node X/Y descends to</p>

<pre>    k=5                     k=6
    1X+0Y / 2X+1Y           1X+0Y / 2X+1Y
    2X+1Y / 3X+2Y           2X+1Y / 3X+2Y
    3X+2Y / 2X+3Y           3X+2Y / 3X+3Y
    2X+3Y / 1X+2Y           3X+3Y / 2X+3Y
    1X+2Y / 0X+1Y           2X+3Y / 1X+2Y
                            1X+2Y / 0X+1Y
</pre>
<p>The coefficients of X and Y run up to h=ceil(k/2) starting from either 0, 1 or 2 and ending 2, 1 or 0. When k is even there's two h coeffs in the middle. When k is odd there's just one. The resulting tree for example with k=4 is</p>

<pre>    k=4
          1/2              2/2               2/1
       /       \        /        \        /       \
    1/4 4/6 6/5 5/2  2/6 6/8 8/6 6/2   2/5 5/6 6/4 4/1
</pre>
<p>Chan shows that this combination of top nodes and children visits</p>

<pre>    if k odd:    rationals X/Y with X,Y one odd, one even
                  possible GCD(X,Y)=k^m for some integer m
    if k even:   all rationals X/Y
                  possible GCD(X,Y) a divisor of (k/2)^m
</pre>
<p>When k odd, GCD(X,Y) is a power of k, so for example as described above k=3 gives GCD=3^m. When k even GCD(X,Y) is a divisor of (k/2)^m but not necessarily a full such power. For example with k=12 the first such non-power GCD is at N=17 where X=16,Y=18 has GCD(16,18)=2 which is only a divisor of k/2=6, not a power of 6.</p> <h3>N Start</h3>
<p>The &quot;n_start =&gt; $n&quot; option can select a different initial N. The tree structure is unchanged, just the numbering shifted. As noted above the default Nstart=0 corresponds to powers in a generating function.</p>
<p>&quot;n_start=&gt;1&quot; makes the numbering correspond to digits of N written in base-k. For example k=10 corresponds to N written in decimal,</p>

<pre>    N=1 to 9                1/2    ...  ...    2/1
    N=10 to 99          1/4 4/7  ...      ...  7/4 4/1
    N=100 to 999    1/6 6/11   ...          ...   11/6 6/1
</pre>
<p>In general &quot;n_start=&gt;1&quot; makes the tree</p>

<pre>    N written in base-k digits
     depth = numdigits(N)-1
     NdepthStart = k^depth
                 = 100..000 base-k, high 1 in high digit position of N
     N-NdepthStart = position across whole row of all top trees
</pre>
<p>And the high digit of N selects which top-level tree the given N is under, so</p>

<pre>    N written in base-k digits
     top tree = high digit of N
                (1 to k, selecting the k-1 many top nodes)
     Nrem = digits of N after the highest
          = position across row within the high-digit tree
     depth = numdigits(Nrem)       # top node depth=0
           = numdigits(N)-1
</pre> <h3>Diatomic Sequence</h3>
<p>Chan shows that each denominator Y becomes the numerator X in the next point. The last Y of a row becomes the first X of the next row. This is a generalization of Stern's diatomic sequence and of the Calkin-Wilf tree of rationals. (See Math::NumSeq::SternDiatomic and &quot;Calkin-Wilf Tree&quot; in Math::PlanePath::RationalsTree.)</p>
<p>The case k=2 is precisely the Calkin-Wilf tree. There's just one top node 1/1, being the even k &quot;middle&quot; form h/h with h=k/2=1 as described above. Then there's two children of each node (the &quot;middle&quot; pair of the even k case),</p>

<pre>    k=2, Calkin-Wilf tree
                     X/Y
                   /     \
    (1X+0Y)/(1X+1Y)       (1X+1Y)/(0X+1Y)
       = X/(X+Y)             = (X+Y)/Y
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::ChanTree-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::ChanTree-&gt;new (k =&gt; $k, n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new path object. The defaults are k=3 and n_start=0.</dd> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return the first N in the path. This is 0 by default, otherwise the &quot;n_start&quot; parameter.</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. If there's nothing at &quot;$x,$y&quot; then return &quot;undef&quot;.</dd>
</dl> <h3>Tree Methods</h3>
<p>Each point has k children, so the path is a complete k-ary tree.</p>
<dl> 
<dt>&quot;@n_children = $path-&gt;tree_n_children($n)&quot;</dt> 
<dd>Return the children of $n, or an empty list if &quot;$n &lt; n_start()&quot;, ie. before the start of the path.</dd> 
<dt>&quot;$num = $path-&gt;tree_n_num_children($n)&quot;</dt> 
<dd>Return k, since every node has k children. Or return &quot;undef&quot; if &quot;$n &lt; n_start()&quot;, ie. before the start of the path.</dd> 
<dt>&quot;$n_parent = $path-&gt;tree_n_parent($n)&quot;</dt> 
<dd>Return the parent node of $n, or &quot;undef&quot; if $n has no parent either because it's a top node or before &quot;n_start()&quot;.</dd> 
<dt>&quot;$n_root = $path-&gt;tree_n_root ($n)&quot;</dt> 
<dd>Return the N which is root node of $n.</dd> 
<dt>&quot;$depth = $path-&gt;tree_n_to_depth($n)&quot;</dt> 
<dd>Return the depth of node $n, or &quot;undef&quot; if there's no point $n. The tree tops are depth=0, then their children depth=1, etc.</dd> 
<dt>&quot;$n = $path-&gt;tree_depth_to_n($depth)&quot;</dt> 
 
<dt>&quot;$n = $path-&gt;tree_depth_to_n_end($depth)&quot;</dt> 
<dd>Return the first or last N at tree level $depth in the path. The top of the tree is depth=0.</dd>
</dl> <h3>Tree Descriptive Methods</h3>
<dl> 
<dt>&quot;$num = $path-&gt;tree_num_roots ()&quot;</dt> 
<dd>Return the number of root nodes in $path, which is k-1. For example the default k=3 return 2 as there are two root nodes.</dd> 
<dt>&quot;@n_list = $path-&gt;tree_root_n_list ()&quot;</dt> 
<dd>Return a list of the N values which are the root nodes of $path. This is &quot;n_start()&quot; through &quot;n_start()+k-2&quot; inclusive, being the first k-1 many points. For example in the default k=2 and Nstart=0 the return is two values &quot;(0,1)&quot;.</dd> 
<dt>&quot;$num = $path-&gt;tree_num_children_minimum()&quot;</dt> 
 
<dt>&quot;$num = $path-&gt;tree_num_children_maximum()&quot;</dt> 
<dd>Return k since every node has k many children, making that both the minimum and maximum.</dd> 
<dt>&quot;$bool = $path-&gt;tree_any_leaf()&quot;</dt> 
<dd>Return false, since there are no leaf nodes in the tree.</dd>
</dl> <h2>FORMULAS</h2> <h3>N Children</h3>
<p>For the default k=3 the children are</p>

<pre>    3N+2, 3N+3, 3N+4        n_start=0
</pre>
<p>If &quot;n_start=&gt;1&quot; then instead</p>

<pre>    3N, 3N+1, 3N+2                  n_start=1
</pre>
<p>For this &quot;n_start=1&quot; the children are found by appending an extra ternary digit, or base-k digit for arbitrary k.</p>

<pre>    k*N, k*N+1, ... , k*N+(k-1)     n_start=1
</pre>
<p>In general for k and Nstart the children are</p>

<pre>    kN - (k-1)*(Nstart-1)  + 0
      ...
    kN - (k-1)*(Nstart-1)  + k-1
</pre> <h3>N Parent</h3>
<p>The parent node reverses the children calculation above. The simplest case is &quot;n_start=1&quot; where it's a division to remove the lowest base-k digit</p>

<pre>    parent = floor(N/k)       when n_start=1
</pre>
<p>For other &quot;n_start&quot; adjust before and after to an &quot;n_start=1&quot; basis,</p>

<pre>    parent = floor((N-(Nstart-1)) / k) + Nstart-1
</pre>
<p>For example in the default k=0 Nstart=1 the parent of N=3 is floor((3-(1-1))/3)=1.</p>
<p>The post-adjustment can be worked into the formula with (k-1)*(Nstart-1) similar to the children above,</p>

<pre>    parent = floor((N + (k-1)*(Nstart-1)) / k)
</pre>
<p>But the first style is more convenient to compare to see that N is past the top nodes and therefore has a parent.</p>

<pre>    N-(Nstart-1) &gt;= k      to check N is past top-nodes
</pre> <h3>N Root</h3>
<p>As described under &quot;N Start&quot; above, if Nstart=1 then the tree root is simply the most significant base-k digit of N. For other Nstart an adjustment is made to N=1 style and back again.</p>

<pre>    adjust = Nstart-1
    Nroot(N) = high_base_k_digit(N-adjust) + adjust
</pre> <h3>N to Depth</h3>
<p>The structure of the tree means</p>

<pre>    depth = floor(logk(N+1))    for n_start=0
</pre>
<p>For example if k=3 then all of N=8 through N=25 inclusive have depth=floor(log3(N+1))=2. With an &quot;n_start&quot; it becomes</p>

<pre>    depth = floor(logk(N-(Nstart-1)))
</pre>
<p>&quot;n_start=1&quot; is the simplest case, being the length of N written in base-k digits.</p>

<pre>    depth = floor(logk(N))     for n_start=1
</pre> <h2>OEIS</h2>
<p>This tree is in Sloane's Online Encyclopedia of Integer Sequences as</p>

<p>&lt;http://oeis.org/A191379&gt; (etc)</p>

<pre>    k=3, n_start=0  (the defaults)
      A191379   X coordinate, and Y=X(N+n)
</pre>
<p>As noted above k=2 is the Calkin-Wilf tree. See &quot;OEIS&quot; in Math::PlanePath::RationalsTree for &quot;CW&quot; related sequences.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::RationalsTree, Math::PlanePath::PythagoreanTree</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
