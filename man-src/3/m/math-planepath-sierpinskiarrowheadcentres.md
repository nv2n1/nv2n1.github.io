---
title: "Math::PlanePath::SierpinskiArrowheadCentres(3)"
name: "math-planepath-sierpinskiarrowheadcentres"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-sierpinskiarrowheadcentres/"
description: "Math::PlanePath::SierpinskiArrowheadCentres – self-similar triangular path traversal"
---

<p>Math::PlanePath::SierpinskiArrowheadCentres -- self-similar triangular path traversal</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::SierpinskiArrowheadCentres;
 my $path = Math::PlanePath::SierpinskiArrowheadCentres-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path is variation on Sierpinski's curve from</p>

<p>Waclaw Sierpinski, &quot;Sur une Courbe Dont Tout Point est un Point de Ramification&quot;, Comptes Rendus Hebdomadaires des Séances de l'Académie des Sciences, volume 160, January-June 1915, pages 302-305. &lt;http://gallica.bnf.fr/ark:/12148/bpt6k31131/f302.image.langEN&gt;</p>
<p>The path here takes the centres of each triangle represented by the arrowhead segments. The points visited are the same as the &quot;SierpinskiTriangle&quot; path, but traversing in a connected sequence (rather than across rows).</p>

<pre>              ...                                 ...
               /                                   /
        .    30     .     .     .     .     .    65     .   ...
            /                                      \        /
    28----29     .     .     .     .     .     .    66    68      9
      \                                               \  /
       27     .     .     .     .     .     .     .    67         8
         \
          26----25    19----18----17    15----14----13            7
               /        \           \  /           /
             24     .    20     .    16     .    12               6
               \        /                       /
                23    21     .     .    10----11                  5
                  \  /                    \
                   22     .     .     .     9                     4
                                          /
                       4---- 5---- 6     8                        3
                        \           \  /
                          3     .     7                           2
                           \
                             2---- 1                              1
                                 /
                                0                             &lt;- Y=0
    -9 -8 -7 -6 -5 -4 -3 -2 -1 X=0 1  2  3  4  5  6  7
</pre>
<p>The base figure is the N=0 to N=2 shape. It's repeated up in mirror image as N=3 to N=6 then rotated across as N=6 to N=9. At the next level the same is done with N=0 to N=8 as the base, then N=9 to N=17 up mirrored, and N=18 to N=26 across, etc.</p>
<p>The X,Y coordinates are on a triangular lattice using every second integer X, per &quot;Triangular Lattice&quot; in Math::PlanePath.</p>
<p>The base pattern is a triangle like</p>

<pre>      .-------.-------.
       \     / \     /
        \ 2 /   \ 1 /
         \ /     \ /
          .- - - -.
           \     /
            \ 0 /
             \ /
              .
</pre>
<p>Higher levels replicate this within the triangles 0,1,2 but the middle is not traversed. The result is the familiar Sierpinski triangle by connected steps of either 2 across or 1 diagonal.</p>

<pre>    * * * * * * * * * * * * * * * *
     *   *   *   *   *   *   *   *
      * *     * *     * *     * *
       *       *       *       *
        * * * *         * * * *
         *   *           *   *
          * *             * *
           *               *
            * * * * * * * *
             *   *   *   *
              * *     * *
               *       *
                * * * *
                 *   *
                  * *
                   *
</pre>
<p>See the &quot;SierpinskiTriangle&quot; path to traverse by rows instead.</p> <h3>Level Ranges</h3>
<p>Counting the N=0,1,2 part as level 1, each replication level goes from</p>

<pre>    Nstart = 0
    Nlevel = 3^level - 1     inclusive
</pre>
<p>For example level 2 from N=0 to N=3^2-1=9. Each level doubles in size,</p>

<pre>                 0  &lt;= Y &lt;= 2^level - 1
    - (2^level - 1) &lt;= X &lt;= 2^level - 1
</pre>
<p>The Nlevel position is alternately on the right or left,</p>

<pre>    Xlevel = /  2^level - 1      if level even
             \  - 2^level + 1    if level odd
</pre>
<p>The Y axis ie. X=0, is crossed just after N=1,5,17,etc which is is 2/3 through the level, which is after two replications of the previous level,</p>

<pre>    Ncross = 2/3 * 3^level - 1
           = 2 * 3^(level-1) - 1
</pre> <h3>Align Parameter</h3>
<p>An optional &quot;align&quot; parameter controls how the points are arranged relative to the Y axis. The default shown above is &quot;triangular&quot;. The choices are the same as for the &quot;SierpinskiTriangle&quot; path.</p>
<p>&quot;right&quot; means points to the right of the axis, packed next to each other and so using an eighth of the plane.</p>

<pre>    align =&gt; &quot;right&quot;
        |   |
     7  |  26-25 19-18-17 15-14-13     
        |    /    |     |/     /       
     6  |  24    20    16    12        
        |   |   /           /          
     5  |  23 21       10-11           
        |   |/          |              
     4  |  22           9              
        |             /                
     3  |   4--5--6  8                 
        |   |     |/                   
     2  |   3     7                    
        |   |                          
     1  |   2--1                       
        |    /                         
    Y=0 |   0                          
        +--------------------------
           X=0 1  2  3  4  5  6  7
</pre>
<p>&quot;left&quot; is similar but skewed to the left of the Y axis, ie. into negative X.</p>

