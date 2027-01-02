---
title: "Math::NumSeq::PlanePathCoord(3)"
name: "math-numseq-planepathcoord"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-numseq-planepathcoord/"
description: "Math::NumSeq::PlanePathCoord – sequence of coordinate values from a PlanePath module"
---

<p>Math::NumSeq::PlanePathCoord -- sequence of coordinate values from a PlanePath module</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::NumSeq::PlanePathCoord;
 my $seq = Math::NumSeq::PlanePathCoord-&gt;new
             (planepath =&gt; 'SquareSpiral',
              coordinate_type =&gt; 'X');
 my ($i, $value) = $seq-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This is a tie-in to make a &quot;NumSeq&quot; sequence giving coordinate values from a &quot;Math::PlanePath&quot;. The NumSeq &quot;i&quot; index is the PlanePath &quot;N&quot; value.</p>
<p>The &quot;coordinate_type&quot; choices are as follows. Generally they have some sort of geometric interpretation or are related to fractions X/Y.</p>

<pre>    &quot;X&quot;            X coordinate
    &quot;Y&quot;            Y coordinate
    &quot;Min&quot;          min(X,Y)
    &quot;Max&quot;          max(X,Y)
    &quot;MinAbs&quot;       min(abs(X),abs(Y))
    &quot;MaxAbs&quot;       max(abs(X),abs(Y))
    &quot;Sum&quot;          X+Y sum
    &quot;SumAbs&quot;       abs(X)+abs(Y) sum
    &quot;Product&quot;      X*Y product
    &quot;DiffXY&quot;       X-Y difference
    &quot;DiffYX&quot;       Y-X difference (negative of DiffXY)
    &quot;AbsDiff&quot;      abs(X-Y) difference
    &quot;Radius&quot;       sqrt(X^2+Y^2) radial distance
    &quot;RSquared&quot;     X^2+Y^2 radius squared (norm)
    &quot;TRadius&quot;      sqrt(X^2+3*Y^2) triangular radius
    &quot;TRSquared&quot;    X^2+3*Y^2 triangular radius squared (norm)
    &quot;IntXY&quot;        int(X/Y) division rounded towards zero
    &quot;FracXY&quot;       frac(X/Y) division rounded towards zero
    &quot;BitAnd&quot;       X bitand Y
    &quot;BitOr&quot;        X bitor Y
    &quot;BitXor&quot;       X bitxor Y
    &quot;GCD&quot;          greatest common divisor X,Y
    &quot;Depth&quot;        tree_n_to_depth()
    &quot;SubHeight&quot;    tree_n_to_subheight()
    &quot;NumChildren&quot;  tree_n_num_children()
    &quot;NumSiblings&quot;  not including self
    &quot;RootN&quot;        the N which is the tree root
    &quot;IsLeaf&quot;       0 or 1 whether a leaf node (no children)
    &quot;IsNonLeaf&quot;    0 or 1 whether a non-leaf node (has children)
                     also called an &quot;internal&quot; node
</pre> <h3>Min and Max</h3>
<p>&quot;Min&quot; and &quot;Max&quot; are the minimum or maximum of X and Y. The geometric interpretation of &quot;Min&quot; is to select X at any point above the X=Y diagonal or Y for any point below. Conversely &quot;Max&quot; is Y above and X below. On the X=Y diagonal itself X=Y=Min=Max.</p>

<pre>    Max=Y      / X=Y diagonal
    Min=X   | /
            |/
         ---o----
           /|
          / |     Max=X
         /        Min=Y
</pre>
<p>Min and Max can also be interpreted as counting which gnomon shaped line the X,Y falls on.</p>

<pre>    | | | |     Min=gnomon           2 ------------.  Max=gnomon
    | | | |                          1 ----------. |
    | | | |      ...                 0 --------o | |
    | | |  ------ 1                 -1 ------. | | |
    | | o-------- 0                 ...      | | | |
    |  ---------- -1                         | | | |
     ------------ -2                         | | | |
</pre> <h3>MinAbs</h3>
<p>MinAbs = min(abs(X),abs(Y)) can be interpreted geometrically as counting gnomons successively away from the origin. This is like Min above, but within the quadrant containing X,Y.</p>

<pre>         | | | | |          MinAbs=gnomon counted away from the origin
         | | | | |
    2 ---  | | |  ---- 2
    1 -----  |  ------ 1
    0 -------o-------- 0
    1 -----  |  ------ 1
    2 ---  | | |  ---- 2
         | | | | |
         | | | | |
