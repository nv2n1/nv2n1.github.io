---
title: "Math::PlanePath(3)"
name: "math-planepath"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath/"
description: "Math::PlanePath – points on a path through the 2-D plane"
---

<p>Math::PlanePath -- points on a path through the 2-D plane</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath;
 # only a base class, see the subclasses for actual operation</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for some mathematical paths which map an integer position $n to and from coordinates &quot;$x,$y&quot; in the 2D plane.</p>
<p>The current classes include the following. The intention is that any &quot;Math::PlanePath::Something&quot; is a PlanePath, and supporting base classes or related things are further down like &quot;Math::PlanePath::Base::Xyzzy&quot;.</p>

<pre>    SquareSpiral           four-sided spiral
    PyramidSpiral          square base pyramid
    TriangleSpiral         equilateral triangle spiral
    TriangleSpiralSkewed   equilateral skewed for compactness
    DiamondSpiral          four-sided spiral, looping faster
    PentSpiral             five-sided spiral
    PentSpiralSkewed       five-sided spiral, compact
    HexSpiral              six-sided spiral
    HexSpiralSkewed        six-sided spiral skewed for compactness
    HeptSpiralSkewed       seven-sided spiral, compact
    AnvilSpiral            anvil shape
    OctagramSpiral         eight pointed star
    KnightSpiral           an infinite knight's tour
    CretanLabyrinth        7-circuit extended infinitely
    SquareArms             four-arm square spiral
    DiamondArms            four-arm diamond spiral
    AztecDiamondRings      four-sided rings
    HexArms                six-arm hexagonal spiral
    GreekKeySpiral         square spiral with Greek key motif
    MPeaks                 &quot;M&quot; shape layers
    SacksSpiral            quadratic on an Archimedean spiral
    VogelFloret            seeds in a sunflower
    TheodorusSpiral        unit steps at right angles
    ArchimedeanChords      unit chords on an Archimedean spiral
    MultipleRings          concentric circles
    PixelRings             concentric rings of midpoint pixels
    FilledRings            concentric rings of pixels
    Hypot                  points by distance
    HypotOctant            first octant points by distance
    TriangularHypot        points by triangular distance
    PythagoreanTree        X^2+Y^2=Z^2 by trees
    PeanoCurve             3x3 self-similar quadrant
    PeanoDiagonals         across unit squares
    WunderlichSerpentine   transpose parts of PeanoCurve
    HilbertCurve           2x2 self-similar quadrant
    HilbertSides           along sides of unit squares
    HilbertSpiral          2x2 self-similar whole-plane
    ZOrderCurve            replicating Z shapes
    GrayCode               Gray code splits
    WunderlichMeander      3x3 &quot;R&quot; pattern quadrant
    BetaOmega              2x2 self-similar half-plane
    AR2W2Curve             2x2 self-similar of four parts
    KochelCurve            3x3 self-similar of two parts
    DekkingCurve           5x5 self-similar, edges
    DekkingCentres         5x5 self-similar, centres
    CincoCurve             5x5 self-similar
    ImaginaryBase          replicate in four directions
    ImaginaryHalf          half-plane replicate three directions
    CubicBase              replicate in three directions
    SquareReplicate        3x3 replicating squares
    CornerReplicate        2x2 replicating &quot;U&quot;
    LTiling                self-similar L shapes
    DigitGroups            digits grouped by zeros
    FibonacciWordFractal   turns by Fibonacci word bits
    Flowsnake              self-similar hexagonal tile traversal
    FlowsnakeCentres         likewise but centres of hexagons
    GosperReplicate        self-similar hexagonal tiling
    GosperIslands          concentric island rings
    GosperSide             single side or radial
    QuintetCurve           self-similar &quot;+&quot; traversal
    QuintetCentres           likewise but centres of squares
    QuintetReplicate       self-similar &quot;+&quot; tiling
    DragonCurve            paper folding
    DragonRounded          paper folding rounded corners
    DragonMidpoint         paper folding segment midpoints
    AlternatePaper         alternating direction folding
    AlternatePaperMidpoint alternating direction folding, midpoints
    TerdragonCurve         ternary dragon
    TerdragonRounded       ternary dragon rounded corners
    TerdragonMidpoint      ternary dragon segment midpoints
    AlternateTerdragon     alternate ternary dragon
    R5DragonCurve          radix-5 dragon curve
    R5DragonMidpoint       radix-5 dragon curve midpoints
    CCurve                 &quot;C&quot; curve
    ComplexPlus            base i+realpart
    ComplexMinus           base i-realpart, including twindragon
    ComplexRevolving       revolving base i+1
    SierpinskiCurve        self-similar right-triangles
    SierpinskiCurveStair   self-similar right-triangles, stair-step
    HIndexing              self-similar right-triangles, squared up
    KochCurve              replicating triangular notches
    KochPeaks              two replicating notches
    KochSnowflakes         concentric notched 3-sided rings
    KochSquareflakes       concentric notched 4-sided rings
    QuadricCurve           eight segment zig-zag
    QuadricIslands           rings of those zig-zags
    SierpinskiTriangle     self-similar triangle by rows
    SierpinskiArrowhead    self-similar triangle connectedly
    SierpinskiArrowheadCentres  likewise but centres of triangles
    Rows                   fixed-width rows
    Columns                fixed-height columns
    Diagonals              diagonals between X and Y axes
    DiagonalsAlternating   diagonals Y to X and back again
    DiagonalsOctant        diagonals between Y axis and X=Y centre
    Staircase              stairs down from the Y to X axes
    StaircaseAlternating   stairs Y to X and back again
    Corner                 expanding stripes around a corner
    CornerAlternating      expanding up and down around a corner
    PyramidRows            expanding stacked rows pyramid
    PyramidSides           along the sides of a 45-degree pyramid
    CellularRule           cellular automaton by rule number
    CellularRule54         cellular automaton rows pattern
    CellularRule57         cellular automaton (rule 99 mirror too)
    CellularRule190        cellular automaton (rule 246 mirror too)
    UlamWarburton          cellular automaton diamonds
    UlamWarburtonQuarter   cellular automaton quarter-plane
    DiagonalRationals      rationals X/Y by diagonals
    FactorRationals        rationals X/Y by prime factorization
    GcdRationals           rationals X/Y by rows with GCD integer
    RationalsTree          rationals X/Y by tree
    FractionsTree          fractions 0&lt;X/Y&lt;1 by tree
    ChanTree               rationals X/Y multi-child tree
    CfracDigits            continued fraction 0&lt;X/Y&lt;1 by digits
    CoprimeColumns         coprime X,Y
    DivisibleColumns       X divisible by Y
    WythoffArray           Fibonacci recurrences
    WythoffPreliminaryTriangle
    PowerArray             powers in rows
    File                   points from a disk file
</pre>
<p>And in the separate Math-PlanePath-Toothpick distribution</p>

<pre>    ToothpickTree          pattern of toothpicks
    ToothpickReplicate     same by replication rather than tree
    ToothpickUpist         toothpicks only growing upwards
    ToothpickSpiral        toothpicks around the origin
    LCornerTree            L-shape corner growth
    LCornerReplicate       same by replication rather than tree
    OneOfEight
    HTree                  H shapes replicated
</pre>
<p>The paths are object oriented to allow parameters, though many have none. See &quot;examples/numbers.pl&quot; in the Math-PlanePath sources for a sample printout of numbers from selected paths or all paths.</p> <h3>Number Types</h3>
<p>The $n and &quot;$x,$y&quot; parameters can be either integers or floating point. The paths are meant to do something sensible with fractions but expect round-off for big floating point exponents.</p>
<p>Floating point infinities (when available) give NaN or infinite returns of some kind (some unspecified kind as yet). &quot;n_to_xy()&quot; on negative infinity is an empty return the same as other negative $n.</p>
<p>Floating point NaNs (when available) give NaN, infinite, or empty/undef returns, but again of some unspecified kind as yet.</p>
<p>Most of the classes can operate on overloaded number types as inputs and give corresponding outputs.</p>

<pre>    Math::BigInt        maybe perl 5.8 up for ** operator
    Math::BigRat
    Math::BigFloat
    Number::Fraction    1.14 or higher for abs()
