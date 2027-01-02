---
title: "Math::PlanePath::FractionsTree(3)"
name: "math-planepath-fractionstree"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-fractionstree/"
description: "Math::PlanePath::FractionsTree – fractions by tree"
---

<p>Math::PlanePath::FractionsTree -- fractions by tree</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::FractionsTree;
 my $path = Math::PlanePath::FractionsTree-&gt;new (tree_type =&gt; 'Kepler');
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path enumerates fractions X/Y in the range 0 &lt; X/Y &lt; 1 and in reduced form, ie. X and Y having no common factor, using a method by Johannes Kepler.</p>
<p>Fractions are traversed by rows of a binary tree which effectively represents a coprime pair X,Y by subtraction steps of a subtraction-only form of Euclid's greatest common divisor algorithm which would prove X,Y coprime. The steps left or right are encoded/decoded as an N value.</p> <h3>Kepler Tree</h3>
<p>The default and only tree currently is by Kepler.</p>

<p>Johannes Kepler, &quot;Harmonices Mundi&quot;, Book III. Excerpt of translation by Aiton, Duncan and Field at &lt;http://ndirty.cute.fi/~karttu/Kepler/a086592.htm&gt;</p>
<p>In principle similar bit reversal etc variations as in &quot;RationalsTree&quot; would be possible.</p>

<pre>    N=1                             1/2
                              ------   ------
    N=2 to N=3             1/3               2/3
                          /    \            /   \
    N=4 to N=7         1/4      3/4      2/5      3/5
                       | |      | |      | |      | |
    N=8 to N=15     1/5  4/5  3/7 4/7  2/7 5/7  3/8 5/8
</pre>
<p>A node descends as</p>

<pre>          X/Y
        /     \
    X/(X+Y)  Y/(X+Y)
</pre>
<p>Kepler described the tree as starting at 1, ie. 1/1, which descends to two identical 1/2 and 1/2. For the code here a single copy starting from 1/2 is used.</p>
<p>Plotting the N values by X,Y is as follows. Since it's only fractions X/Y&lt;1, ie. X&lt;Y, all points are above the X=Y diagonal. The unused X,Y positions are where X and Y have a common factor. For example X=2,Y=6 have common factor 2 so is never reached.</p>

<pre>    12  |    1024                  26        27                1025
    11  |     512   48   28   22   34   35   23   29   49  513     
    10  |     256        20                  21       257          
     9  |     128   24        18   19        25  129               
     8  |      64        14        15        65                    
     7  |      32   12   10   11   13   33                         
     6  |      16                  17                              
     5  |       8    6    7    9                                   
     4  |       4         5                                        
     3  |       2    3                                             
     2  |       1                                                  
     1  |
    Y=0 |   
         ----------------------------------------------------------
          X=0   1    2    3    4    5    6    7    8    9   10   11
</pre>
<p>The X=1 vertical is the fractions 1/Y at the left end of each tree row, which is</p>

<pre>    Nstart=2^level
</pre>
<p>The diagonal X=Y-1, fraction K/(K+1), is the second in each row, at N=Nstart+1. That's the maximum X/Y in each level.</p>
<p>The N values in the upper octant, ie. above the line Y=2*X, are even and those below that line are odd. This arises since X&lt;Y so the left leg X/(X+Y) &lt; 1/2 and the right leg Y/(X+Y) &gt; 1/2. The left is an even N and the right an odd N.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::FractionsTree-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return 1, the first N in the path.</dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>Return a range of N values which occur in a rectangle with corners at $x1,$y1 and $x2,$y2. The range is inclusive. <p>For reference, $n_hi can be quite large because within each row there's only one new 1/Y fraction. So if X=1 is included then roughly &quot;$n_hi = 2**max(x,y)&quot;.</p> </dd>
</dl> <h3>Tree Methods</h3>
<p>Each point has 2 children, so the path is a complete binary tree.</p>
<dl> 
<dt>&quot;@n_children = $path-&gt;tree_n_children($n)&quot;</dt> 
<dd>Return the two children of $n, or an empty list if &quot;$n &lt; 1&quot; (before the start of the path). <p>This is simply &quot;2*$n, 2*$n+1&quot;. The children are $n with an extra bit appended, either a 0-bit or a 1-bit.</p> </dd> 
<dt>&quot;$num = $path-&gt;tree_n_num_children($n)&quot;</dt> 
<dd>Return 2, since every node has two children, or return &quot;undef&quot; if &quot;$n&lt;1&quot; (before the start of the path).</dd> 
<dt>&quot;$n_parent = $path-&gt;tree_n_parent($n)&quot;</dt> 
<dd>Return the parent node of $n, or &quot;undef&quot; if &quot;$n &lt;= 1&quot; (the top of the tree). <p>This is simply &quot;floor($n/2)&quot;, stripping the least significant bit from $n (undoing what &quot;tree_n_children()&quot; appends).</p> </dd> 
<dt>&quot;$depth = $path-&gt;tree_n_to_depth($n)&quot;</dt> 
<dd>Return the depth of node $n, or &quot;undef&quot; if there's no point $n. The top of the tree at N=1 is depth=0, then its children depth=1, etc. <p>The structure of the tree with 2 nodes per point means the depth is simply floor(log2(N)), so for example N=4 through N=7 are all depth=2.</p> </dd>
</dl> <h3>Tree Descriptive Methods</h3>
<dl> 
<dt>&quot;$num = $path-&gt;tree_num_children_minimum()&quot;</dt> 
 
<dt>&quot;$num = $path-&gt;tree_num_children_maximum()&quot;</dt> 
<dd>Return 2 since every node has 2 children, making that both the minimum and maximum.</dd> 
<dt>&quot;$bool = $path-&gt;tree_any_leaf()&quot;</dt> 
<dd>Return false, since there are no leaf nodes in the tree.</dd>
</dl> <h2>OEIS</h2>
<p>The trees are in Sloane's Online Encyclopedia of Integer Sequences in the following forms</p>

<p>&lt;http://oeis.org/A020651&gt; (etc)</p>

<pre>    tree_type=Kepler
      A020651    X numerator (RationalsTree AYT denominators)
      A086592    Y denominators
      A086593    X+Y sum, and every second denominator
      A020650    Y-X difference (RationalsTree AYT numerators)
</pre>
<p>The tree descends as X/(X+Y) and Y/(X+Y) so the denominators are two copies of X+Y time after the initial 1/2. A086593 is every second, starting at 2, eliminating the duplication. This is also the sum X+Y, from value 3 onwards, as can be seen by thinking of writing a node as the X+Y which would be the denominators it descends to.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::RationalsTree, Math::PlanePath::CoprimeColumns, Math::PlanePath::PythagoreanTree</p>
<p>Math::NumSeq::SternDiatomic, Math::ContinuedFraction</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