</pre> <h3>MaxAbs</h3>
<p>MaxAbs = max(abs(X),abs(Y)) can be interpreted geometrically as counting successive squares around the origin.</p>

<pre>    +-----------+       MaxAbs=which square
    | +-------+ |
    | | +---+ | |
    | | | o | | |
    | | +---+ | |
    | +-------+ |
    +-----------+
</pre>
<p>For example Math::PlanePath::SquareSpiral loops around in squares and so its MaxAbs is unchanged until it steps out to the next bigger square.</p> <h3>Sum and Diff</h3>
<p>&quot;Sum&quot;=X+Y and &quot;DiffXY&quot;=X-Y can be interpreted geometrically as coordinates on 45-degree diagonals. Sum is a measure up along the leading diagonal and DiffXY down an anti-diagonal,</p>

<pre>    \           /
     \   s=X+Y /
      \       ^\
       \     /  \
        \ | /    v
         \|/      * d=X-Y
       ---o----
         /|\
        / | \
       /  |  \
      /       \
     /         \
    /           \
</pre>
<p>Or &quot;Sum&quot; can be thought of as a count of which anti-diagonal stripe contains X,Y, or a projection onto the X=Y leading diagonal.</p>

<pre>           Sum
    \     = anti-diag
     2      numbering          / / / /   DiffXY
    \ \       X+Y            -1 0 1 2   = diagonal
     1 2                     / / / /      numbering
    \ \ \                  -1 0 1 2         X-Y
     0 1 2                   / / /
      \ \ \                 0 1 2
</pre> <h3>DiffYX</h3>
<p>&quot;DiffYX&quot; = Y-X is simply the negative of DiffXY. It's included to give positive values on paths which are above the X=Y leading diagonal. For example DiffXY is positive in &quot;CoprimeColumns&quot; which is below X=Y, whereas DiffYX is positive in &quot;CellularRule&quot; which is above X=Y.</p> <h3>SumAbs</h3>
<p>&quot;SumAbs&quot; = abs(X)+abs(Y) is similar to the projection described above for Sum or Diff, but SumAbs projects onto the central diagonal of whichever quadrant contains the X,Y. Or equivalently it's a numbering of anti-diagonals within that quadrant, so numbering which diamond shape the X,Y falls on.</p>

<pre>         |
        /|\       SumAbs = which diamond X,Y falls on
       / | \
      /  |  \
    -----o-----
      \  |  /
       \ | /
        \|/
         |
</pre>
<p>As an example, the &quot;DiamondSpiral&quot; path loops around on such diamonds, so its SumAbs is unchanged until completing a loop and stepping out to the next bigger.</p>
<p>SumAbs is also a &quot;taxi-cab&quot; or &quot;Manhattan&quot; distance, being how far to travel through a square-grid city to get to X,Y.</p>

<pre>    SumAbs = taxi-cab distance, by any square-grid travel
    +-----o       +--o          o
    |             |             |
    |          +--+       +-----+
    |          |          |
    *          *          *
</pre>
<p>If a path is entirely X&gt;=0,Y&gt;=0 in the first quadrant then Sum and SumAbs are identical.</p> <h3>AbsDiff</h3>
<p>&quot;AbsDiff&quot; = abs(X-Y) can be interpreted geometrically as the distance away from the X=Y diagonal, measured at right-angles to that line.</p>

<pre>     d=abs(X-Y)
           ^    / X=Y line
            \  /
             \/
             /\
            /  \
          |/    \
        --o--    \
         /|       v
        /           d=abs(X-Y)
</pre>
<p>If a path is entirely below the X=Y line, so X&gt;=Y, then AbsDiff is the same as DiffXY. Or if a path is entirely above the X=Y line, so Y&gt;=X, then AbsDiff is the same as DiffYX.</p> <h3>Radius and RSquared</h3>
<p>Radius and RSquared are per &quot;$path-&gt;n_to_radius()&quot; and &quot;$path-&gt;n_to_rsquared()&quot; respectively (see &quot;Coordinate Methods&quot; in Math::PlanePath).</p> <h3>TRadius and TRSquared</h3>
<p>&quot;TRadius&quot; and &quot;TRSquared&quot; are designed for use with points on a triangular lattice as per &quot;Triangular Lattice&quot; in Math::PlanePath. For points on the X axis TRSquared is the same as RSquared but off the axis Y is scaled up by factor <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3).</p>
<p>Most triangular paths use &quot;even&quot; points X==Y mod 2 and for them TRSquared is always even. Some triangular paths such as &quot;KochPeaks&quot; have an offset from the origin and use &quot;odd&quot; points X!=Y mod 2 and for them TRSquared is odd.</p> <h3>IntXY and FracXY</h3>
<p>&quot;IntXY&quot; = int(X/Y) is the quotient from X divide Y rounded to an integer towards zero. This is like the integer part of a fraction, for example X=9,Y=4 is 9/4 = 2+1/4 so IntXY=2. Negatives are reckoned with the fraction part negated too, so -2 1/4 is -2-1/4 and thus IntXY=-2.</p>
<p>Geometrically IntXY gives which wedge of slope 1, 2, 3, etc the point X,Y falls in. For example IntXY is 3 for all points in the wedge 3Y&lt;=X&lt;4Y.</p>

