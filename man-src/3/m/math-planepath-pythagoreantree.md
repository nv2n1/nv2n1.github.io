---
title: "Math::PlanePath::PythagoreanTree(3)"
name: "math-planepath-pythagoreantree"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-pythagoreantree/"
description: "Math::PlanePath::PythagoreanTree – primitive Pythagorean triples by tree"
---

<p>Math::PlanePath::PythagoreanTree -- primitive Pythagorean triples by tree</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::PythagoreanTree;
 my $path = Math::PlanePath::PythagoreanTree-&gt;new
              (tree_type =&gt; 'UAD',
               coordinates =&gt; 'AB');
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path enumerates primitive Pythagorean triples by a breadth-first traversal of one of three ternary trees,</p>

<pre>    &quot;UAD&quot;    Berggren, Barning, Hall, and others
    &quot;FB&quot;     Firstov and Price
    &quot;UMT&quot;    Firstov
</pre>
<p>Each X,Y point is a pair of integer A,B sides of a right triangle. The points are &quot;primitive&quot; in the sense that the sense that A and B have no common factor.</p>

<pre>     A^2 + B^2 = C^2    gcd(A,B) = 1, no common factor
     X=A, Y=B
        ^   *  ^
       /   /|  |      right triangle
      C   / |  B      A side odd
     /   /  |  |      B side even
    v   *---*  v      C hypotenuse
                      (all integers)
        &lt;-A-&gt;
</pre>
<p>A primitive triple always has one of A,B odd and the other even. The trees here have A odd and B even.</p>
<p>The trees are traversed breadth-first and tend to go out to rather large A,B values while yet to complete smaller ones. The UAD tree goes out further than the FB. See the author's mathematical write-up for more properties.</p>

<p>&lt;http://user42.tuxfamily.org/triples/index.html&gt;</p> <h3>UAD Tree</h3>
<p>The UAD tree by Berggren (1934) and later independently by Barning (1963), Hall (1970), and other authors, uses three matrices U, A and D which can be multiplied onto an existing primitive triple to form three further new primitive triples.</p>

<pre>    tree_type =&gt; &quot;UAD&quot;   (the default)
    Y=40 |          14
         |
         |
         |
         |                                              7
    Y=24 |        5
         |
    Y=20 |                      3
         |
    Y=12 |      2                             13
         |
         |                4
     Y=4 |    1
         |
         +--------------------------------------------------
            X=3         X=15  X=20           X=35      X=45
</pre>
<p>The UAD matrices are</p>

<pre>        / 1 -2  2 \        / 1  2  2 \        / -1  2  2 \
    U = | 2 -1  2 |    A = | 2  1  2 |    D = | -2  1  2 |
        \ 2 -2  3 /        \ 2  2  3 /        \ -2  2  3 /
</pre>
<p>They're multiplied on the right of an (A,B,C) column vector, for example</p>

<pre>         / 3 \     /  5 \
     U * | 4 |  =  | 12 |
         \ 5 /     \ 13 /
</pre>
<p>The starting point is N=1 at X=3,Y=4 which is the well-known triple</p>

<pre>    3^2 + 4^2 = 5^2
</pre>
<p>From it three further points N=2, N=3 and N=4 are derived, then three more from each of those, etc,</p>

<pre>   tree_type =&gt; &quot;UAD&quot;    coordinates A,B
               ______________ 3,4 _____________
              /                |               \
          5,12               21,20              15,8
         /  |  \            /  |  \           /   |  \
    7,24  55,48 45,28  39,80 119,120 77,36  33,56 65,72 35,12
    rows depth = 0    N=1
         depth = 1    N=2..4
         depth = 2    N=5..13
         depth = 3    N=14..
</pre>
<p>Counting N=1 as depth=0, each level has 3^depth many points and the first N of a level (&quot;tree_depth_to_n()&quot;) is at</p>

<pre>    Nrow = 1 + (1 + 3 + 3^2 + ... + 3^(depth-1))
         = (3^depth + 1) / 2
         = 1, 2, 5, 14, 41, 122, 365, ...    (A007051)
</pre>
<p>The level numbering is like a mixed-radix representation of N where the high digit is binary (so always 1) and the digits below are ternary.</p>

<pre>         +--------+---------+---------+--   --+---------+
    N =  | binary | ternary | ternary |  ...  | ternary |
         +--------+---------+---------+--   --+---------+
              1      0,1,2     0,1,2             0,1,2
</pre>
<p>The number of ternary digits is the &quot;depth&quot; and their value without the high binary 1 is the position in the row.</p> <h3>U Repeatedly</h3>
<p>Taking the upper &quot;U&quot; matrix repeatedly gives</p>