<pre>    align =&gt; &quot;left&quot;
    \                         |
     26-25 19-18-17 15-14-13  |  7 
         |   \     \ |     |  |    
        24    20    16    12  |  6 
          \    |           |  |    
           23 21       10-11  |  5 
             \ |         \    |    
              22           9  |  4 
                           |  |    
                  4--5--6  8  |  3 
                   \     \ |  |    
                     3     7  |  2 
                      \       |    
                        2--1  |  1 
                           |  |    
                           0  | Y=0
    --------------------------+
     -7 -6 -5 -4 -3 -2 -1 X=0
</pre>
<p>&quot;diagonal&quot; puts rows on diagonals down from the Y axis to the X axis. This uses the whole of the first quadrant, with gaps.</p>

<pre>    align =&gt; &quot;diagonal&quot;
        |   |                     
     7  |  26                     
        |    \                    
     6  |  24-25                  
        |   |                     
     5  |  23    19               
        |   |     |\              
     4  |  22-21-20 18            
        |             \           
     3  |   4          17         
        |   |\          |         
     2  |   3  5       16-15      
        |   |   \           \     
     1  |   2     6    10    14   
        |    \    |     |\     \  
    Y=0 |   0--1  7--8--9 11-12-13
        +--------------------------
           X=0 1  2  3  4  5  6  7
</pre>
<p>These diagonals visit all points X,Y where X and Y written in binary have no 1-bits in the same places, ie. where X bitand Y = 0. This is the same as the &quot;SierpinskiTriangle&quot; with align=diagonal.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::SierpinskiArrowheadCentres-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::SierpinskiArrowheadCentres-&gt;new (align =&gt; $str)&quot;</dt> 
<dd>Create and return a new arrowhead path object. &quot;align&quot; is a string, one of the following as described above.  <pre>    &quot;triangular&quot;       the default
    &quot;right&quot;
    &quot;left&quot;
    &quot;diagonal&quot;
    </pre> </dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list. <p>If $n is not an integer then the return is on a straight line between the integer points.</p> </dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 3**$level - 1)&quot;.</dd>
</dl> <h2>FORMULAS</h2> <h3>N to X,Y</h3>
<p>The align=&quot;diagonal&quot; style is the most convenient to calculate. Each ternary digit of N becomes a bit of X and Y.</p>

<pre>    ternary digits of N, high to low
        xbit = state_to_xbit[state+digit]
        ybit = state_to_ybit[state+digit]
        state = next_state[state+digit]
</pre>
<p>There's a total of 6 states which are the permutations of 0,1,2 in the three triangular parts. The states are in pairs as forward and reverse, but that has no particular significance. Numbering the states by &quot;3&quot;s allows the digit 0,1,2 to be added to make an index into tables for X,Y bit and next state.</p>

<pre>    state=0     state=3      
    +---------+ +---------+  
    |^ 2 |    | |\ 0 |    |  
    | \  |    | | \  |    |  
    |  \ |    | |  v |    |  
    |----+----| |----+----|  
    |    |^   | |    ||   |  
    | 0  || 1 | | 0  || 1 |  
    |---&gt;||   | |&lt;---|v   |  
    +---------+ +---------+  
    state=6      state=9     
    +---------+  +---------+ 
    |    |    |  |    |    | 
    | 1  |    |  | 1  |    | 
    |---&gt;|    |  |&lt;---|    | 
    |----+----|  |----+----| 
    |^   |\ 2 |  ||   |^   | 
    ||0  | \  |  || 2 | \0 | 
    ||   |  v |  |v   |  \ | 
    +---------+  +---------+ 
    state=12     state=15    
    +---------+  +---------+ 
    || 0 |    |  |^   |    | 
    ||   |    |  || 2 |    | 
    |v   |    |  ||   |    | 
    |----+----|  |----+----| 
    |\ 1 |    |  |^ 1 |    | 
    | \  | 2  |  | \  |  0 | 
    |  v |---&gt;|  |  \ |&lt;---| 
    +---------+  +---------+
</pre>
<p>The initial state is 0 if an even number of ternary digits, or 6 if odd. In the samples above it can be seen for example that N=0 to N=8 goes upwards as per state 0, whereas N=0 to N=2 goes across as per state 6.</p>
<p>Having calculated an X,Y in align=&quot;diagonal&quot; style it can be mapped to the other alignments by</p>

<pre>    align        coordinates from diagonal X,Y
    -----        -----------------------------
    triangular      X-Y, X+Y
    right           X, X+Y
    left            -Y, X+Y
</pre> <h3>N to dX,dY</h3>
<p>For fractional N the direction of the curve towards the N+1 point can be found from the least significant digit 0 or 1 (ie. a non-2 digit) and the state at that point.</p>
<p>This works because if the least significant ternary digit of N is a 2 then the direction of the curve is determined by the next level up, and so on for all trailing 2s until reaching a non-2 digit.</p>
<p>If N is all 2s then the direction should be reckoned from an initial 0 digit above them, which means the opposite 6 or 0 of the initial state.</p> <h3>Rectangle to N Range</h3>
<p>An easy over-estimate of the range can be had from inverting the Nlevel formulas in &quot;Level Ranges&quot; above.</p>

<pre>    level = floor(log2(Ymax)) + 1
    Nmax = 3^level - 1
</pre>
<p>For example Y=5, level=floor(log2(11))+1=3, so Nmax=3^3-1=26, which is the left end of the Y=7 row, ie. rounded up to the end of the Y=4 to Y=7 replication.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::SierpinskiArrowhead, Math::PlanePath::SierpinskiTriangle</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