</pre>
<p>A few classes might truncate a bignum or a fraction to a float as yet. In general the intention is to make the calculations generic enough to act on any sensible number type. Recent enough versions of the bignum modules might be required, perhaps &quot;BigInt&quot; of Perl 5.8 or higher for &quot;**&quot; exponentiation operator.</p>
<p>For reference, an &quot;undef&quot; input as $n, $x, $y, etc, is designed to provoke an uninitialized value warning when warnings are enabled. Perhaps that will change, but the warning at least prevents bad inputs going unnoticed.</p> <h2>FUNCTIONS</h2>
<p>In the following &quot;Foo&quot; is one of the various subclasses, see the list above and under &quot;SEE ALSO&quot;.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;$path = Math::PlanePath::Foo-&gt;new (key=&gt;value, ...)&quot;</dt> 
<dd>Create and return a new path object. Optional key/value parameters may control aspects of the object.</dd>
</dl> <h3>Coordinate Methods</h3>
<dl> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return X,Y coordinates of point $n on the path. If there's no point $n then the return is an empty list. For example  <pre>    my ($x,$y) = $path-&gt;n_to_xy (-123)
      or next;   # no negatives in $path
    </pre> <p>Paths start from &quot;$path-&gt;n_start()&quot; below, though some will give a position for N=0 or N=-0.5 too.</p> </dd> 
<dt>&quot;($dx,$dy) = $path-&gt;n_to_dxdy ($n)&quot;</dt> 
<dd>Return the change in X and Y going from point $n to point &quot;$n+1&quot;, or for paths with multiple arms from $n to &quot;$n+$arms_count&quot; (thus advancing one point along the arm of $n).  <pre>    +  $n+1 == $next_x,$next_y
    ^
    |
    |                    $dx = $next_x - $x
    +  $n == $x,$y       $dy = $next_y - $y
    </pre> <p>$n can be fractional and in that case the dX,dY is from that fractional $n position to &quot;$n+1&quot; (or &quot;$n+$arms&quot;).</p>  <pre>           frac $n+1 == $next_x,$next_y
                v
    integer *---+----
            |  /
            | /
            |/                 $dx = $next_x - $x
       frac +  $n == $x,$y     $dy = $next_y - $y
            |
    integer *
    </pre> <p>In both cases &quot;n_to_dxdy()&quot; is the difference &quot;$dx=$next_x-$x, $dy=$next_y-$y&quot;. Currently for most paths it's merely two &quot;n_to_xy()&quot; calls to calculate the two points, but some paths can calculate a dX,dY with a little less work.</p> </dd> 
<dt>&quot;$rsquared = $path-&gt;n_to_radius ($n)&quot;</dt> 
 
<dt>&quot;$rsquared = $path-&gt;n_to_rsquared ($n)&quot;</dt> 
<dd>Return the radial distance R=sqrt(X^2+Y^2) of point $n, or the radius squared R^2=X^2+Y^2. If there's no point $n then the return is &quot;undef&quot;. <p>For a few paths, these might be calculated with less work than &quot;n_to_xy()&quot;. For example the &quot;SacksSpiral&quot; is simply R^2=N, or the &quot;MultipleRings&quot; path with its default step=6 has an integer radius for integer $n whereas &quot;$x,$y&quot; are fractional (and so inexact).</p> </dd> 
<dt>&quot;$n = $path-&gt;xy_to_n ($x,$y)&quot;</dt> 
<dd>Return the N point number at coordinates &quot;$x,$y&quot;. If there's nothing at &quot;$x,$y&quot; then return &quot;undef&quot;.  <pre>    my $n = $path-&gt;xy_to_n(20,20);
    if (! defined $n) {
      next;   # nothing at this X,Y
    }
    </pre> <p>$x and $y can be fractional and the path classes will give an integer $n which contains &quot;$x,$y&quot; within a unit square, circle, or intended figure centred on the integer $n.</p> <p>For paths which completely fill the plane there's always an $n to return, but for the spread-out paths an &quot;$x,$y&quot; position may fall in between (no $n close enough) and give &quot;undef&quot;.</p> </dd> 
<dt>&quot;@n_list = $path-&gt;xy_to_n_list ($x,$y)&quot;</dt> 
<dd>Return a list of N point numbers at coordinates &quot;$x,$y&quot;. If there's nothing at &quot;$x,$y&quot; then return an empty list.  <pre>    my @n_list = $path-&gt;xy_to_n(20,20);
    </pre> <p>Most paths have just a single N for a given X,Y but some such as &quot;DragonCurve&quot; and &quot;TerdragonCurve&quot; have multiple N's and this method returns all of them.</p> <p>Currently all paths have a finite number of N at a given location. It's unspecified what might happen for an infinite list, if that ever occurred.</p> </dd> 
<dt>&quot;@n_list = $path-&gt;n_to_n_list ($n)&quot;</dt> 
<dd>Return a list of all N point numbers at the location of $n. This is equivalent to &quot;xy_to_n_list(n_to_xy($n))&quot;. <p>The return list includes $n itself. If there is no $n in the path then return an empty list.</p> <p>This function is convenient for paths like &quot;DragonCurve&quot; or &quot;TerdragonCurve&quot; with double or triple visited points so an N may have other N at the same location.</p> </dd> 
<dt>&quot;$bool = $path-&gt;xy_is_visited ($x,$y)&quot;</dt> 
<dd>Return true if &quot;$x,$y&quot; is visited. This is equivalent to  <pre>    defined($path-&gt;xy_to_n($x,$y))
    </pre> <p>Some paths cover the plane and for them &quot;xy_is_visited()&quot; is always true. For others it might be less work to test a point than to calculate its $n.</p> </dd> 
<dt>&quot;$n = $path-&gt;xyxy_to_n($x1,$y1, $x2,$y2)&quot;</dt> 
 
<dt>&quot;$n = $path-&gt;xyxy_to_n_either($x1,$y1, $x2,$y2)&quot;</dt> 
 
<dt>&quot;@n_list = $path-&gt;xyxy_to_n_list($x1,$y1, $x2,$y2)&quot;</dt> 
 