<pre>    3.4 -&gt; 5,12 -&gt; 7,24 -&gt; 9,40 -&gt; etc
</pre>
<p>with C=B+1 and A the odd numbers. These are the first of each level so at Nrow described above. The resulting triples are a sequence known to Pythagoras (Dickson's <i>History of the Theory of Numbers</i>, start of chapter IV).</p>

<pre>    A = any odd integer, so A^2 any odd square
    B = (A^2-1)/2
    C = (A^2+1)/2
           / A^2-1 \       / A^2+1 \
    A^2 + | ------  |^2 = |  -----  |^2
           \   2   /       \   2   /
</pre>
<p>This is also described by Fibonacci (<i>Liber Quadratorum</i>) in terms of sums of odd numbers</p>

<pre>    s = any odd square = A^2
    B^2 = 1 + 3 + 5 + ... + s-2      = ((s-1)/2)^2
    C^2 = 1 + 3 + 5 + ... + s-2 + s  = ((s+1)/2)^2
    so C^2 = A^2 + B^2
    eg. s=25=A^2  B^2=((25-1)/2)^2=144  so A=5,B=12
</pre>
<p>The geometric interpretation is that an existing square of side B is extended by a &quot;gnomon&quot; around two sides making a new larger square of side C=B+1. The length of the gnomon is odd and when it's an odd square then the new total area is the sum of two squares.</p>

<pre>       ****gnomon*******     gnomon length an odd square = A^2
       +-------------+ *
       |             | *     so new bigger square area
       |   square    | *     C^2 = A^2 + B^2
       | with side B | *
       |             | *
       +-------------+ *
</pre>
<p>See Math::PlanePath::Corner for a path following such gnomons.</p> <h3>A Repeatedly</h3>
<p>Taking the middle &quot;A&quot; matrix repeatedly gives</p>

<pre>    3,4 -&gt; 21,20 -&gt; 119,120 -&gt; 697,696 -&gt; etc        A,B legs
</pre>
<p>which are the triples with legs A,B differing by 1 and so just above and below the X=Y leading diagonal. The N values are 1,3,9,27,etc = 3^depth.</p> <h3>D Repeatedly</h3>
<p>Taking the lower &quot;D&quot; matrix repeatedly gives</p>

<pre>   3,4 -&gt; 15,8 -&gt; 35,12 -&gt; 63,16 -&gt; etc              A,B legs
</pre>
<p>which is the primitives among a sequence of triples known to the ancients (Dickson's <i>History of the Theory of Numbers</i>, start of chapter IV),</p>

<pre>     A = k^2 - 1       k even &gt;= 2 for primitives
     B = 2*k
     C = k^2 + 1       so C=A+2
</pre>
<p>When k is even these are primitive. If k is odd then A and B are both even, ie. a common factor of 2, so not primitive. These points are the last of each level, so at N=(3^(depth+1)-1)/2 which is &quot;tree_depth_to_n_end()&quot;.</p> <h3>UArD Tree</h3>
<p>Option &quot;tree_type =&gt; &quot;UArD&quot;&quot; varies the UAD tree by applying a left-right reflection under each &quot;A&quot; matrix. The result is ternary reflected Gray code order. The 3 children under each node are unchanged, just their order.</p>

<pre>   tree_type =&gt; &quot;UArD&quot;    coordinates A,B
               ______________ 3,4 _____________
              /                |               \
          5,12               21,20              15,8
         /  |  \            /  |  \           /   |  \
    7,24  55,48 45,28  77,36 119,120 39,80  33,56 65,72 35,12
</pre>
<p>Notice the middle points 77,36 and 39,80 are swapped relative to the UAD shown above. In general, the whole tree underneath an &quot;A&quot; is mirrored left &lt;-&gt;right. If there's an even number of &quot;A&quot;s above then those mirrorings cancel out to be plain again.</p>
<p>This tree form is primarily of interest for &quot;Digit Order Low to High&quot; described below since it gives each row of points in order clockwise down from the Y axis.</p>
<p>In &quot;PQ Coordinates&quot; below, with the default digits high to low, UArD also makes successive steps across the row either horizontal or 45-degrees NE-SW.</p>
<p>In all cases, the Gray coding is applied to N first, then the resulting digits are interpreted either high to low (the default) or low to high (&quot;LtoH&quot; option).</p> <h3>FB Tree</h3>
<p>Option &quot;tree_type =&gt; &quot;FB&quot;&quot; selects a tree independently by</p>

<p>V. E. Firstov, &quot;A Special Matrix Transformation Semigroup of Primitive Pairs and the Genealogy of Pythagorean Triples&quot;, Matematicheskie Zametki, 2008, volume 84, number 2, pages 281-299 (in Russian), and Mathematical Notes, 2008, volume 84, number 2, pages 263-279 (in English)</p><p>H. Lee Price, &quot;The Pythagorean Tree: A New Species&quot;, 2008, &lt;http://arxiv.org/abs/0809.4324&gt; (version 2)</p> <p>Firstov finds this tree by semigroup transformations. Price finds it by expressing triples in certain &quot;Fibonacci boxes&quot; with a box of four values q',q,p,p' having p=q+q' and p'=p+q so each is the sum of the preceding two in a fashion similar to the Fibonacci sequence. A box where p and q have no common factor corresponds to a primitive triple. See &quot;PQ Coordinates&quot; and &quot;FB Transformations&quot; below.</p>

<pre>    tree_type =&gt; &quot;FB&quot;
    Y=40 |         5
         |
         |
         |
         |                                             17
    Y=24 |       4
         |
         |                     8
         |
    Y=12 |     2                             6
         |
         |               3
    Y=4  |   1
         |
         +----------------------------------------------
           X=3         X=15   x=21         X=35
</pre>
<p>For a given box, three transformations can be applied to go to new boxes corresponding to new primitive triples. This visits all and only primitive triples, but in a different order to UAD above.</p>
<p>The first point N=1 is again at X=3,Y=4, from which three further points N=2,3,4 are derived, then three more from each of those, etc.</p>

<pre>   tree_type =&gt; &quot;FB&quot;    coordinates A,B
               ______________ 3,4 _____________
              /                |               \
          5,12               15,8               7,24
         /  |  \            /  |  \           /   |  \
    9,40  35,12 11,60  21,20 55,48 39,80  13,84 63,16 15,112
</pre> <h3>UMT Tree</h3>
<p>Option &quot;tree_type =&gt; &quot;UMT&quot;&quot; is a third tree type by Firstov (reference above). It is matrices U, M2, and a new third T = M1*D.</p>

<pre>   tree_type =&gt; &quot;UMT&quot;    coordinates A,B            children
                                                     U,M2,T
              ______________ 3,4 _____________
             /                |               \
         5,12               15,8               21,20
        /  |  \            /  |  \           /   |  \
   7,24  35,12 65,72  33,56 55,48 45,28  39,80 91,60 105,88
</pre>
<p>The first &quot;T&quot; child 21,20 is the same as the &quot;A&quot; matrix, but it differs at further levels down. For example &quot;T&quot; twice is 105,88 (bottom most in the diagram) which is not the same as &quot;A&quot; twice 119,120.</p> <h3>Digit Order Low to High</h3>
<p>Option &quot;digit_order =&gt; 'LtoH'&quot; applies matrices using the ternary digits of N taken from low to high. The points in each row are unchanged, as is the parent-child N numbering, but the X,Y values are rearranged within the row.</p>
<p>The UAD matrices send points to disjoint regions and the effect of LtoH is to keep the tree growing into those separate wedge regions. The arms grow roughly as follows</p>

<pre>    tree_type =&gt; &quot;UAD&quot;, digit_order =&gt; &quot;LtoH&quot;
    Y=80 |                  6                       UAD LtoH
         |                 /
         |                /
    Y=56 |               /   7     10  9
         |              /   /       / /
         |             /   /       | /  8
         |            /  _/       / /  /
         |           /  /        / /  /
    Y=24 |        5 /  /        | / _/        __--11
         |       / / _/         |/_/      __--
    Y=20 |      / / /         __3     __--       _____----12
         |      |/_/      __--   __---  ____-----
    Y=12 |      2     __--     _/___----  ____13
         |     /  __--     __-- _____-----
         |    /_--_____---4-----
     Y=4 |    1---
         |
         +--------------------------------------------------
            X=3         X=15  X=20           X=35        X=76
</pre>
<p>Notice the points of the second row N=5 to N=13 are almost clockwise down from the Y axis, except N=8,9,10 go upwards. Those N=8,9,10 go upwards because the A matrix has a reflection (its determinant is -1).</p>
<p>Option &quot;tree_type =&gt; &quot;UArD&quot;&quot; reverses the tree underneath each A, and that plus LtoH gives A,B points going clockwise in each row. P,Q coordinates likewise go clockwise.</p> <h3>AC Coordinates</h3>
<p>Option &quot;coordinates =&gt; 'AC'&quot; gives the A and C legs of each triple as X=A,Y=C.</p>

<pre>    coordinates =&gt; &quot;AC&quot;
     85 |        122                             10
        |
        |
     73 |                             6
        |
     65 |                  11             40
     61 |       41
        |
        |                        7
        |
        |
     41 |      14
        |                   13
     35 |
        |            3
     25 |     5
        |
     17 |         4
     13 |    2
        |
    Y=5 |   1
        |
        +-------------------------------------------
          X=3 7 9   21      35   45  55   63     77
</pre>
<p>Since A&lt;C, the coordinates are X&lt;Y all above the X=Y diagonal. The &quot;D Repeatedly&quot; triples described above have C=A+2 so they are the points Y=X+2 just above the diagonal.</p>
<p>For the FB tree the set of points visited is the same (of course), but a different N numbering.</p>

<pre>    tree_type =&gt; &quot;FB&quot;, coordinates =&gt; &quot;AC&quot;
     85 |        11                              35
        |
        |
     73 |                             9
        |
     65 |                  23             12
     61 |       7
        |
        |                        17
        |
        |
     41 |      5
        |                   6
     35 |
        |            8
     25 |     4
        |
     17 |         3
     13 |    2
        |
    Y=5 |   1
        |
        +-------------------------------------------
          X=3 7 9   21      35   45  55   63     77
</pre> <h3>BC Coordinates</h3>
<p>Option &quot;coordinates =&gt; 'BC'&quot; gives the B and C legs of each triple as X=B,Y=C. This is the B=even and C=long legs of all primitive triples. This combination has points on 45-degree straight lines.</p>

<pre>    coordinates =&gt; &quot;BC&quot;
    101 |           121
     97 |                                     12
        |
     89 |                                         8
     85 |                   10                      122
        |
        |
     73 |                         6
        |
     65 |         40                  11
     61 |                               41
        |
        |               7
        |
        |
     41 |                     14
        |       13
     35 |
        |           3
     25 |             5
        |
     17 |     4
     13 |       2
        |
    Y=5 |   1
        |
        +--------------------------------------------------
          X=4  12    24      40        60           84
</pre>
<p>Since B&lt;C, the coordinates are X&lt;Y above the X=Y leading diagonal. N=1,2,5,14,41,etc along the X=Y-1 diagonal are the &quot;U Repeatedly&quot; triples described above which have C=B+1 and are at the start of each tree row.</p>
<p>For the FB tree, the set of points visited is the same of course, but a different N numbering.</p>

<pre>    tree_type =&gt; &quot;FB&quot;, coordinates =&gt; &quot;BC&quot;
    101 |           15
     97 |                                     50
        |
     89 |                                         10
     85 |                   35                      11
        |
        |
     73 |                         9
        |
     65 |         12                  23
     61 |                               7
        |
        |               17
        |
        |
     41 |                     5
        |       6
     35 |
        |           8
     25 |             4
        |
     17 |     3
     13 |       2
        |
    Y=5 |   1
        |
        +----------------------------------------------
          X=4  12    24      40        60           84
</pre>
<p>As seen in the diagrams, B,C points fall on 45-degree straight lines going up from X=Y-1. This occurs because a primitive triple A,B,C with A odd and B even can be written</p>

<pre>    A^2 = C^2 - B^2
        = (C+B)*(C-B)
</pre>
<p>Then gcd(A,B)=1 means also gcd(C+B,C-B)=1 and so since C+B and C-B have no common factor they must each be squares to give A^2. Call them s^2 and t^2,</p>

<pre>    C+B = s^2    and conversely  C = (s^2 + t^2)/2
    C-B = t^2                    B = (s^2 - t^2)/2
      s = odd integer      s &gt;= 3
      t = odd integer  s &gt; t &gt;= 1
      with gcd(s,t)=1 so that gcd(C+B,C-B)=1
</pre>
<p>When t=1, this is C=(s^2+1)/2 and B=(s^2-1)/2 which is the &quot;U&quot;-repeated points at Y=X+1 for each s. As t increases, the B,C coordinate combination makes a line upwards at 45-degrees from those t=1 positions,</p>

<pre>     C + B = s^2      anti-diagonal 45-degrees,
                      position along diagonal determined by t
</pre>
<p>All primitive triples start from a C=B+1 with C=(s^2+1)/2 half an odd square, and go up from there. To ensure the triple is primitive, must have gcd(s,t)=1. Values of t where gcd(s,t)!=1 are gaps in the anti-diagonal lines.</p> <h3>PQ Coordinates</h3>
<p>Primitive Pythagorean triples can be parameterized as follows for A odd and B even. This is per Euclid, Diophantus, and anonymous Arabic manuscript for constraining it to primitive triples (Dickson's <i>History of the Theory of</i> <i>Numbers</i>, start of chapter IV).</p>

<pre>    A = P^2 - Q^2
    B = 2*P*Q
    C = P^2 + Q^2
    with P &gt; Q &gt;= 1, one odd, one even, and no common factor
    P = sqrt((C+A)/2)
    Q = sqrt((C-A)/2)
</pre>
<p>The first P=2,Q=1 is the triple A=3,B=4,C=5.</p>
<p>Option &quot;coordinates =&gt; 'PQ'&quot; gives these as X=P,Y=Q, for either &quot;tree_type&quot;. Because P&gt;Q&gt;=1 the values fall in the eighth of the plane below the X=Y diagonal,</p>

<pre>    tree_type =&gt; &quot;UAD&quot;, coordinates =&gt; &quot;PQ&quot;
     10 |                                                   9842
      9 |                                              3281
      8 |                                         1094        23
      7 |                                     365        32
      6 |                                122                  38
      5 |                            41         8
      4 |                       14        11        12        15
      3 |                   5                   6        16
      2 |              2         3         7        10        22
      1 |         1         4        13        40       121
    Y=0 |
        +--------------------------------------------------------
        X=0  1    2    3    4    5    6    7    8    9   10   11
</pre>
<p>The diagonal N=1,2,5,14,41,etc is P=Q+1 as per &quot;U Repeatedly&quot; above.</p>
<p>The one-to-one correspondence between P,Q and A,B means all tree types visit all P,Q pairs, so all X,Y with no common factor and one odd one even. There's other ways to iterate through such coprime pairs and any such method would generate Pythagorean triples too, in a different order from the trees here.</p>
<p>The letters P and Q here are a little bit arbitrary. This parameterization is often written m,n or u,v but don't want &quot;n&quot; to be confused that with N point numbering or &quot;u&quot; to be confused with the U matrix (leg &quot;A&quot; is already too close to matrix &quot;A&quot;!).</p> <h3>SM Coordinates</h3>
<p>Option &quot;coordinates =&gt; 'SM'&quot; gives the small and medium legs from each triple as X=small,Y=medium. This is like &quot;AB&quot; except that if A&gt;B then they're swapped to X=B,Y=A so X&lt;Y always. The effect is to mirror the AB points below the X=Y diagonal up to the upper half quadrant,</p>

<pre>    coordinates =&gt; &quot;SM&quot;
     91 |                                16
     84 |        122
        |                     8
        |                    10
     72 |                                  12
        |
        |
     60 |       41 40
        |                  11
     55 |                          6
        |
        |                7
     40 |      14
        |
     35 |        13
        |
     24 |     5
     21 |            3
        |
     12 |    2 4
        |
    Y=4 |   1
        |
        +----------------------------------------
          X=3  8     20     33     48      60 65
</pre> <h3>SC Coordinates</h3>
<p>Option &quot;coordinates =&gt; 'SC'&quot; gives the small leg and hypotenuse from each triple,</p>

<pre>    coordinates =&gt; &quot;SC&quot;
     85 |        122         10
        |
        |
     73 |                          6
        |
        |          40      11
     61 |       41
        |
     53 |                7
        |
        |
     41 |      14
     37 |        13
        |
        |            3
     25 |     5
        |
        |      4
     13 |    2
        |
    Y=5 |   1
        |
        +-----------------------------
          X=3  8     20     33     48
</pre>
<p>The points are all X &lt; <b>sqrt</b>(2)*Y since with X as the smaller leg must have X^2 &lt; Y^2/2 so X &lt; Y*1/<b>sqrt</b>(2).</p> <h3>MC Coordinates</h3>
<p>Option &quot;coordinates =&gt; 'MC'&quot; gives the medium leg and hypotenuse from each triple,</p>

<pre>    coordinates =&gt; &quot;MC&quot;
     65 |                             11 40
     61 |                               41
        |
     53 |                       7
        |
        |
     41 |                     14
     37 |                  13
        |
     29 |           3
     25 |             5
        |
     17 |        4
     13 |       2
        |
    Y=5 |   1
        |
        +-----------------------------------
          X=4   15   24    35 40      56 63
</pre>
<p>The points are in a wedge <b>sqrt</b>(2)*Y &lt; X &lt; Y. X is the bigger leg and X^2 &gt; Y^2/2 so X &gt; Y*1/<b>sqrt</b>(2).</p> <h3>UAD Coordinates AB, AC, PQ -- Turn Right</h3>
<p>In the UAD tree with coordinates AB, AC or PQ the path always turns to the right. For example in AB coordinates at N=2 the path turns to the right to go towards N=3.</p>

<pre>    coordinates =&gt; &quot;AB&quot;
    20 |                      3           N    X,Y
       |                                 --   ------
    12 |      2                           1    3,4
       |                                  2    5,12
       |                                  3   21,20
     4 |    1
       |                               turn towards the
       +-------------------------        right at N=2
            3 5              21
</pre>
<p>This can be proved from the transformations applied to seven cases, a triplet U,A,D, then four crossing a gap within a level, then two wrapping around at the end of a level. The initial N=1,2,3 can be treated as a wrap-around from the end of depth=0 (the last case D to U,A).</p>

<pre>    U              triplet U,A,D
    A
    D
    U.D^k.A        crossing A,D to U
    U.D^k.D        across U-&gt;A gap
    A.U^k.U         k&gt;=0
    A.D^k.A        crossing A,D to U
    A.D^k.D        across A-&gt;D gap
    D.U^k.U         k&gt;=0
    U.D^k.D        crossing D to U,A
    U.U^k.U        across U-&gt;A gap
    A.U^k.A         k&gt;=0
    A.D^k.D        crossing D to U,A
    A.U^k.U        across A-&gt;D gap
    D.U^k.A         k&gt;=0
    D^k    .A      wraparound A,D to U
    D^k    .D       k&gt;=0
    U^(k+1).U
    D^k            wraparound D to U,A
    U^k.U           k&gt;=0
    U^k.A           (k=0 is initial N=1,N=2,N=3 for none,U,A)
</pre>
<p>The powers U^k and D^k are an arbitrary number of descents U or D. In P,Q coordinates, these powers are</p>

<pre>    U^k    P,Q   -&gt;  (k+1)*P-k*Q, k*P-(k-1)*Q
    D^k    P,Q   -&gt;  P+2k*Q, Q
</pre>
<p>For AC coordinates, squaring to stretch to P^2,Q^2 doesn't change the turns. Then a rotate by -45 degrees to A=P^2-Q^2, C=P^2+Q^2 also doesn't change the turns.</p> <h3>UAD Coordinates BC -- Turn Left</h3>
<p>In the UAD tree with coordinates BC the path always turns to the left. For example in BC coordinates at N=2 the path turns to the right to go towards N=3.</p>

<pre>    coordinates =&gt; &quot;BC&quot;
    29 |           3                N    X,Y
       |                           --   ------
       |                            1    4,5
       |                            2   12,13
    13 |       2                    3   20,29
       |
     5 |   1                     turn towards the
       |                           left at N=2
       +---------------
           4  12   20
</pre>
<p>As per above, A,C turns to the right, which squared is A^2,C^2 to the right too, which equals C^2-B^2,C^2. Negating the X coordinate to B^2-C^2,C^2 mirrors to be a left turn always, and addition shearing to X+Y,Y doesn't change that, giving B^2,C^2 always left and so B,C always left.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::PythagoreanTree-&gt;new ()&quot;</dt> 
 
<dt>&quot;$path = Math::PlanePath::PythagoreanTree-&gt;new (tree_type =&gt; $str, coordinates =&gt; $str)&quot;</dt> 
<dd>Create and return a new path object. The &quot;tree_type&quot; option can be  <pre>    &quot;UAD&quot;         (the default)
    &quot;UArD&quot;        UAD with Gray code reflections
    &quot;FB&quot;
    &quot;UMT&quot;
    </pre> <p>The &quot;coordinates&quot; option can be</p>  <pre>    &quot;AB&quot;     odd, even legs     (the default)
    &quot;AC&quot;     odd leg, hypotenuse
    &quot;BC&quot;     even leg, hypotenuse
    &quot;PQ&quot;
    &quot;SM&quot;     small, medium legs
    &quot;SC&quot;     small leg, hypotenuse
    &quot;MC&quot;     medium leg, hypotenuse
    </pre> <p>The &quot;digit_order&quot; option can be</p>  <pre>    &quot;HtoL&quot;   high to low (the default)
    &quot;LtoH&quot;   low to high (the default)
    </pre> </dd> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return 1, the first N in the path.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 1 and if &quot;$n&lt;1&quot; then the return is an empty list.</dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the point number for coordinates &quot;$x,$y&quot;. If there's nothing at &quot;$x,$y&quot; then return &quot;undef&quot;. <p>The return is &quot;undef&quot; if &quot;$x,$y&quot; is not a primitive Pythagorean triple, per the &quot;coordinates&quot; option.</p> </dd> 
<dt>&quot;$rsquared = $path-&gt;n_to_radius ($n)&quot;</dt> 
<dd>Return the radial distance R=sqrt(X^2+Y^2) of point $n. If there's no point $n then return &quot;undef&quot;. <p>For coordinates=AB or SM, this is the hypotenuse C and therefore an integer, for integer $n.</p> </dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>Return a range of N values which occur in a rectangle with corners at $x1,$y1 and $x2,$y2. The range is inclusive. <p>Both trees go off into large X,Y coordinates while yet to finish values close to the origin which means the N range for a rectangle can be quite large. For UAD, $n_hi is roughly &quot;3^max(x/2)&quot;, or for FB smaller at roughly &quot;3^log2(x)&quot;.</p> </dd>
</dl> <h3>Descriptive Methods</h3>
<dl> 
<dt>&quot;$x = $path-&gt;x_minimum()&quot;</dt> 
 
<dt>&quot;$y = $path-&gt;y_minimum()&quot;</dt> 
<dd>Return the minimum X or Y occurring in the path. The value goes according to the &quot;coordinates&quot; option,  <pre>    coordinate    minimum
    ----------    -------
        A,S          3
        B,M          4
         C           5
         P           2
         Q           1
    </pre> </dd>
</dl> <h3>Tree Methods</h3>
<p>Each point has 3 children, so the path is a complete ternary tree.</p>
<dl> 
<dt>&quot;@n_children = $path-&gt;tree_n_children($n)&quot;</dt> 
<dd>Return the three children of $n, or an empty list if &quot;$n &lt; 1&quot; (ie. before the start of the path). <p>This is simply &quot;3*$n-1, 3*$n, 3*$n+1&quot;. This is appending an extra ternary digit 0, 1 or 2 to the mixed-radix form for N described above. Or staying all in ternary then appending to N+1 rather than N and adjusting back.</p> </dd> 
<dt>&quot;$num = $path-&gt;tree_n_num_children($n)&quot;</dt> 
<dd>Return 3, since every node has three children, or return &quot;undef&quot; if &quot;$n&lt;1&quot; (ie. before the start of the path).</dd> 
<dt>&quot;$n_parent = $path-&gt;tree_n_parent($n)&quot;</dt> 
<dd>Return the parent node of $n, or &quot;undef&quot; if &quot;$n &lt;= 1&quot; (the top of the tree). <p>This is simply &quot;floor(($n+1)/3)&quot;, reversing the &quot;tree_n_children()&quot; calculation above.</p> </dd> 
<dt>&quot;$depth = $path-&gt;tree_n_to_depth($n)&quot;</dt> 
<dd>Return the depth of node $n, or &quot;undef&quot; if there's no point $n. The top of the tree at N=1 is depth=0, then its children depth=1, etc. <p>The structure of the tree with 3 nodes per point means the depth is floor(log3(2N-1)), so for example N=5 through N=13 all have depth=2.</p> </dd> 
<dt>&quot;$n = $path-&gt;tree_depth_to_n($depth)&quot;</dt> 
 
<dt>&quot;$n = $path-&gt;tree_depth_to_n_end($depth)&quot;</dt> 
<dd>Return the first or last N at tree level $depth in the path, or &quot;undef&quot; if nothing at that depth or not a tree. The top of the tree is depth=0.</dd>
</dl> <h3>Tree Descriptive Methods</h3>
<dl> 
<dt>&quot;$num = $path-&gt;tree_num_children_minimum()&quot;</dt> 
 
<dt>&quot;$num = $path-&gt;tree_num_children_maximum()&quot;</dt> 
<dd>Return 3 since every node has 3 children, making that both the minimum and maximum.</dd> 
<dt>&quot;$bool = $path-&gt;tree_any_leaf()&quot;</dt> 
<dd>Return false, since there are no leaf nodes in the tree.</dd>
</dl> <h2>FORMULAS</h2> <h3>UAD Matrices</h3>
<p>Internally the code uses P,Q and calculates A,B at the end as necessary. The UAD transformations in P,Q coordinates are</p>

<pre>    U     P -&gt; 2P-Q            ( 2 -1 )
          Q -&gt; P               ( 1  0 )
    A     P -&gt; 2P+Q            ( 2  1 )
          Q -&gt; P               ( 1  0 )
    D     P -&gt; P+2Q            ( 1  2 )
          Q -&gt; Q unchanged     ( 0  1 )
</pre>
<p>The advantage of P,Q for the calculation is that it's 2 values instead of 3. The transformations can be written with the 2x2 matrices shown, but explicit steps are enough for the code.</p>
<p>Repeatedly applying &quot;U&quot; gives</p>

<pre>    U       2P-Q, P
    U^2     3P-2Q, 2P-Q
    U^3     4P-3Q, 3P-2Q
    ...
    U^k     (k+1)P-kQ, kP-(k-1)Q
          = P+k(P-Q),  Q+k*(P-Q)
</pre>
<p>If there's a run of k many high zeros in the Nrem = N-Nrow position in the level then they can be applied to the initial P=2,Q=1 as</p>

<pre>    U^k    P=k+2, Q=k+1       start for k high zeros
</pre> <h3>FB Transformations</h3>
<p>The FB tree is calculated in P,Q and converted to A,B at the end as necessary. Its three transformations are</p>

<pre>    M1     P -&gt; P+Q         ( 1  1 )
           Q -&gt; 2Q          ( 0  2 )
    M2     P -&gt; 2P          ( 2  0 )
           Q -&gt; P-Q         ( 1 -1 )
    M3     P -&gt; 2P          ( 2  0 )
           Q -&gt; P+Q         ( 1  1 )
</pre>
<p>Price's paper shows rearrangements of a set of four values q',q,p,p'. Just the p and q are enough for the calculation. The set of four has some attractive geometric interpretations though.</p> <h3>X,Y to N -- UAD</h3>
<p>&quot;xy_to_n()&quot; works in P,Q coordinates. An A,B or other input is converted to P,Q per the formulas in &quot;PQ Coordinates&quot; above. P,Q can be reversed up the UAD tree to its parent point</p>

<pre>    if P &gt; 3Q    reverse &quot;D&quot;   P -&gt; P-2Q
                  digit=2      Q -&gt; unchanged
    if P &gt; 2Q    reverse &quot;A&quot;   P -&gt; Q
                  digit=1      Q -&gt; P-2Q
    otherwise    reverse &quot;U&quot;   P -&gt; Q
                  digit=0      Q -&gt; 2Q-P
</pre>
<p>This gives a ternary digit 2, 1, 0 respectively from low to high. Those plus a high &quot;1&quot; bit make N. The number of steps is the &quot;depth&quot; level.</p>
<p>If at any stage P,Q doesn't satisfy P&gt;Q&gt;=1, one odd, the other even, then it means the original point, however it was converted, was not a primitive triple. For a primitive triple the endpoint is always P=2,Q=1.</p>
<p>The conditions P&gt;3Q or P&gt;2Q work because each matrix sends its parent P,Q to one of three disjoint regions,</p>

<pre>     Q                  P=Q                    P=2Q                P=3Q
     |                    *       U         ----     A        ++++++
     |                  *               ----            ++++++
     |                *             ----          ++++++
     |              *           ----        ++++++
     |            *         ----      ++++++
     |          *       ----    ++++++
     |        *     ----  ++++++                     D
     |      *   ----++++++
     |    * ----++++
     |  ----++
     |
     +------------------------------------------------- P
</pre>
<p>So U is the upper wedge, A the middle, and D the lower. The parent P,Q can be anywhere in P&gt;Q&gt;=1, the matrices always map to these regions.</p> <h3>X,Y to N -- FB</h3>
<p>After converting to P,Q as necessary, a P,Q point can be reversed up the FB tree to its parent</p>

<pre>    if P odd     reverse M1    P -&gt; P-Q
    (Q even)                   Q -&gt; Q/2
    if P &gt; 2Q    reverse M2    P -&gt; P/2
    (P even)                   Q -&gt; P/2 - Q
    otherwise    reverse M3    P -&gt; P/2
    (P even)                   Q -&gt; Q - P/2
</pre>
<p>This is a little like the binary greatest common divisor algorithm, but designed for one value odd and the other even. Like the UAD ascent above, if at any stage P,Q doesn't satisfy P&gt;Q&gt;=1, one odd, the other even, then the initial point wasn't a primitive triple.</p>
<p>The M1 reversal works because M1 sends any parent P,Q to a child which has P odd. All odd P,Q come from M1. The M2 and M3 always make children with P even. Those children are divided between two disjoint regions above and below the line P=2Q.</p>

<pre>     Q                  P=Q                     P=2Q
     |                    *     M3 P=even   ----
     |                  *               ----
     |                *             ----
     |              *           ----
     |            *         ----              M2 P=even
     |          *       ----
     |        *     ----
     |      *   ----
     |    * ----                 M1 P=odd anywhere
     |  ----
     |
     +------------------------------------------------- P
</pre> <h3>X,Y to N -- UMT</h3>
<p>After converting to P,Q as necessary, a P,Q point can be reversed up the UMT tree to its parent</p>

<pre>    if P &gt; 2Q    reverse &quot;U&quot;     P -&gt; Q
                  digit=0        Q -&gt; 2Q-P
    if P even    reverse &quot;M2&quot;    P -&gt; P/2
    (Q odd)                      Q -&gt; P/2 - Q
    otherwise    reverse &quot;T&quot;     P -&gt; P - 3 * Q/2
    (Q even)                     Q -&gt; Q/2
</pre>
<p>These reversals work because U sends any parent P,Q to a child P&gt;2Q whereas the M2 and T go below that line. M2 and T are distinguished by M2 giving P even whereas T gives P odd.</p>

<pre>     Q                  P=Q                     P=2Q
     |                    *       U         ----
     |                  *               ----
     |                *             ----
     |              *           ----
     |            *         ----        M2 for P=even
     |          *       ----             T for P=odd
     |        *     ----
     |      *   ----
     |    * ----
     |  ----
     |
     +------------------------------------------------- P
</pre> <h3>Rectangle to N Range -- UAD</h3>
<p>For the UAD tree, the smallest A,B within each level is found at the topmost &quot;U&quot; steps for the smallest A or the bottom-most &quot;D&quot; steps for the smallest B. For example in the table above of level=2 N=5..13 the smallest A is the top A=7,B=24, and the smallest B is in the bottom A=35,B=12. In general</p>

<pre>    Amin = 2*level + 1
    Bmin = 4*level
</pre>
<p>In P,Q coordinates the same topmost line is the smallest P and bottom-most the smallest Q. The values are</p>

<pre>    Pmin = level+1
    Qmin = 1
</pre>
<p>The fixed Q=1 arises from the way the &quot;D&quot; transformation sends Q-&gt;Q unchanged, so every level includes a Q=1. This means if you ask what range of N is needed to cover all Q &lt; someQ then there isn't one, only a P &lt; someP has an N to go up to.</p> <h3>Rectangle to N Range -- FB</h3>
<p>For the FB tree, the smallest A,B within each level is found in the topmost two final positions. For example in the table above of level=2 N=5..13 the smallest A is in the top A=9,B=40, and the smallest B is in the next row A=35,B=12. In general,</p>

<pre>    Amin = 2^level + 1
    Bmin = 2^level + 4
</pre>
<p>In P,Q coordinates a Q=1 is found in that second row which is the minimum B, and the smallest P is found by taking M1 steps half-way then a M2 step, then M1 steps for the balance. This is a slightly complicated</p>

<pre>    Pmin = /  3*2^(k-1) + 1    if even level = 2*k
           \  2^(k+1) + 1      if odd level = 2*k+1
    Q = 1
</pre>
<p>The fixed Q=1 arises from the M1 steps giving</p>

<pre>    P = 2 + 1+2+4+8+...+2^(level-2)
      = 2 + 2^(level-1) - 1
      = 2^(level-1) + 1
    Q = 2^(level-1)
    followed by M2 step
    Q -&gt; P-Q
         = 1
</pre>
<p>As for the UAD above this means small Q's always remain no matter how big N gets, only a P range determines an N range.</p> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include,</p>

<p>&lt;http://oeis.org/A007051&gt; (etc)</p>

<pre>    A007051   N start of depth=n, (3^n+1)/2, ie. tree_depth_to_n()
    A003462   N end of depth=n-1, (3^n-1)/2, ie. tree_depth_to_n_end()
    A000244   N of row middle line, 3^n
    A058529   possible values taken by abs(A-B),
                being integers with all prime factors == +/-1 mod 8
    UAD Tree HtoL
      A321768    leg A
      A321769    leg B
      A321770    hypot C
      A321782    P (and the same for LtoH)
      A321783    Q
      A321784    P+Q
      A321785    P-Q
    UAD Tree
      A001542    row total p    (even Pells)
      A001653    row total q    (odd Pells)
      A001541    row total p + total q
      A002315    row total p - total q
    &quot;U&quot; repeatedly
      A046092    leg B, 2n(n+1) = 4*triangular numbers
      A099776    \ hypot C, being 2n(n+1)+1
      A001844    /  which is the &quot;centred squares&quot;
    &quot;A&quot; repeatedly
      A046727    \ leg A
      A084159    /   &quot;Pell oblongs&quot;
      A046729    leg B
      A001653    hypot C, numbers n where 2*n^2-1 is square
      A000129    P and Q, the Pell numbers
      A001652    leg S, the smaller
      A046090    leg M, the bigger
    &quot;D&quot; repeatedly
      A000466    leg A, being 4*n^2-1 for n&gt;=1
    &quot;M1&quot; repeatedly
      A028403    leg B,   binary 10..010..000
      A007582    leg B/4, binary 10..010..0
      A085601    hypot C,   binary 10..010..001
    &quot;M2&quot; repeatedly
      A015249    \ leg A, binary 111000111000...
      A084152    |
      A084175    /
      A054881    leg B, binary 1010..1010000..00
    &quot;M3&quot; repeatedly
      A106624    P,Q pairs, 2^k-1,2^k
    &quot;T&quot; repeatedly
      A134057    leg A, binomial(2^n-1,2)
                   binary 111..11101000..0001
      A093357    leg B, binary 10111..111000..000
      A052940    \
      A055010    |  P, 3*2^n-1
      A083329    |    binary 10111..111
      A153893    /
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::Hypot, Math::PlanePath::RationalsTree, Math::PlanePath::CoprimeColumns</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
