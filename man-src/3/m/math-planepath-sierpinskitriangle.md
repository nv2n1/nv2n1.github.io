---
title: "Math::PlanePath::SierpinskiTriangle(3)"
name: "math-planepath-sierpinskitriangle"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-sierpinskitriangle/"
description: "Math::PlanePath::SierpinskiTriangle – self-similar triangular path traversal"
---

<p>Math::PlanePath::SierpinskiTriangle -- self-similar triangular path traversal</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::SierpinskiTriangle;
 my $path = Math::PlanePath::SierpinskiTriangle-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path is an integer version of Sierpinski's triangle from</p>

<p>Waclaw Sierpinski, &quot;Sur une Courbe Dont Tout Point est un Point de Ramification&quot;, Comptes Rendus Hebdomadaires des Séances de l'Académie des Sciences, volume 160, January-June 1915, pages 302-305. &lt;http://gallica.bnf.fr/ark:/12148/bpt6k31131/f302.image.langEN&gt;</p>
<p>Unit triangles are numbered numbered horizontally across each row.</p>

<pre>    65  66  67  68  69  70  71  72  73  74  75  76  77  78  79  80   15
      57      58      59      60      61      62      63      64     14
        49  50          51  52          53  54          55  56       13
          45              46              47              48         12
            37  38  39  40                  41  42  43  44           11
              33      34                      35      36             10
                29  30                          31  32                9
                  27                              28                  8
                    19  20  21  22  23  24  25  26                    7
                      15      16      17      18                      6
                        11  12          13  14                        5
                           9              10                          4
                             5   6   7   8                            3
                               3       4                              2
                                 1   2                                1
                                   0                             &lt;- Y=0
         X= ... -9-8-7-6-5-4-3-2-1 0 1 2 3 4 5 6 7 8 9 ...
</pre>
<p>The base figure is the first two rows shape N=0 to N=2. Notice the middle &quot;.&quot; position X=0,Y=1 is skipped</p>

<pre>    1  .  2
       0