<dt>&quot;@n_list = $path-&gt;xyxy_to_n_list_either($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>Return &lt;$n&gt; which goes from &quot;$x1,$y1&quot; to &quot;$x2,$y2&quot;. &lt;$n&gt; is at &quot;$x1,$y1&quot; and &quot;$n+1&quot; is at &quot;$x2,$y2&quot;, or for a multi-arm path &quot;$n+$arms&quot;, so a step along the same arm. If there's no such $n then return &quot;undef&quot;. <p>The &quot;either()&quot; forms allow &lt;$n&gt; in either direction, so &quot;$x1,$y1&quot; to &quot;$x2,$y2&quot; or the other way &quot;$x2,$y2&quot; to &quot;$x1,$y1&quot;.</p> <p>The &quot;n_list()&quot; forms return a list of all $n going between &quot;$x1,$y1&quot; and &quot;$x2,$y2&quot;. For example in &quot;Math::PlanePath::CCurve&quot; some segments are traversed twice, once in each direction.</p> <p>The possible N values at each X,Y are determined the same way as for &quot;xy_to_n()&quot;.</p> </dd> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;rect_to_n_range ($x1,$y1, $x2,$y2)&quot;</dt> 
<dd>Return a range of N values covering the rectangle with corners at $x1,$y1 and $x2,$y2. The range is inclusive. For example,  <pre>     my ($n_lo, $n_hi) = $path-&gt;rect_to_n_range (-5,-5, 5,5);
     foreach my $n ($n_lo .. $n_hi) {
       my ($x, $y) = $path-&gt;n_to_xy($n) or next;
       print &quot;$n  $x,$y&quot;;
     }
    </pre> <p>The return might be an over-estimate of the N range required to cover the rectangle. Even if the range is exact, the nature of the path may mean many points between $n_lo and $n_hi are outside the rectangle. But the range is at least a lower and upper bound on the N values which occur in the rectangle. Classes which guarantee an exact lo/hi say so in their docs.</p> <p>$n_hi is usually no more than an extra partial row, revolution, or self-similar level. $n_lo might be merely the starting &quot;$path-&gt;n_start()&quot;, which is fine if the origin is in the desired rectangle but away from the origin could actually start higher.</p> <p>$x1,$y1 and $x2,$y2 can be fractional. If they partly overlap some N figures then those N's are included in the return.</p> <p>If there's no points in the rectangle then the return can be a &quot;crossed&quot; range like &quot;$n_lo=1&quot;, &quot;$n_hi=0&quot; (which makes a &quot;foreach&quot; do no loops). But &quot;rect_to_n_range()&quot; may not always notice there's no points in the rectangle and might instead return an over-estimate.</p> </dd>
</dl> <h3>Descriptive Methods</h3>
<dl> 
<dt>&quot;$n = $path-&gt;n_start()&quot;</dt> 
<dd>Return the first N in the path. The start is usually either 0 or 1 according to what is most natural for the path. Some paths have an &quot;n_start&quot; parameter to control the numbering. <p>Some classes have secret dubious undocumented support for N values below this start (zero or negative), but &quot;n_start()&quot; is the intended starting point.</p> </dd> 
<dt>&quot;$f = $path-&gt;n_frac_discontinuity()&quot;</dt> 
<dd>Return the fraction of N at which there may be discontinuities in the path. For example if there's a jump in the coordinates between N=7.4999 and N=7.5 then the returned $f is 0.5. Or $f is 0 if there's a discontinuity between 6.999 and 7.0. <p>If there's no discontinuities in the path then the return is &quot;undef&quot;. That means for example fractions between N=7 to N=8 give smooth continuous X,Y values (of some kind).</p> <p>This is mainly of interest for drawing line segments between N points. If there's discontinuities then the idea is to draw from say N=7.0 to N=7.499 and then another line from N=7.5 to N=8.</p> </dd> 
<dt>&quot;$arms = $path-&gt;arms_count()&quot;</dt> 
<dd>Return the number of arms in a &quot;multi-arm&quot; path. <p>For example in &quot;SquareArms&quot; this is 4 and each arm increments in turn, so the first arm is N=1,5,9,13,etc starting from &quot;$path-&gt;n_start()&quot; and incrementing by 4 each time.</p> </dd> 
<dt>&quot;$bool = $path-&gt;x_negative()&quot;</dt> 
 
<dt>&quot;$bool = $path-&gt;y_negative()&quot;</dt> 
<dd>Return true if the path extends into negative X coordinates and/or negative Y coordinates respectively.</dd> 
<dt>&quot;$bool = Math::PlanePath::Foo-&gt;class_x_negative()&quot;</dt> 
 
<dt>&quot;$bool = Math::PlanePath::Foo-&gt;class_y_negative()&quot;</dt> 
 
<dt>&quot;$bool = $path-&gt;class_x_negative()&quot;</dt> 
 
<dt>&quot;$bool = $path-&gt;class_y_negative()&quot;</dt> 
<dd>Return true if any paths made by this class extend into negative X coordinates and/or negative Y coordinates, respectively. <p>For some classes the X or Y extent may depend on parameter values.</p> </dd> 
<dt>&quot;$n = $path-&gt;x_negative_at_n()&quot;</dt> 
 
<dt>&quot;$n = $path-&gt;y_negative_at_n()&quot;</dt> 
<dd>Return the integer N where X or Y respectively first goes negative, or return &quot;undef&quot; if it does not go negative (&quot;x_negative()&quot; or &quot;y_negative()&quot; respectively is false).</dd> 
<dt>&quot;$x = $path-&gt;x_minimum()&quot;</dt> 
 
<dt>&quot;$y = $path-&gt;y_minimum()&quot;</dt> 
 
<dt>&quot;$x = $path-&gt;x_maximum()&quot;</dt> 
 
<dt>&quot;$y = $path-&gt;y_maximum()&quot;</dt> 
<dd>Return the minimum or maximum of the X or Y coordinate reached by integer N values in the path. If there's no minimum or maximum then return &quot;undef&quot;.</dd> 
<dt>&quot;$dx = $path-&gt;dx_minimum()&quot;</dt> 
 
<dt>&quot;$dx = $path-&gt;dx_maximum()&quot;</dt> 
 
<dt>&quot;$dy = $path-&gt;dy_minimum()&quot;</dt> 
 
<dt>&quot;$dy = $path-&gt;dy_maximum()&quot;</dt> 
<dd>Return the minimum or maximum change dX, dY occurring in the path for integer N to N+1. For a multi-arm path the change is N to N+arms so it's the change along the same arm. <p>Various paths which go by rows have non-decreasing Y. For them &quot;dy_minimum()&quot; is 0.</p> </dd> 
<dt>&quot;$adx = $path-&gt;absdx_minimum()&quot;</dt> 
 
<dt>&quot;$adx = $path-&gt;absdx_maximum()&quot;</dt> 
 
<dt>&quot;$ady = $path-&gt;absdy_minimum()&quot;</dt> 
 
<dt>&quot;$ady = $path-&gt;absdy_maximum()&quot;</dt> 
<dd>Return the minimum or maximum change abs(dX) or abs(dY) occurring in the path for integer N to N+1. For a multi-arm path, the change is N to N+arms so it's the change along the same arm. <p>&quot;absdx_maximum()&quot; is simply max(dXmax,-dXmin), the biggest change either positive or negative. &quot;absdy_maximum()&quot; similarly.</p> <p>&quot;absdx_minimum()&quot; is 0 if dX=0 occurs anywhere in the path, which means any vertical step. If X always changes then &quot;absdx_minimum()&quot; will be something bigger than 0. &quot;absdy_minimum()&quot; likewise 0 if any horizontal dY=0, or bigger if Y always changes.</p> </dd> 
<dt>&quot;$sum = $path-&gt;sumxy_minimum()&quot;</dt> 
 
<dt>&quot;$sum = $path-&gt;sumxy_maximum()&quot;</dt> 
<dd>Return the minimum or maximum values taken by coordinate sum X+Y reached by integer N values in the path. If there's no minimum or maximum then return &quot;undef&quot;. <p>S=X+Y is an anti-diagonal. A path which is always right and above some anti-diagonal has a minimum. Some paths might be entirely left and below and so have a maximum, though that's unusual.</p>  <pre>                          \        Path always above
                           \ |     has minimum S=X+Y
                            \|
                          ---o----
      Path always below      |\
      has maximum S=X+Y      | \
                                \  S=X+Y
    </pre> </dd> 
<dt>&quot;$sum = $path-&gt;sumabsxy_minimum()&quot;</dt> 
 
<dt>&quot;$sum = $path-&gt;sumabsxy_maximum()&quot;</dt> 
<dd>Return the minimum or maximum values taken by coordinate sum abs(X)+abs(Y) reached by integer N values in the path. A minimum always exists but if there's no maximum then return &quot;undef&quot;. <p>SumAbs=abs(X)+abs(Y) is sometimes called the &quot;taxi-cab&quot; or &quot;Manhattan&quot; distance, being how far to travel through a square-grid city to get to X,Y. &quot;sumabsxy_minimum()&quot; is then how close to the origin the path extends.</p> <p>SumAbs can also be interpreted geometrically as numbering the anti-diagonals of the quadrant containing X,Y, which is equivalent to asking which diamond shape X,Y falls on. &quot;sumabsxy_minimum()&quot; is then the smallest such diamond reached by the path.</p>  <pre>         |
        /|\       SumAbs = which diamond X,Y falls on
       / | \
      /  |  \
    -----o-----
      \  |  /
       \ | /
        \|/
         |
    </pre> </dd> 
<dt>&quot;$diffxy = $path-&gt;diffxy_minimum()&quot;</dt> 
 
<dt>&quot;$diffxy = $path-&gt;diffxy_maximum()&quot;</dt> 
<dd>Return the minimum or maximum values taken by coordinate difference X-Y reached by integer N values in the path. If there's no minimum or maximum then return &quot;undef&quot;. <p>D=X-Y is a leading diagonal. A path which is always right and below such a diagonal has a minimum, for example &quot;HypotOctant&quot;. A path which is always left and above some diagonal has a maximum D=X-Y. For example various wedge-like paths such as &quot;PyramidRows&quot; in its default step=2, and &quot;upper octant&quot; paths have a maximum.</p>  <pre>                                 /   D=X-Y
        Path always below     | /
        has maximum D=X-Y     |/
                           ---o----
                             /|
                            / |      Path always above
                           /         has minimum D=X-Y
    </pre> </dd> 
<dt>&quot;$absdiffxy = $path-&gt;absdiffxy_minimum()&quot;</dt> 
 
<dt>&quot;$absdiffxy = $path-&gt;absdiffxy_maximum()&quot;</dt> 
<dd>Return the minimum or maximum values taken by abs(X-Y) for integer N in the path. The minimum is 0 or more. If there's maximum then return &quot;undef&quot;. <p>abs(X-Y) can be interpreted geometrically as the distance away from the X=Y diagonal and measured at right-angles to that line.</p>  <pre>     d=abs(X-Y)  X=Y line
           ^    /
            \  /
             \/
             /\
            /  \
           /    \
          o      v
         /         d=abs(X-Y)
    </pre> <p>Paths which visit the X=Y line (or approach it as an infimum) have &quot;absdiffxy_minimum() = 0&quot;. Otherwise &quot;absdiffxy_minimum()&quot; is how close they come to the line.</p> <p>If the path is entirely below the X=Y line so X&gt;=Y then X-Y&gt;=0 and &quot;absdiffxy_minimum()&quot; is the same as &quot;diffxy_minimum()&quot;. If the path is entirely below the X=Y line then &quot;absdiffxy_minimum()&quot; is &quot;- diffxy_maximum()&quot;.</p> </dd> 
<dt>&quot;$dsumxy = $path-&gt;dsumxy_minimum()&quot;</dt> 
 
<dt>&quot;$dsumxy = $path-&gt;dsumxy_maximum()&quot;</dt> 
 
<dt>&quot;$ddiffxy = $path-&gt;ddiffxy_minimum()&quot;</dt> 
 
<dt>&quot;$ddiffxy = $path-&gt;ddiffxy_maximum()&quot;</dt> 
<dd>Return the minimum or maximum change dSum or dDiffXY occurring in the path for integer N to N+1. For a multi-arm path, the change is N to N+arms so it's the change along the same arm.</dd> 
<dt>&quot;$rsquared = $path-&gt;rsquared_minimum()&quot;</dt> 
 
<dt>&quot;$rsquared = $path-&gt;rsquared_maximum()&quot;</dt> 
<dd>Return the minimum or maximum Rsquared = X^2+Y^2 reached by integer N values in the path. If there's no minimum or maximum then return &quot;undef&quot;. <p>Rsquared is always &gt;= 0 so it always has a minimum. The minimum will be more than 0 for paths which don't include the origin X=0,Y=0.</p> <p>RSquared generally has no maximum since the paths usually extend infinitely in some direction. &quot;rsquared_maximum()&quot; returns &quot;undef&quot; in that case.</p> </dd> 
<dt>&quot;($dx,$dy) = $path-&gt;dir_minimum_dxdy()&quot;</dt> 
 
<dt>&quot;($dx,$dy) = $path-&gt;dir_maximum_dxdy()&quot;</dt> 
<dd>Return a vector which is the minimum or maximum angle taken by a step integer N to N+1, or for a multi-arm path N to N+arms, so it's the change along the same arm. Directions are reckoned anti-clockwise around from the X axis.  <pre>                  |  *  dX=2,dY=2
    dX=-1,dY=1  * | /
                 \|/
            ------+----*  dX=1,dY=0
                  |
                  |
                  * dX=0,dY=-1
    </pre> <p>A path which is always goes N,S,E,W such as the &quot;SquareSpiral&quot; has minimum East dX=1,dY=0 and maximum South dX=0,dY=-1.</p> <p>Paths which go diagonally may have different limits. For example the &quot;KnightSpiral&quot; goes in 2x1 steps and so has minimum East-North-East dX=2,dY=1 and maximum East-South-East dX=2,dY=-1.</p> <p>If the path has directions approaching 360 degrees then &quot;dir_maximum_dxdy()&quot; is 0,0 which should be taken to mean a full circle as a supremum. For example &quot;MultipleRings&quot;.</p> <p>If the path only ever goes East then the maximum is East dX=1,dY=0, and the minimum the same. This isn't particularly interesting, but arises for example in the &quot;Columns&quot; path height=0.</p> </dd> 
<dt>&quot;$bool = $path-&gt;turn_any_left()&quot;</dt> 
 
<dt>&quot;$bool = $path-&gt;turn_any_right()&quot;</dt> 
 
<dt>&quot;$bool = $path-&gt;turn_any_straight()&quot;</dt> 
<dd>Return true if the path turns left, right, or straight (which includes 180deg reverse) at any integer N.  <pre>                N+1 left
    N-1  --------  N  --&gt;   N+1 straight
                N+1 right
    </pre> <p>A line from N-1 to N is a current direction and the turn at N is then whether point N+1 is to the left or right of that line. Directly along the line is straight, and so is anything directly behind as a reverse. This is the turn style of Math::NumSeq::PlanePathTurn.</p> </dd> 
<dt>&quot;$str = $path-&gt;figure()&quot;</dt> 
<dd>Return a string name of the figure (shape) intended to be drawn at each $n position. This is currently either  <pre>    &quot;square&quot;     side 1 centred on $x,$y
    &quot;circle&quot;     diameter 1 centred on $x,$y
    </pre> <p>Of course this is only a suggestion since PlanePath doesn't draw anything itself. A figure like a diamond for instance can look good too.</p> </dd>
</dl> <h3>Tree Methods</h3>
<p>Some paths are structured like a tree where each N has a parent and possibly some children.</p>

<pre>                 123
                / | \
             456 999 458
            /        / \
          1000    1001 1005
</pre>
<p>The N numbering and any relation to X,Y positions varies among the paths. Some are numbered by rows in breadth-first style and some have children with X,Y positions adjacent to their parent, but that shouldn't be assumed, only that there's a parent-child relation down from some set of root nodes.</p>
<dl> 
<dt>&quot;$bool = $path-&gt;is_tree()&quot;</dt> 
<dd>Return true if $path is a tree. <p>The various tree methods have empty or &quot;undef&quot; returns on non-tree paths. Often it's enough to check for that from a desired method rather than a separate &quot;is_tree()&quot; check.</p> </dd> 
<dt>&quot;@n_children = $path-&gt;tree_n_children($n)&quot;</dt> 
<dd>Return a list of N values which are the child nodes of $n, or return an empty list if $n has no children. <p>There could be no children either because $path is not a tree or because there's no children at a particular $n.</p> </dd> 
<dt>&quot;$num = $path-&gt;tree_n_num_children($n)&quot;</dt> 
<dd>Return the number of children of $n, or 0 if $n has no children, or &quot;undef&quot; if &quot;$n &lt; n_start()&quot; (ie. before the start of the path). <p>If the tree is considered as a directed graph then this is the &quot;out-degree&quot; of $n.</p> </dd> 
<dt>&quot;$n_parent = $path-&gt;tree_n_parent($n)&quot;</dt> 
<dd>Return the parent node of $n, or &quot;undef&quot; if it has no parent. <p>There is no parent at the root node of the tree, or one of multiple roots, or if $path is not a tree.</p> </dd> 
<dt>&quot;$n_root = $path-&gt;tree_n_root ($n)&quot;</dt> 
<dd>Return the N which is the root node of $n. This is the top of the tree as would be found by following &quot;tree_n_parent()&quot; repeatedly. <p>The return is &quot;undef&quot; if there's no $n point or if $path is not a tree.</p> </dd> 
<dt>&quot;$depth = $path-&gt;tree_n_to_depth($n)&quot;</dt> 
<dd>Return the depth of node $n, or &quot;undef&quot; if there's no point $n. The top of the tree is depth=0, then its children are depth=1, etc. <p>The depth is a count of how many parent, grandparent, etc, levels are above $n, ie. until reaching &quot;tree_n_to_parent()&quot; returning &quot;undef&quot;. For non-tree paths &quot;tree_n_to_parent()&quot; is always &quot;undef&quot; and &quot;tree_n_to_depth()&quot; is always 0.</p> </dd> 
<dt>&quot;$n_lo = $path-&gt;tree_depth_to_n($depth)&quot;</dt> 
 
<dt>&quot;$n_hi = $path-&gt;tree_depth_to_n_end($depth)&quot;</dt> 
 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;tree_depth_to_n_range ($depth)&quot;</dt> 
<dd>Return the first or last N, or both those N, for tree level $depth in the path. If there's no such $depth or if $path is not a tree then return &quot;undef&quot;, or for &quot;tree_depth_to_n_range()&quot; return an empty list. <p>The points $n_lo through $n_hi might not necessarily all be at $depth. It's possible for depths to be interleaved or intermixed in the point numbering. But many paths are breadth-wise successive rows and for them $n_lo to $n_hi inclusive is all $depth.</p> <p>$n_hi can only exist if the row has a finite number of points. That's true of all current paths, but perhaps allowance ought to be made for $n_hi as &quot;undef&quot; or some such if there is no maximum N for some row.</p> </dd> 
<dt>&quot;$num = $path-&gt;tree_depth_to_width ($depth)&quot;</dt> 
<dd>Return the number of points at $depth in the tree. If there's no such $depth or $path is not a tree then return &quot;undef&quot;.</dd> 
<dt>&quot;$height = $path-&gt;tree_n_to_subheight($n)&quot;</dt> 
<dd>Return the height of the sub-tree starting at $n, or &quot;undef&quot; if infinite. The height of a tree is the longest distance down to a leaf node. For example,  <pre>    ...                      N     subheight
      \                     ---    ---------
       6    7   8            0       undef
        \    \ /             1       undef
         3    4   5          2         2
          \    \ /           3       undef
           1    2            4         1
            \  /             5         0
              0             ...
    </pre> <p>At N=0 and all of the left side the tree continues infinitely so the sub-height there is &quot;undef&quot; for infinite. For N=2 the sub-height is 2 because the longest path down is 2 levels (to N=7 or N=8). For a leaf node such as N,=5 the sub-height is 0.</p> </dd>
</dl> <h3>Tree Descriptive Methods</h3>
<dl> 
<dt>&quot;$num = $path-&gt;tree_num_roots()&quot;</dt> 
<dd>Return the number of root nodes in $path. If $path is not a tree then return 0. Many tree paths have a single root and for them the return is 1.</dd> 
<dt>&quot;@n_list = $path-&gt;tree_root_n_list()&quot;</dt> 
<dd>Return a list of the N values which are the root nodes in $path. If $path is not a tree then this is an empty list. There are &quot;tree_num_roots()&quot; many return values.</dd> 
<dt>&quot;$num = $path-&gt;tree_num_children_minimum()&quot;</dt> 
 
<dt>&quot;$num = $path-&gt;tree_num_children_maximum()&quot;</dt> 
 
<dt>&quot;@nums = $path-&gt;tree_num_children_list()&quot;</dt> 
<dd>Return the possible number of children of the nodes of $path, either the minimum, the maximum, or a list of all possible numbers of children. <p>For &quot;tree_num_children_list()&quot; the list of values is in increasing order, so the first value is &quot;tree_num_children_minimum()&quot; and the last is &quot;tree_num_children_maximum()&quot;.</p> </dd> 
<dt>&quot;$bool = $path-&gt;tree_any_leaf()&quot;</dt> 
<dd>Return true if there are any leaf nodes in the tree, meaning any N for which &quot;tree_n_num_children()&quot; is 0. <p>This is the same as &quot;tree_num_children_minimum()==0&quot; since if NumChildren=0 occurs then there are leaf nodes.</p> <p>Some trees may have no leaf nodes, for example in the complete binary tree of &quot;RationalsTree&quot; every node always has 2 children.</p> </dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;level = $path-&gt;n_to_level($n)&quot;</dt> 
<dd>Return the replication level containing $n. The first level is 0.</dd> 
<dt>&quot;($n_lo,$n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return the range of N values, inclusive, which comprise a self-similar replication level in $path. If $path has no notion of such levels then return an empty list.  <pre>    my ($n_lo, $n_hi) = $path-&gt;level_to_n_range(6)
      or print &quot;no levels in this path&quot;;
    </pre> <p>For example the &quot;DragonCurve&quot; has levels running 0 to &quot;2**$level&quot;, or the &quot;HilbertCurve&quot; is 0 to &quot;4**$level - 1&quot;. Most levels are powers like this. A power &quot;2**$level&quot; is a &quot;vertex&quot; style whereas &quot;2**$level - 1&quot; is a &quot;centre&quot; style. The difference is generally whether the X,Y points represent vertices of the object's segments as opposed to centres or midpoints.</p> </dd>
</dl> <h3>Parameter Methods</h3>
<dl> 
<dt>&quot;$aref = Math::PlanePath::Foo-&gt;parameter_info_array()&quot;</dt> 
 
<dt>&quot;@list = Math::PlanePath::Foo-&gt;parameter_info_list()&quot;</dt> 
<dd>Return an arrayref of list describing the parameters taken by a given class. This meant to help making widgets etc for user interaction in a GUI. Each element is a hashref  <pre>    {
      name        =&gt;    parameter key arg for new()
      share_key   =&gt;    string, or undef
      description =&gt;    human readable string
      type        =&gt;    string &quot;integer&quot;,&quot;boolean&quot;,&quot;enum&quot; etc
      default     =&gt;    value
      minimum     =&gt;    number, or undef
      maximum     =&gt;    number, or undef
      width       =&gt;    integer, suggested display size
      choices     =&gt;    for enum, an arrayref
    }
    </pre> <p>&quot;type&quot; is a string, one of</p>  <pre>    &quot;integer&quot;
    &quot;enum&quot;
    &quot;boolean&quot;
    &quot;string&quot;
    &quot;filename&quot;
    </pre> <p>&quot;filename&quot; is separate from &quot;string&quot; since it might require subtly different handling to reach Perl as a byte string, whereas a &quot;string&quot; type might in principle take Perl wide chars.</p> <p>For &quot;enum&quot; the &quot;choices&quot; field is the possible values, such as</p>  <pre>    { name =&gt; &quot;flavour&quot;,
      type =&gt; &quot;enum&quot;,
      choices =&gt; [&quot;strawberry&quot;,&quot;chocolate&quot;],
    }
    </pre> <p>&quot;minimum&quot; and/or &quot;maximum&quot; are omitted if there's no hard limit on the parameter.</p> <p>&quot;share_key&quot; is designed to indicate when parameters from different &quot;PlanePath&quot; classes can done by a single control widget in a GUI etc. Normally the &quot;name&quot; is enough, but when the same name has slightly different meanings in different classes a &quot;share_key&quot; allows the same meanings to be matched up.</p> </dd> 
<dt>&quot;$hashref = Math::PlanePath::Foo-&gt;parameter_info_hash()&quot;</dt> 
<dd>Return a hashref mapping parameter names &quot;$info-&gt;{'name'}&quot; to their $info records.  <pre>    { wider =&gt; { name =&gt; &quot;wider&quot;,
                 type =&gt; &quot;integer&quot;,
                 ...
               },
    }
    </pre> </dd>
</dl> <h2>GENERAL CHARACTERISTICS</h2>
<p>The classes are mostly based on integer $n positions and those designed for a square grid turn an integer $n into integer &quot;$x,$y&quot;. Usually they give in-between positions for fractional $n too. Classes not on a square grid but instead giving fractional X,Y such as &quot;SacksSpiral&quot; and &quot;VogelFloret&quot; are designed for a unit circle at each $n but they too can give in-between positions on request.</p>
<p>All X,Y positions are calculated by separate &quot;n_to_xy()&quot; calls. To follow a path use successive $n values starting from &quot;$path-&gt;n_start()&quot;.</p>

<pre>    foreach my $n ($path-&gt;n_start .. 100) {
      my ($x,$y) = $path-&gt;n_to_xy($n);
      print &quot;$n  $x,$y\n&quot;;
    }
</pre>
<p>The separate &quot;n_to_xy()&quot; calls were motivated by plotting just some N points of a path, such as just the primes or the perfect squares. Successive positions in paths could perhaps be done more efficiently in an iterator style. Paths with a quadratic &quot;step&quot; are not much worse than a &quot;sqrt()&quot; to break N into a segment and offset, but the self-similar paths which chop N into digits of some radix could increment instead of recalculate.</p>
<p>If interested only in a particular rectangle or similar region then iterating has the disadvantage that it may stray outside the target region for a long time, making an iterator much less useful than it seems. For wild paths it can be better to apply &quot;xy_to_n()&quot; by rows or similar across the desired region.</p>
<p>Math::NumSeq::PlanePathCoord etc offer the PlanePath coordinates, directions, turns, etc as sequences. The iterator forms there simply make repeated calls to &quot;n_to_xy()&quot; etc.</p> <h3>Scaling and Orientation</h3>
<p>The paths generally make a first move to the right and go anti-clockwise around from the X axis, unless there's some more natural orientation. Anti-clockwise is the usual direction for mathematical spirals.</p>
<p>There's no parameters for scaling, offset or reflection as those things are thought better left to a general coordinate transformer, for example to expand or invert for display. Some easy transformations can be had just from the X,Y with</p>

<pre>    -X,Y        flip horizontally (mirror image)
    X,-Y        flip vertically (across the X axis)
    -Y,X        rotate +90 degrees  (anti-clockwise)
    Y,-X        rotate -90 degrees  (clockwise)
    -X,-Y       rotate 180 degrees
</pre>
<p>Flip vertically makes spirals go clockwise instead of anti-clockwise, or a flip horizontally the same but starting on the left at the negative X axis. See &quot;Triangular Lattice&quot; below for 60 degree rotations of the triangular grid paths too.</p>
<p>The Rows and Columns paths are exceptions to the rule of not having rotated versions of paths. They began as ways to pass in width and height as generic parameters and let the path use the one or the other.</p>
<p>For scaling and shifting see for example Transform::Canvas, and to rotate as well see Geometry::AffineTransform.</p> <h3>Loop Step</h3>
<p>The paths can be characterized by how much longer each loop or repetition is than the preceding one. For example each cycle around the &quot;SquareSpiral&quot; is 8 more N points than the preceding.</p>

<pre>      Step        Path
      ----        ----
        0       Rows, Columns (fixed widths)
        1       Diagonals
       2/2      DiagonalsOctant (2 rows for +2)
        2       SacksSpiral, Corner, CornerAlternating,
                  PyramidSides, PyramidRows (default)
        4       DiamondSpiral, AztecDiamondRings, Staircase
       4/2      CellularRule54, CellularRule57,
                  DiagonalsAlternating (2 rows for +4)
        5       PentSpiral, PentSpiralSkewed
       5.65     PixelRings (average about 4*sqrt(2))
        6       HexSpiral, HexSpiralSkewed, MPeaks,
                  MultipleRings (default)
       6/2      CellularRule190 (2 rows for +6)
       6.28     ArchimedeanChords (approaching 2*pi),
                  FilledRings (average 2*pi)
        7       HeptSpiralSkewed
        8       SquareSpiral, PyramidSpiral
      16/2      StaircaseAlternating (up and back for +16)
        9       TriangleSpiral, TriangleSpiralSkewed
       12       AnvilSpiral
       16       OctagramSpiral, ToothpickSpiral
      19.74     TheodorusSpiral (approaching 2*pi^2)
      32/4      KnightSpiral (4 loops 2-wide for +32)
       64       DiamondArms (each arm)
       72       GreekKeySpiral
      128       SquareArms (each arm)
     128/4      CretanLabyrinth (4 loops for +128)
      216       HexArms (each arm)
    totient     CoprimeColumns, DiagonalRationals
    numdivisors DivisibleColumns
    various     CellularRule
    parameter   MultipleRings, PyramidRows
</pre>
<p>The step determines which quadratic number sequences make straight lines. For example the gap between successive perfect squares increases by 2 each time (4 to 9 is +5, 9 to 16 is +7, 16 to 25 is +9, etc), so the perfect squares make a straight line in the paths of step 2.</p>
<p>In general straight lines on stepped paths are quadratics</p>

<pre>   N = a*k^2 + b*k + c    where a=step/2
</pre>
<p>The polygonal numbers are like this, with the (step+2)-gonal numbers making a straight line on a &quot;step&quot; path. For example the 7-gonals (heptagonals) are 5/2*k^2-3/2*k and make a straight line on the step=5 &quot;PentSpiral&quot;. Or the 8-gonal octagonal numbers 6/2*k^2-4/2*k on the step=6 &quot;HexSpiral&quot;.</p>
<p>There are various interesting properties of primes in quadratic progressions. Some quadratics seem to have more primes than others. For example see &quot;Lucky Numbers of Euler&quot; in Math::PlanePath::PyramidSides. Many quadratics have no primes at all, or none above a certain point, either trivially if always a multiple of 2 etc, or by a more sophisticated reasoning. See &quot;Step 3 Pentagonals&quot; in Math::PlanePath::PyramidRows for a factorization on the roots making a no-primes gap.</p>
<p>A 4*step path splits a straight line in two, so for example the perfect squares are a straight line on the step=2 &quot;Corner&quot; path, and then on the step=8 &quot;SquareSpiral&quot; they instead fall on two lines (lower left and upper right). In the bigger step there's one line of the even squares (2k)^2 == 4*k^2 and another of the odd squares (2k+1)^2. The gap between successive even squares increases by 8 each time and likewise between odd squares.</p> <h3>Self-Similar Powers</h3>
<p>The self-similar patterns such as &quot;PeanoCurve&quot; generally have a base pattern which repeats at powers N=base^level or squares N=(base*base)^level. Or some multiple or relationship to such a power for things like &quot;KochPeaks&quot; and &quot;GosperIslands&quot;.</p>

<pre>    Base          Path
    ----          ----
      2         HilbertCurve, HilbertSides, HilbertSpiral,
                  ZOrderCurve (default), GrayCode (default),
                  BetaOmega, AR2W2Curve, HIndexing,
                  ImaginaryBase (default), ImaginaryHalf (default),
                  SierpinskiCurve, SierpinskiCurveStair,
                  CubicBase (default) CornerReplicate,
                  ComplexMinus (default), ComplexPlus (default),
                  ComplexRevolving, DragonCurve, DragonRounded,
                  DragonMidpoint, AlternatePaper, AlternatePaperMidpoint,
                  CCurve, DigitGroups (default), PowerArray (default)
      3         PeanoCurve (default), PeanoDiagonals (default), 
                  WunderlichSerpentine (default),WunderlichMeander,
                  KochelCurve, GosperIslands, GosperSide
                  SierpinskiTriangle, SierpinskiArrowhead,
                  SierpinskiArrowheadCentres,
                  TerdragonCurve, TerdragonRounded, TerdragonMidpoint,
                  AlternateTerdragon,
                  UlamWarburton, UlamWarburtonQuarter (each level)
      4         KochCurve, KochPeaks, KochSnowflakes, KochSquareflakes,
                  LTiling,
      5         QuintetCurve, QuintetCentres, QuintetReplicate,
                  DekkingCurve, DekkingCentres, CincoCurve,
                  R5DragonCurve, R5DragonMidpoint
      7         Flowsnake, FlowsnakeCentres, GosperReplicate
      8         QuadricCurve, QuadricIslands
      9         SquareReplicate
    Fibonacci   FibonacciWordFractal, WythoffArray
    parameter   PeanoCurve, PeanoDiagonals, WunderlichSerpentine,
                  ZOrderCurve, GrayCode, ImaginaryBase, ImaginaryHalf,
                  CubicBase, ComplexPlus, ComplexMinus, DigitGroups,
                  PowerArray
</pre>
<p>Many number sequences plotted on these self-similar paths tend to be fairly random, or merely show the tiling or path layout rather than much about the number sequence. Sequences related to the base can make holes or patterns picking out parts of the path. For example numbers without a particular digit (or digits) in the relevant base show up as holes. See for example &quot;Power of 2 Values&quot; in Math::PlanePath::ZOrderCurve.</p> <h3>Triangular Lattice</h3>
<p>Some paths are on triangular or &quot;A2&quot; lattice points like</p>

<pre>      *---*---*---*---*---*
     / \ / \ / \ / \ / \ /
    *---*---*---*---*---*
     \ / \ / \ / \ / \ / \
      *---*---*---*---*---*
     / \ / \ / \ / \ / \ /
    *---*---*---*---*---*
     \ / \ / \ / \ / \ / \
      *---*---*---*---*---*
     / \ / \ / \ / \ / \ /
    *---*---*---*---*---*
</pre>
<p>This is done in integer X,Y on a square grid by using every second square and offsetting alternate rows. This means sum X+Y even, ie. X,Y either both even or both odd, not of opposite parity.</p>

<pre>    . * . * . * . * . * . *
    * . * . * . * . * . * .
    . * . * . * . * . * . *
    * . * . * . * . * . * .
    . * . * . * . * . * . *
    * . * . * . * . * . * .
</pre>
<p>The X axis the and diagonals X=Y and X=-Y divide the plane into six equal parts in this grid.</p>

<pre>       X=-Y     X=Y
         \     /
          \   /
           \ /
    ----------------- X=0
           / \
          /   \
         /     \
</pre>
<p>The diagonal X=3*Y is the middle of the first sixth, representing a twelfth of the plane.</p>
<p>The resulting triangles are flatter than they should be. The triangle base is width=2 and top is height=1, whereas it would be height=<b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3) for an equilateral triangle. That <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3) factor can be applied if desired,</p>