<pre>                               X=Y    X=2Y   X=3Y   X=4Y
    *  -2  *  -1  *   0  |  0   *  1   *  2   *   3  *
       *     *     *     |     *     *     *     *
          *    *    *    |    *    *    *    *
             *   *   *   |   *   *   *   *
                *  *  *  |  *  *  *  *
                   * * * | * * * *
                      ***|****
    ---------------------+----------------------------
                       **|**
                     * * | * *
                   *  *  |  *  *
                 *   *   |   *   *
               *    *    |    *    *
         2   *  1  *  0  |  0  * -1  *  -2
</pre>
<p>&quot;FracXY&quot; is the fraction part which goes with IntXY. In all cases</p>

<pre>    X/Y = IntXY + FracXY
</pre>
<p>IntXY rounds towards zero so the remaining FracXY has the same sign as IntXY.</p> <h3>BitAnd, BitOr, BitXor</h3>
<p>&quot;BitAnd&quot;, &quot;BitOr&quot; and &quot;BitXor&quot; treat negative X or negative Y as infinite twos-complement 1-bits, which means for example X=-1,Y=-2 has X bitand Y = -2.</p>

<pre>    ...11111111    X=-1
    ...11111110    Y=-2
    -----------
    ...11111110    X bitand Y = -2
</pre>
<p>This twos-complement is per &quot;Math::BigInt&quot; (which has bitwise operations in Perl 5.6 and up). The code here arranges the same on ordinary scalars.</p>
<p>If X or Y are not integers then the fractional parts are treated bitwise too, but currently only to limited precision.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::NumSeq for behaviour common to all sequence classes.</p>
<dl> 
<dt>&quot;$seq = Math::NumSeq::PlanePathCoord-&gt;new (planepath =&gt; $name, coordinate_type =&gt; $str)&quot;</dt> 
<dd>Create and return a new sequence object. The options are  <pre>    planepath          string, name of a PlanePath module
    planepath_object   PlanePath object
    coordinate_type    string, as described above
    </pre> <p>&quot;planepath&quot; can be either the module part such as &quot;SquareSpiral&quot; or a full class name &quot;Math::PlanePath::SquareSpiral&quot;.</p> </dd> 
<dt>&quot;$value = $seq-&gt;ith($i)&quot;</dt> 
<dd>Return the coordinate at N=$i in the PlanePath.</dd> 
<dt>&quot;$i = $seq-&gt;i_start()&quot;</dt> 
<dd>Return the first index $i in the sequence. This is the position &quot;rewind()&quot; returns to. <p>This is &quot;$path-&gt;n_start()&quot; from the PlanePath, since the i numbering is the N numbering of the underlying path. For some of the &quot;Math::NumSeq::OEIS&quot; generated sequences there may be a higher &quot;i_start()&quot; corresponding to a higher starting point in the OEIS, though this is slightly experimental.</p> </dd> 
<dt>&quot;$str = $seq-&gt;oeis_anum()&quot;</dt> 
<dd>Return the A-number (a string) for $seq in Sloane's Online Encyclopedia of Integer Sequences, or return &quot;undef&quot; if not in the OEIS or not known. <p>Known A-numbers are also presented through &quot;Math::NumSeq::OEIS::Catalogue&quot;. This means PlanePath related OEIS sequences can be created with &quot;Math::NumSeq::OEIS&quot; by giving their A-number in the usual way for that module.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::NumSeq, Math::NumSeq::PlanePathDelta, Math::NumSeq::PlanePathTurn, Math::NumSeq::PlanePathN, Math::NumSeq::OEIS</p>
<p>Math::PlanePath</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