</pre>
<p>This is replicated twice in the next row pair as N=3 to N=8. Then the resulting four-row shape is replicated twice again in the next four-row group as N=9 to N=26, etc.</p>
<p>See the &quot;SierpinskiArrowheadCentres&quot; path to traverse by a connected sequence rather than rows jumping across gaps.</p> <h3>Row Ranges</h3>
<p>The number of points in each row is always a power of 2. The power is the count of 1-bits in Y. (This count is sometimes called Gould's sequence.)</p>

<pre>    rowpoints(Y) = 2^count_1_bits(Y)
</pre>
<p>For example Y=13 is binary 1101 which has three 1-bits so in row Y=13 there are 2^3=8 points.</p>
<p>Because the first point is N=0, the N at the left of each row is the cumulative count of preceding points,</p>

<pre>    Ndepth(Y) = rowpoints(0) + ... + rowpoints(Y-1)
</pre>
<p>Since the powers of 2 are always even except for 2^0=1 in row Y=0, this Ndepth(Y) total is always odd. The self-similar nature of the triangle means the same is true of the sub-triangles, for example odd N=31,35,41,47,etc on the left of the triangle at X=8,Y=8. This means in particular the primes (being odd) fall predominately on the left side of the triangles and sub-triangles.</p> <h3>Replication Sizes</h3>
<p>Counting the single point N=0 as level=0, then N=0,1,2 as level 1, each replication level goes from</p>

<pre>    Nstart = 0
    Nlevel = 3^level - 1     inclusive
</pre>
<p>For example level 2 is from N=0 to N=3^2-1=8. Each level doubles in size,</p>

<pre>               0  &lt;= Y &lt;= 2^level - 1
    - 2^level + 1 &lt;= X &lt;= 2^level - 1
</pre> <h3>Align Right</h3>
<p>Optional &quot;align=&gt;&quot;right&quot;&quot; puts points to the right of the Y axis, packed next to each other and so using an eighth of the plane.</p>

<pre>    align =&gt; &quot;right&quot;
      7  | 19 20 21 22 23 24 25 26 
      6  | 15    16    17    18    
      5  | 11 12       13 14       
      4  |  9          10          
      3  |  5  6  7  8             
      2  |  3     4                
      1  |  1  2                   
    Y=0  |  0                      
         +-------------------------
          X=0  1  2  3  4  5  6  7
</pre> <h3>Align Left</h3>
<p>Optional &quot;align=&gt;&quot;left&quot;&quot; puts points to the left of the Y axis, ie. into negative X. The rows are still numbered starting from the left, so it's a shift across, not a negate of X.</p>

<pre>    align =&gt; &quot;left&quot;
    19 20 21 22 23 24 25 26  |     7
       15    16    17    18  |     6
          11 12       13 14  |     5
              9          10  |     4
                 5  6  7  8  |     3
                    3     4  |     2
                       1  2  |     1
                          0  | &lt;- Y=0
    -------------------------+
    -7 -6 -5 -4 -3 -2 -1 X=0
</pre> <h3>Align Diagonal</h3>
<p>Optional &quot;align=&gt;&quot;diagonal&quot;&quot; puts rows on diagonals down from the Y axis to the X axis. This uses the whole of the first quadrant, with gaps according to the pattern.</p>

<pre>    align =&gt; &quot;diagonal&quot;
     15 | 65       ...
     14 | 57 66
     13 | 49    67
     12 | 45 50 58 68
     11 | 37          69
     10 | 33 38       59 70
      9 | 29    39    51    71
      8 | 27 30 34 40 46 52 60 72
      7 | 19                      73
      6 | 15 20                   61 74
      5 | 11    21                53    75
      4 |  9 12 16 22             47 54 62 76
      3 |  5          23          41          77       ...
      2 |  3  6       17 24       35 42       63 78
      1 |  1     7    13    25    31    43    55    79
    Y=0 |  0  2  4  8 10 14 18 26 28 32 36 44 48 56 64 80
        +-------------------------------------------------
         X=0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
</pre>
<p>This form visits all points X,Y where X and Y written in binary have no 1-bits in the same bit positions, ie. where X bitand Y == 0. For example X=13,Y=3 is not visited because 13=&quot;1011&quot; and 6=&quot;0110&quot; both have bit &quot;0010&quot; set.</p>
<p>This bit-and rule is an easy way to test for visited or not visited cells of the pattern. The visited cells can be calculated by this diagonal X,Y bitand, but then plotted X,X+Y for the &quot;right&quot; align or X-Y,X+Y for &quot;triangular&quot;.</p> <h3>Cellular Automaton</h3>
<p>The triangle arises in Stephen Wolfram's 1-D cellular automatons (per Math::PlanePath::CellularRule and Cellular::Automata::Wolfram).</p>

<pre>    align           rule
    -----           ----
    &quot;triangular&quot;    18,26,82,90,146,154,210,218
    &quot;right&quot;         60
    &quot;left&quot;          102
</pre>

<p>&lt;http://mathworld.wolfram.com/Rule90.html&gt;</p><p>&lt;http://mathworld.wolfram.com/Rule60.html&gt;</p>
<p>&lt;http://mathworld.wolfram.com/Rule102.html&gt;</p> <p>In each row the rule 18 etc pattern turns a cell &quot;on&quot; in the next row if one but not both its diagonal predecessors are &quot;on&quot;. This is a mod 2 sum giving Pascal's triangle mod 2.</p>
<p>Some other cellular rules are variations on the triangle,</p>
<ul> <li>Rule 22 is &quot;triangular&quot; but filling the gap between leaf points such as N=5 and N=6.</li> <li>Rule 126 adds an extra point on the inward side of each visited.</li> <li>Rule 182 fills in the big gaps leaving just a single-cell empty border delimiting them.</li>
</ul> <h3>N Start</h3>
<p>The default is to number points starting N=0 as shown above. An optional &quot;n_start&quot; parameter can give a different start, with the same shape. For example starting at 1, which is the numbering of &quot;CellularRule&quot; rule=60,</p>

<pre>    n_start =&gt; 1
    20    21    22    23    24    25    26    27
       16          17          18          19
          12    13                14    15
             10                      11
                 6     7     8     9
                    4           5
                       2     3
                          1
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::SierpinskiTriangle-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::SierpinskiTriangle-&gt;new (align =&gt; $str, n_start =&gt; $n)&quot;</dt> 
<dd>Create and return a new path object. &quot;align&quot; is a string, one of the following as described above.  <pre>    &quot;triangular&quot;    (the default)
    &quot;right&quot;
    &quot;left&quot;
    &quot;diagonal&quot;
    </pre> </dd>
</dl> <h3>Descriptive Methods</h3>
<dl> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return the first N in the path. This is 0 by default, or the given &quot;n_start&quot; parameter.</dd>
</dl> <h3>Tree Methods</h3>
<dl> 
<dt>&quot;@n_children = $path-&gt;tree_n_children($n)&quot;</dt> 
<dd>Return the children of $n, or an empty list if &quot;$n &lt; n_start&quot; (ie. before the start of the path). <p>The children are the points diagonally up left and right on the next row (Y+1). There can be 0, 1 or 2 such points. At even depth there's 2, on depth=1mod4 there's 1. On depth=3mod4 there's some 0s and some 1s. See &quot;N to Number of Children&quot; below.</p> <p>For example N=3 has two children N=5,N=6. Then in turn N=5 has just one child N=9 and N=6 has no children. The way points are numbered across a row means that when there's two children they're consecutive N values.</p> </dd> 
<dt>&quot;$n_parent = $path-&gt;tree_n_parent($n)&quot;</dt> 
<dd>Return the parent node of $n, or &quot;undef&quot; if &quot;$n &lt;= n_start&quot; (the top of the triangle).</dd> 
<dt>&quot;$depth = $path-&gt;tree_n_to_depth($n)&quot;</dt> 
<dd>Return the depth of node $n, or &quot;undef&quot; if there's no point $n. In the &quot;triangular&quot;, &quot;right&quot; and &quot;left&quot; alignments this is the same as the Y coordinate from &quot;n_to_xy()&quot;. In the &quot;diagonal&quot; alignment it's X+Y.</dd> 
<dt>&quot;$n = $path-&gt;tree_depth_to_n($depth)&quot;</dt> 
 
<dt>&quot;$n = $path-&gt;tree_depth_to_n_end($depth)&quot;</dt> 
<dd>Return the first or last N at tree level $depth. The start of the tree is depth=0 at the origin X=0,Y=0. <p>This is the N at the left end of each row. So in the default triangular alignment it's the same as &quot;xy_to_n(-$depth,$depth)&quot;.</p> </dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 3**$level - 1)&quot;.</dd>
</dl> <h2>FORMULAS</h2> <h3>X,Y to N</h3>
<p>For calculation it's convenient to turn the X,Y coordinates into the &quot;right&quot; alignment style, so that Y is the depth and X is in the range 0&lt;=X&lt;=Y.</p>
<p>The starting position of each row of the triangle is given by turning 1-bits of the depth into powers-of-3.</p>

<pre>    Y = depth = 2^a + 2^b + 2^c + 2^d ...       a&gt;b&gt;c&gt;d...
    Ndepth = first N at this depth
           =         3^a
             +   2 * 3^b
             + 2^2 * 3^c
             + 2^3 * 3^d
             + ...
</pre>
<p>For example depth=6=2^2+2^1 starts at Ndepth=3^2+2*3^1=15. The powers-of-3 are the three parts of the triangle replication. The power-of-2 doubling is the doubling of the row Y when replicated.</p>
<p>Then the bits of X at the positions of the 1-bits of the depth become an N offset into the row.</p>

<pre>               a  b  c  d
    depth    = 10010010010     binary
    X        = m00n00p00q0
    Noffset  =        mnpq     binary
    N = Ndepth + Noffset
</pre>
<p>For example in depth=6 binary &quot;110&quot; then at X=4=&quot;100&quot; take the bits of X where depth has 1-bits, which is X=&quot;10_&quot; so Noffset=&quot;10&quot; binary and N=15+2=17, as per the &quot;right&quot; table above at X=4,Y=6.</p>
<p>If X has any 1-bits which are a 0-bits in the depth depth then that X,Y is not visited. For example if depth=6=&quot;110&quot; then X=3=&quot;11&quot; is not visited because the low bit X=&quot;__1&quot; has depth=&quot;__0&quot; at that position.</p> <h3>N to Depth</h3>
<p>The row containing N can be found by working down the Ndepth formula shown above. The &quot;a&quot; term is the highest 3^a &lt;= N, thus giving a bit 2^a for the depth. Then for the remaining Nrem = N - 3^a find the highest &quot;b&quot; where 2*3^b &lt;= Nrem. And so on until reaching an Nrem which is too small to subtract any more terms.</p>
<p>It's convenient to go by bits high to low of the prospective depth, deciding at each bit whether Nrem is big enough to give the depth a 1-bit there, or whether it must be a 0-bit.</p>

<pre>    a = floor(log3(N))     round down to power-of-3
    pow = 3^a
    Nrem = N - pow
    depth = high 1-bit at bit position &quot;a&quot; (counting from 0)
    factor = 2
    loop bitpos a-1 down to 0
      pow /= 3
      if pow*factor &lt;= Nrem
      then depth 0-bit, factor *= 2
      else depth 1-bit
    factor is 2^count1bits(depth)
    Noffset = Nrem     offset into row
    0 &lt;= Noffset &lt; factor
</pre> <h3>N to X,Y</h3>
<p>N is turned into depth and Noffset as per above. X in &quot;right&quot; alignment style is formed by spreading the bits of Noffset out according to the 1-bits of the depth.</p>

<pre>    depth   = 100110  binary
    Noffset =    abc  binary
    Xright  = a00bc0
</pre>
<p>For example in depth=5 this spreads an Noffset=0to3 to make X=000, 001, 100, 101 in binary and in &quot;right&quot; alignment style.</p>
<p>From an X,Y in &quot;right&quot; alignment the other alignments are formed</p>

<pre>    alignment   from &quot;right&quot; X,Y
    ---------   ----------------
    triangular     2*X-Y, Y       so -Y &lt;= X &lt; Y
    right          X,     Y       unchanged
    left           X-Y,   Y       so -Y &lt;= X &lt;= 0
    diagonal       X,   Y-X       downwards sloping
</pre> <h3>N to Number of Children</h3>
<p>The number of children follows a pattern based on the depth.</p>

<pre>    depth      number of children
    -----      ------------------
     12    2       2       2       2   
     11     1 0 0 1         1 0 0 1
     10      2   2           2   2
      9       1 1             1 1
      8        2               2
      7         1 0 0 0 0 0 0 1   
      6          2   2   2   2 
      5           1 1     1 1  
      4            2       2   
      3             1 0 0 1   
      2              2   2
      1               1 1
      0                2
</pre>
<p>If depth is even then all points have 2 children. For example row depth=6 has 4 points and all have 2 children each.</p>
<p>At odd depth the number of children is either 1 or 0 according to the Noffset position in the row masked down by the trailing 1-bits of the depth.</p>

<pre>    depth  = ...011111 in binary, its trailing 1s
    Noffset = ...00000   \ num children = 1
            = ...11111   /
            = ...other   num children = 0
</pre>
<p>For example depth=11 is binary &quot;1011&quot; which has low 1-bits &quot;11&quot;. If those two low bits of Noffset are &quot;00&quot; or &quot;11&quot; then 1 child. Any other bit pattern in Noffset (&quot;01&quot; or &quot;10&quot; in this case) is 0 children. Hence the pattern 1,0,0,1,1,0,0,1 reading across the depth=11 row.</p>
<p>In general when the depth doubles the triangle is replicated twice and the number of children is carried with the replications, except the middle two points are 0 children. For example the triangle of depth=0to3 is repeated twice to make depth=4to7, but the depth=7 row is not children 10011001 of a plain doubling from the depth=3 row, but instead 10000001 which is the middle two points becoming 0.</p> <h3>N to Number of Siblings</h3>
<p>Each node N has either 0 or 1 siblings. This is determined by depth,</p>

<pre>    depth      number of siblings
    -----      ------------------
      4            0       0   
      3             1 1 1 1   
      2              0   0
      1               1 1
      0                0   
    depth     number of siblings
    -----     ------------------
     odd             1
     even            0
</pre>
<p>In an even row the points are all spread apart so there are no siblings. The points in such a row are cousins or second cousins, etc, but none share a parent.</p>
<p>In an odd row each parent node (an even row) has 2 children and so each of those points has 1 sibling.</p>
<p>The effect is to conflate the NumChildren=1 and NumChildren=0 cases in the children picture above, those two becoming a single sibling.</p>

<pre>    num children of N      num siblings of N
    -----------------      -----------------
          0 or 1                   1
            2                      0
</pre> <h3>Rectangle to N Range</h3>
<p>An easy range can be had just from the Y range by noting the diagonals X=Y and X=-Y are always visited, so just take the Ndepth of Ymin and Nend of Ymax,</p>

<pre>    # align=&quot;triangular&quot;
    Nmin = N at X=-Ymin,Y=Ymin
    Nmax = N at X=Ymax,Y=Ymax
</pre>
<p>Or in &quot;right&quot; style the left end is at X=0 instead,</p>

<pre>    # align=&quot;right&quot;
    Nmin = N at X=0,Ymin
    Nmax = N at Ymax,Ymax
</pre>
<p>For less work but a bigger over-estimate, invert the Nlevel formulas given in &quot;Row Ranges&quot; above to round up to the end of a depth=2^k replication,</p>

<pre>    level = floor(log2(Ymax)) + 1
    Nmax = 3^level - 1
</pre>
<p>For example Y=11, level=floor(log2(11))+1=4, so Nmax=3^4-1=80, which is the end of the Y=15 row, ie. rounded up to the top of the replication block Y=8 to Y=15.</p> <h2>OEIS</h2>
<p>The Sierpinski triangle is in Sloane's Online Encyclopedia of Integer Sequences in various forms,</p>

<p>&lt;http://oeis.org/A001316&gt; (etc)</p>

<pre>    A001316   number of cells in each row (Gould's sequence)
    A001317   rows encoded as numbers with bits 0,1
    A006046   total cells to depth, being tree_depth_to_n(), 
    A074330   Nend, right hand end of each row (starting Y=1)
</pre>
<p>A001316 is the &quot;rowpoints&quot; described above. A006046 is the cumulative total of that sequence which is the &quot;Ndepth&quot;, and A074330 is 1 less for &quot;Nend&quot;.</p>

<pre>    align=&quot;triangular&quot; (the default)
      A047999   0,1 cells by rows
      A106344   0,1 cells by upwards sloping dX=3,dY=1
      A130047   0,1 cells of half X&lt;=0 by rows
</pre>
<p>A047999 etc is every second point in the default triangular lattice, or all points in align=&quot;right&quot; or &quot;left&quot;.</p>

<pre>    align=&quot;triangular&quot; (the default)
      A002487   count points along dX=3,dY=1 slopes
                  is the Stern diatomic sequence
      A106345   count points along dX=5,dY=1 slopes
</pre>
<p>dX=3,dY=1 sloping lines are equivalent to opposite-diagonals dX=-1,dY=1 in align=&quot;right&quot;.</p>

<pre>    align=&quot;right&quot;
      A075438   0,1 cells by rows including 0 blanks at left of pyramid
    align=&quot;right&quot;, n_start=0
      A006046   N on Y axis, being Ndepth
      A074330   N on Diagonal starting from Y=1, being Nend
    align=&quot;left&quot;, n_start=0
      A006046   N on NW diagonal, being Ndepth
      A074330   N on Y axis starting from Y=1, being Nend
    A080263   Dyck encoding of the tree structure
    A080264     same in binary
    A080265     position in list of all balanced binary
    A080268   Dyck encoding breadth-first
    A080269     same in binary
    A080270     position in list of all balanced binary
    A080318   Dyck encoding breadth-first of branch-reduced
                (duplicate each bit)
    A080319     same in binary
    A080320     position in list of all balanced binary
</pre>
<p>For the Dyck encoding see for example &quot;Binary Trees&quot; in Math::NumSeq::BalancedBinary. The position in all balanced binary which is A080265 etc corresponds to &quot;value_to_i()&quot; in that &quot;NumSeq&quot;.</p>
<p>A branch-reduced tree has any single-child node collapsed out, so that all remaining nodes are either a leaf node or have 2 (or more) children. The effect of this on the Sierpinski triangle in breadth-first encoding is to duplicate each bit, so A080269 with each bit repeated gives the branch-reduced A080319.</p> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::SierpinskiArrowhead, Math::PlanePath::SierpinskiArrowheadCentres, Math::PlanePath::CellularRule, Math::PlanePath::ToothpickUpist</p>
<p>Math::NumSeq::SternDiatomic, Math::NumSeq::BalancedBinary</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