<pre>    X, Y*sqrt(3)          side length 2
    X/2, Y*sqrt(3)/2      side length 1
</pre>
<p>Integer Y values have the advantage of fitting pixels on the usual kind of raster computer screen, and not losing precision in floating point results.</p>
<p>If doing a general-purpose coordinate rotation then be sure to apply the <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3) scale factor before rotating or the result will be skewed. 60 degree rotations can be made within the integer X,Y coordinates directly as follows, all giving integer X,Y results.</p>

<pre>    ( X-3Y)/2, ( X+Y)/2     rotate +60   (anti-clockwise)
    ( X+3Y)/2, (-X+Y)/2     rotate -60   (clockwise)
    (-X-3Y)/2, ( X-Y)/2     rotate +120
    (-X+3Y)/2, (-X-Y)/2     rotate -120
    -X,-Y                   rotate 180
    (X+3Y)/2, (X-Y)/2       mirror across the X=3*Y twelfth (30deg)
</pre>
<p>The <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3) factor can be worked into a hypotenuse radial distance calculation as follows if comparing distances from the origin.</p>

<pre>    hypot = sqrt(X*X + 3*Y*Y)
</pre>
<p>See for instance &quot;TriangularHypot&quot; which is triangular points ordered by this radial distance.</p> <h2>FORMULAS</h2>
<p>The formulas section in the POD of each class describes some of the calculations. This might be of interest even if the code is not.</p> <h3>Triangular Calculations</h3>
<p>For a triangular lattice, the rotation formulas above allow calculations to be done in the rectangular X,Y coordinates which are the inputs and outputs of the PlanePath functions. Another way is to number vertically on a 60 degree angle with coordinates i,j,</p>

<pre>          ...
          *   *   *      2
        *   *   *       1
      *   *   *      j=0
    i=0  1   2
</pre>
<p>These coordinates are sometimes used for hexagonal grids in board games etc. Using this internally can simplify rotations a little,</p>

<pre>    -j, i+j         rotate +60   (anti-clockwise)
    i+j, -i         rotate -60   (clockwise)
    -i-j, i         rotate +120
    j, -i-j         rotate -120
    -i, -j          rotate 180
</pre>
<p>Conversions between i,j and the rectangular X,Y are</p>

<pre>    X = 2*i + j         i = (X-Y)/2
    Y = j               j = Y
</pre>
<p>A third coordinate k at a +120 degrees angle can be used too,</p>

<pre>     k=0  k=1 k=2
        *   *   *
          *   *   *
            *   *   *
             0   1   2
</pre>
<p>This is redundant in that it doesn't number anything i,j alone can't already, but it has the advantage of turning rotations into just sign changes and swaps,</p>

<pre>    -k, i, j        rotate +60
    j, k, -i        rotate -60
    -j, -k, i       rotate +120
    k, -i, -j       rotate -120
    -i, -j, -k      rotate 180
</pre>
<p>The conversions between i,j,k and the rectangular X,Y are like the i,j above but with k worked in too.</p>

<pre>    X = 2i + j - k        i = (X-Y)/2        i = (X+Y)/2
    Y = j + k             j = Y         or   j = 0
                          k = 0              k = Y
</pre> <h3>N to dX,dY -- Fractional</h3>
<p>&quot;n_to_dxdy()&quot; is the change from N to N+1, and is designed both for integer N and fractional N. For fractional N it can be convenient to calculate a dX,dY at floor(N) and at floor(N)+1 and then combine the two in proportion to frac(N).</p>

<pre>                     int+2
                      |
                      |
                      N+1    \
                     /|       |
                    / |       |
                   /  |       | frac
                  /   |       |
                 /    |       |
                /     |      /
       int-----N------int+1
    this_dX  dX,dY     next_dX
    this_dY            next_dY
       |-------|------|
         frac   1-frac
    int = int(N)
    frac = N - int    0 &lt;= frac &lt; 1
    this_dX,this_dY  at int
    next_dX,next_dY  at int+1
    at fractional N
      dX = this_dX * (1-frac) + next_dX * frac
      dY = this_dY * (1-frac) + next_dY * frac
</pre>
<p>This is combination of this_dX,this_dY and next_dX,next_dY in proportion to the distances from positions N to int+1 and from int+1 to N+1.</p>
<p>The formulas can be rearranged to</p>

<pre>    dX = this_dX + frac*(next_dX - this_dX)
    dY = this_dY + frac*(next_dY - this_dY)
</pre>
<p>which is like dX,dY at the integer position plus fractional part of a turn or change to the next dX,dY.</p> <h3>N to dX,dY -- Self-Similar</h3>
<p>For most of the self-similar paths such as &quot;HilbertCurve&quot;, the change dX,dY is determined by following the state table transitions down through either all digits of N, or to the last non-9 digit, ie. drop any low digits equal to radix-1.</p>
<p>Generally paths which are the edges of some tiling use all digits, and those which are the centres of a tiling stop at the lowest non-9. This can be seen for example in the &quot;DekkingCurve&quot; using all digits, whereas its &quot;DekkingCentres&quot; variant stops at the lowest non-24.</p>
<p>Perhaps this all-digits vs low-non-9 would even characterize path style as edges or centres of a tiling, when a path is specified in some way that a tiling is not quite obvious.</p> <h2>SUBCLASSING</h2>
<p>The mandatory methods for a PlanePath subclass are</p>

<pre>    n_to_xy()
    xy_to_n()
    xy_to_n_list()     if multiple N's map to an X,Y
    rect_to_n_range()
</pre>
<p>It sometimes happens that one of &quot;n_to_xy()&quot; or &quot;xy_to_n()&quot; is easier than the other but both should be implemented.</p>
<p>&quot;n_to_xy()&quot; should do something sensible on fractional N. The suggestion is to make it an X,Y proportionally between integer N positions. It could be along a straight line or an arc as best suits the path. A straight line can be done simply by two calculations of the surrounding integer points, until it's clear how to work the fraction into the code directly.</p>
<p>&quot;xy_to_n_list()&quot; has a base implementation calling plain &quot;xy_to_n()&quot; to give a single N at X,Y. If a path has multiple Ns at an X,Y (eg. &quot;DragonCurve&quot;) then it must implement &quot;xy_to_n_list()&quot; to return all those Ns, and must also implement a plain &quot;xy_to_n()&quot; returning the first of them.</p>
<p>&quot;rect_to_n_range()&quot; can initially be any convenient over-estimate. It should give N big enough that from there onwards all points are sure to be beyond the given X,Y rectangle.</p>
<p>The following descriptive methods have base implementations</p>

<pre>    n_start()           1
    class_x_negative()  \ 1, so whole plane
    class_y_negative()  /
    x_negative()        calls class_x_negative()
    y_negative()        calls class_x_negative()
    x_negative_at_n()   undef \ as for no negatives
    y_negative_at_n()   undef /
</pre>
<p>The base &quot;n_start()&quot; starts at N=1. Paths which treat N as digits of some radix or where there's self-similar replication are often best started from N=0 instead since doing so puts nice powers-of-2 etc on the axes or diagonals.</p>

<pre>    use constant n_start =&gt; 0;    # digit or replication style
</pre>
<p>Paths which use only parts of the plane should define &quot;class_x_negative()&quot; and/or &quot;class_y_negative()&quot; to false. For example if only the first quadrant X&gt;=0,Y&gt;=0 then</p>

<pre>    use constant class_x_negative =&gt; 0;
    use constant class_y_negative =&gt; 0;
</pre>
<p>If negativeness varies with path parameters then &quot;x_negative()&quot; and/or &quot;y_negative()&quot; follow those parameters and the &quot;class_()&quot; forms are whether any set of parameters ever gives negative.</p>
<p>The following methods have base implementations calling &quot;n_to_xy()&quot;. A subclass can implement them directly if they can be done more efficiently.</p>

<pre>    n_to_dxdy()           calls n_to_xy() twice
    n_to_rsquared()       calls n_to_xy()
    n_to_radius()         sqrt of n_to_rsquared()
</pre>
<p>&quot;SacksSpiral&quot; is an example of an easy &quot;n_to_rsquared()&quot;. &quot;TheodorusSpiral&quot; is only slightly trickier. Unless a path has some sort of easy X^2+Y^2 then it might as well let the base implementation call &quot;n_to_xy()&quot;.</p>
<p>The way &quot;n_to_dxdy()&quot; supports fractional N can be a little tricky. One way is to calculate dX,dY on the integer N below and above and combine as described in &quot;N to dX,dY -- Fractional&quot;. For some paths the calculation of turn or direction at ceil(N) can be worked into a calculation of the direction at floor(N) so not much more work.</p>
<p>The following methods have base implementations calling &quot;xy_to_n()&quot;. A subclass might implement them directly if it can be done more efficiently.</p>

<pre>    xy_is_visited()          defined(xy_to_n($x,$y))
    xyxy_to_n()              \
    xyxy_to_n_either()       | calling xy_to_n_list()
    xyxy_to_n_list()         |
    xyxy_to_n_list_either()  /
</pre>
<p>Paths such as &quot;SquareSpiral&quot; which fill the plane have &quot;xy_is_visited()&quot; always true, so for them</p>

<pre>    use constant xy_is_visited =&gt; 1;
</pre>
<p>For a tree path the following methods are mandatory</p>

<pre>    tree_n_parent()
    tree_n_children()
    tree_n_to_depth()
    tree_depth_to_n()
    tree_num_children_list()
    tree_n_to_subheight()
</pre>
<p>The other tree methods have base implementations,</p>
<dl> 
<dt>&quot;is_tree()&quot;</dt> 
<dd>Checks for &quot;n_start()&quot; having non-zero &quot;tree_n_to_num_children()&quot;. Usually this suffices, expecting &quot;n_start()&quot; to be a root node and to have some children.</dd> 
<dt>&quot;tree_n_num_children()&quot;</dt> 
<dd>Calls &quot;tree_n_children()&quot; and counts the number of return values. Many trees can count the children with less work than calculating outright, for example &quot;RationalsTree&quot; is simply always 2 for N&gt;=Nstart.</dd> 
<dt>&quot;tree_depth_to_n_end()&quot;</dt> 
<dd>Calls &quot;tree_depth_to_n($depth+1)-1&quot;. This assumes that the depth level ends where the next begins. This is true for the various breadth-wise tree traversals, but anything interleaved etc will need its own implementation.</dd> 
<dt>&quot;tree_depth_to_n_range()&quot;</dt> 
<dd>Calls &quot;tree_depth_to_n()&quot; and &quot;tree_depth_to_n_end()&quot;. For some paths the row start and end, or start and width, might be calculated together more efficiently.</dd> 
<dt>&quot;tree_depth_to_width()&quot;</dt> 
<dd>Returns &quot;tree_depth_to_n_end() - tree_depth_to_n() + 1&quot;. This suits breadth-wise style paths where all points at $depth are in a contiguous block. Any path not like that will need its own &quot;tree_depth_to_width()&quot;.</dd> 
<dt>&quot;tree_num_children_minimum()&quot;, &quot;tree_num_children_maximum()&quot;</dt> 
<dd>Return the first and last values of &quot;tree_num_children_list()&quot; as the minimum and maximum.</dd> 
<dt>&quot;tree_any_leaf()&quot;</dt> 
<dd>Calls &quot;tree_num_children_minimum()&quot;. If the minimum &quot;num_children&quot; is 0 then there's leaf nodes.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::PlanePath::SquareSpiral, Math::PlanePath::PyramidSpiral, Math::PlanePath::TriangleSpiral, Math::PlanePath::TriangleSpiralSkewed, Math::PlanePath::DiamondSpiral, Math::PlanePath::PentSpiral, Math::PlanePath::PentSpiralSkewed, Math::PlanePath::HexSpiral, Math::PlanePath::HexSpiralSkewed, Math::PlanePath::HeptSpiralSkewed, Math::PlanePath::AnvilSpiral, Math::PlanePath::OctagramSpiral, Math::PlanePath::KnightSpiral, Math::PlanePath::CretanLabyrinth</p>
<p>Math::PlanePath::HexArms, Math::PlanePath::SquareArms, Math::PlanePath::DiamondArms, Math::PlanePath::AztecDiamondRings, Math::PlanePath::GreekKeySpiral, Math::PlanePath::MPeaks</p>
<p>Math::PlanePath::SacksSpiral, Math::PlanePath::VogelFloret, Math::PlanePath::TheodorusSpiral, Math::PlanePath::ArchimedeanChords, Math::PlanePath::MultipleRings, Math::PlanePath::PixelRings, Math::PlanePath::FilledRings, Math::PlanePath::Hypot, Math::PlanePath::HypotOctant, Math::PlanePath::TriangularHypot, Math::PlanePath::PythagoreanTree</p>
<p>Math::PlanePath::PeanoCurve, Math::PlanePath::PeanoDiagonals, Math::PlanePath::WunderlichSerpentine, Math::PlanePath::WunderlichMeander, Math::PlanePath::HilbertCurve, Math::PlanePath::HilbertSides, Math::PlanePath::HilbertSpiral, Math::PlanePath::ZOrderCurve, Math::PlanePath::GrayCode, Math::PlanePath::AR2W2Curve, Math::PlanePath::BetaOmega, Math::PlanePath::KochelCurve, Math::PlanePath::DekkingCurve, Math::PlanePath::DekkingCentres, Math::PlanePath::CincoCurve</p>
<p>Math::PlanePath::ImaginaryBase, Math::PlanePath::ImaginaryHalf, Math::PlanePath::CubicBase, Math::PlanePath::SquareReplicate, Math::PlanePath::CornerReplicate, Math::PlanePath::LTiling, Math::PlanePath::DigitGroups, Math::PlanePath::FibonacciWordFractal</p>
<p>Math::PlanePath::Flowsnake, Math::PlanePath::FlowsnakeCentres, Math::PlanePath::GosperReplicate, Math::PlanePath::GosperIslands, Math::PlanePath::GosperSide</p>
<p>Math::PlanePath::QuintetCurve, Math::PlanePath::QuintetCentres, Math::PlanePath::QuintetReplicate</p>
<p>Math::PlanePath::KochCurve, Math::PlanePath::KochPeaks, Math::PlanePath::KochSnowflakes, Math::PlanePath::KochSquareflakes</p>
<p>Math::PlanePath::QuadricCurve, Math::PlanePath::QuadricIslands</p>
<p>Math::PlanePath::SierpinskiCurve, Math::PlanePath::SierpinskiCurveStair, Math::PlanePath::HIndexing</p>
<p>Math::PlanePath::SierpinskiTriangle, Math::PlanePath::SierpinskiArrowhead, Math::PlanePath::SierpinskiArrowheadCentres</p>
<p>Math::PlanePath::DragonCurve, Math::PlanePath::DragonRounded, Math::PlanePath::DragonMidpoint, Math::PlanePath::AlternatePaper, Math::PlanePath::AlternatePaperMidpoint, Math::PlanePath::TerdragonCurve, Math::PlanePath::TerdragonRounded, Math::PlanePath::TerdragonMidpoint, Math::PlanePath::AlternateTerdragon, Math::PlanePath::R5DragonCurve, Math::PlanePath::R5DragonMidpoint, Math::PlanePath::CCurve</p>
<p>Math::PlanePath::ComplexPlus, Math::PlanePath::ComplexMinus, Math::PlanePath::ComplexRevolving</p>
<p>Math::PlanePath::Rows, Math::PlanePath::Columns, Math::PlanePath::Diagonals, Math::PlanePath::DiagonalsAlternating, Math::PlanePath::DiagonalsOctant, Math::PlanePath::Staircase, Math::PlanePath::StaircaseAlternating, Math::PlanePath::Corner Math::PlanePath::CornerAlternating</p>
<p>Math::PlanePath::PyramidRows, Math::PlanePath::PyramidSides, Math::PlanePath::CellularRule, Math::PlanePath::CellularRule54, Math::PlanePath::CellularRule57, Math::PlanePath::CellularRule190, Math::PlanePath::UlamWarburton, Math::PlanePath::UlamWarburtonQuarter</p>
<p>Math::PlanePath::DiagonalRationals, Math::PlanePath::FactorRationals, Math::PlanePath::GcdRationals, Math::PlanePath::RationalsTree, Math::PlanePath::FractionsTree, Math::PlanePath::ChanTree, Math::PlanePath::CfracDigits, Math::PlanePath::CoprimeColumns, Math::PlanePath::DivisibleColumns, Math::PlanePath::WythoffArray, Math::PlanePath::WythoffPreliminaryTriangle, Math::PlanePath::PowerArray, Math::PlanePath::File</p>
<p>Math::PlanePath::LCornerTree, Math::PlanePath::LCornerReplicate, Math::PlanePath::ToothpickTree, Math::PlanePath::ToothpickReplicate, Math::PlanePath::ToothpickUpist, Math::PlanePath::ToothpickSpiral, Math::PlanePath::OneOfEight, Math::PlanePath::HTree</p>
<p>Math::NumSeq::PlanePathCoord, Math::NumSeq::PlanePathDelta, Math::NumSeq::PlanePathTurn, Math::NumSeq::PlanePathN</p>
<p>math-image, displaying various sequences on these paths.</p>
<p><i>examples/numbers.pl</i>, to print all the paths.</p> <h3>Other Ways To Do It</h3>
<p>Math::Fractal::Curve, Math::Curve::Hilbert, Algorithm::SpatialIndex::Strategy::QuadTree</p>
<p>PerlMagick (module Image::Magick) demo scripts <i>lsys.pl</i> and <i>tree.pl</i></p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p>
<p>&lt;http://user42.tuxfamily.org/math-planepath/gallery.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
