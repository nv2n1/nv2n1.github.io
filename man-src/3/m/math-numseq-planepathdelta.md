---
title: "Math::NumSeq::PlanePathDelta(3)"
name: "math-numseq-planepathdelta"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-numseq-planepathdelta/"
description: "Math::NumSeq::PlanePathDelta – sequence of changes and directions of PlanePath coordinates"
---

<p>Math::NumSeq::PlanePathDelta -- sequence of changes and directions of PlanePath coordinates</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::NumSeq::PlanePathDelta;
 my $seq = Math::NumSeq::PlanePathDelta-&gt;new
             (planepath =&gt; 'SquareSpiral',
              delta_type =&gt; 'dX');
 my ($i, $value) = $seq-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This is a tie-in to present coordinate changes and directions from a &quot;Math::PlanePath&quot; module in the form of a NumSeq sequence.</p>
<p>The &quot;delta_type&quot; choices are</p>

<pre>    &quot;dX&quot;         change in X coordinate
    &quot;dY&quot;         change in Y coordinate
    &quot;AbsdX&quot;      abs(dX)
    &quot;AbsdY&quot;      abs(dY)
    &quot;dSum&quot;       change in X+Y, equals dX+dY
    &quot;dSumAbs&quot;    change in abs(X)+abs(Y)
    &quot;dDiffXY&quot;    change in X-Y, equals dX-dY
    &quot;dDiffYX&quot;    change in Y-X, equals dY-dX
    &quot;dAbsDiff&quot;   change in abs(X-Y)
    &quot;dRadius&quot;    change in Radius sqrt(X^2+Y^2)
    &quot;dRSquared&quot;  change in RSquared X^2+Y^2
    &quot;Dir4&quot;       direction 0=East, 1=North, 2=West, 3=South
    &quot;TDir6&quot;      triangular 0=E, 1=NE, 2=NW, 3=W, 4=SW, 5=SE
</pre>
<p>In each case the value at i is per &quot;$path-&gt;n_to_dxdy($i)&quot;, being the change from N=i to N=i+1, or from N=i to N=i+arms for paths with multiple &quot;arms&quot; (thus following the arm). i values start from the usual &quot;$path-&gt;n_start()&quot;.</p> <h3>AbsdX,AbsdY</h3>
<p>If a path always steps NSEW by 1 then AbsdX and AbsdY behave as a boolean indicating horizontal or vertical step,</p>

<pre>    NSEW steps by 1 gives
    AbsdX = 0 vertical            AbsdY = 0 horizontal
            1 horizontal                  1 vertical
</pre>
<p>If a path includes diagonal steps by 1 then those diagonals are a non-zero delta, so the indication is then</p>

<pre>    NSEW and diagonals steps by 1 gives
    AbsdX = 0 vertical            AbsdY = 0 horizontal
            1 non-vertical                1 non-horizontal
              ie. horiz or diag             ie. vert or diag
</pre> <h3>dSum</h3>
<p>&quot;dSum&quot; is the change in X+Y and is also simply dX+dY since</p>

<pre>    dSum = (Xnext+Ynext) - (X+Y)
         = (Xnext-X) + (Ynext-Y)
         = dX + dY
</pre>
<p>The sum X+Y counts anti-diagonals, as described in Math::NumSeq::PlanePathCoord. dSum is therefore a move between diagonals, or 0 if a step stays within the same diagonal.</p>

<pre>               \
                \  ^  dSum &gt; 0      dSum = step dist to North-East
                 \/
                 /\
    dSum &lt; 0    v  \
                    \
</pre> <h3>dSumAbs</h3>
<p>&quot;dSumAbs&quot; is the change in the abs(X)+abs(Y) sum,</p>

<pre>    dSumAbs = (abs(Xnext)+abs(Ynext)) - (abs(X)+abs(Y))
</pre>
<p>As described in &quot;SumAbs&quot; in Math::NumSeq::PlanePathCoord, SumAbs is a &quot;Manhattan&quot; or &quot;taxi-cab&quot; distance from the origin, or equivalently a move between diamond-shaped rings.</p>
<p>For example &quot;DiamondSpiral&quot; follows a diamond shape ring around and so has dSumAbs=0 until stepping out to each next diamond with dSumAbs=1.</p>
<p>A path might make a big X,Y jump which is only a small change in SumAbs. For example &quot;PyramidRows&quot; in its default step=2 from the end of one row to the start of the next has dSumAbs=2.</p> <h3>dDiffXY and dDiffYX</h3>
<p>&quot;dDiffXY&quot; is the change in DiffXY = X-Y, which is also simply dX-dY since</p>

<pre>    dDiffXY = (Xnext-Ynext) - (X-Y)
            = (Xnext-X) - (Ynext-Y)
            = dX - dY
</pre>
<p>The difference X-Y counts diagonals downwards to the south-east as described in &quot;Sum and Diff&quot; in Math::NumSeq::PlanePathCoord. dDiffXY is therefore movement between those diagonals, or 0 if a step stays within the same diagonal.</p>

<pre>    dDiffXY &lt; 0       /
                  \  /             dDiffXY = step dist to South-East
                   \/
                   /\
                  /  v
                 /      dDiffXY &gt; 0
</pre>
<p>&quot;dDiffYX&quot; is the negative of dDiffXY. Whether X-Y or Y-X is desired depends on which way you want to measure diagonals, or which way around to have the sign for the changes. dDiffYX is based on Y-X and so counts diagonals upwards to the North-West.</p> <h3>dAbsDiff</h3>
<p>&quot;dAbsDiff&quot; is the change in AbsDiff = abs(X-Y). AbsDiff can be interpreted geometrically as distance from the leading diagonal, as described in &quot;AbsDiff&quot; in Math::NumSeq::PlanePathCoord. dAbsDiff is therefore movement closer to or further away from that leading diagonal, measuring perpendicular to it.</p>

<pre>                / X=Y line
               /
              /  ^
             /    \
            /      *  dAbsDiff move towards or away from X=Y line
          |/        \
        --o--        v
         /|
        /
</pre>
<p>When an X,Y jumps from one side of the diagonal to the other dAbsDiff is still the change in distance from the diagonal. So for example if X,Y is followed by the mirror point Y,X then dAbsDiff=0. That sort of thing happens for example in the &quot;Diagonals&quot; path when jumping from the end of one run to the start of the next. In the &quot;Diagonals&quot; case it's a move just 1 further away from the X=Y centre line even though it's a big jump in overall distance.</p> <h3>dRadius, dRSquared</h3>
<p>&quot;dRadius&quot; and &quot;dRSquared&quot; are the change in the Radius and RSquared as described in &quot;Radius and RSquared&quot; in Math::NumSeq::PlanePathCoord.</p>

<pre>    dRadius   = next_Radius   - Radius
    dRSquared = next_RSquared - RSquared
</pre>
<p>dRadius can be interpreted geometrically as movement towards (negative values) or away from (positive values) the origin, ignoring direction.</p>
<p>Notice that dRadius is not sqrt(dRSquared), since sqrt(n^2-t^2) != n-t unless n or t is zero. Here would mean a step either going to or coming from the origin 0,0.</p> <h3>Dir4</h3>
<p>&quot;Dir4&quot; is the curve step direction as an angle in the range 0 &lt;= Dir4 &lt; 4. The cardinal directions E,N,W,S are 0,1,2,3. Angles in between are a fraction.</p>

<pre>    Dir4 = atan2(dY,dX)  scaled as range 0 &lt;= Dir4 &lt; 4
    1.5   1   0.5
        \ | /
         \|/
    2 ----o---- 0
         /|\
        / | \
    2.5   3   3.5
</pre>
<p>If a row such as Y=-1,X&gt;0 just below the X axis is visited then the Dir4 approaches 4, without ever reaching it. The &quot;$seq-&gt;value_maximum()&quot; is 4 in this case, as a supremum.</p> <h3>TDir6</h3>
<p>&quot;TDir6&quot; is the curve step direction 0 &lt;= TDir6 &lt; 6 taken in the triangular style of &quot;Triangular Lattice&quot; in Math::PlanePath. So dX=1,dY=1 is taken to be 60 degrees which is TDir6=1.</p>

<pre>      2   1.5   1        TDir6
         \ | /
          \|/
      3 ---o--- 0
          /|\
         / | \
      4   4.5   5
</pre>
<p>Angles in between the six cardinal directions are fractions. North is 1.5 and South is 4.5.</p>
<p>The direction angle is calculated as if dY was scaled by a factor <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3) to make the lattice into equilateral triangles, or equivalently as a circle stretched vertically by <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3) to become an ellipse.</p>

<pre>    TDir6 = atan2(dY*sqrt(3), dX)      in range 0 &lt;= TDir6 &lt; 6
</pre>
<p>Notice that angles on the axes dX=0 or dY=0 are not changed by the <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3) factor. So TDir6 has ENWS 0, 1.5, 3, 4.5 which is steps of 1.5. Verticals North and South normally don't occur in the triangular lattice paths which go by unit steps, but TDir6 can be applied on any path.</p>
<p>The <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3) factor increases angles in the middle of the quadrants. For example dX=1,dY=1 becomes TDir6=1 whereas a plain angle would be only 45/360*6=0.75 in the same 0 to 6 scale. The <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3) is a continuous scaling, so a plain angle and a TDir6 are a one-to-one mapping. As the direction progresses through the quadrant TDir6 grows first faster and then slower than the plain angle.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::NumSeq for behaviour common to all sequence classes.</p>
<dl> 
<dt>&quot;$seq = Math::NumSeq::PlanePathDelta-&gt;new (key=&gt;value,...)&quot;</dt> 
<dd>Create and return a new sequence object. The options are  <pre>    planepath          string, name of a PlanePath module
    planepath_object   PlanePath object
    delta_type         string, as described above
    </pre> <p>&quot;planepath&quot; can be either the module part such as &quot;SquareSpiral&quot; or a full class name &quot;Math::PlanePath::SquareSpiral&quot;.</p> </dd> 
<dt>&quot;$value = $seq-&gt;ith($i)&quot;</dt> 
<dd>Return the change at N=$i in the PlanePath.</dd> 
<dt>&quot;$i = $seq-&gt;i_start()&quot;</dt> 
<dd>Return the first index $i in the sequence. This is the position &quot;$seq-&gt;rewind()&quot; returns to. <p>This is &quot;$path-&gt;n_start()&quot; from the PlanePath.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Some path sequences don't have &quot;oeis_anum()&quot; and are not available through Math::NumSeq::OEIS entry due to the path &quot;n_start()&quot; not matching the OEIS &quot;offset&quot;. Paths with an &quot;n_start&quot; parameter have suitable adjustments applied, but those without are omitted from the Math::NumSeq::OEIS mechanism presently.</p> <h2>SEE ALSO</h2>
<p>Math::NumSeq, Math::NumSeq::PlanePathCoord, Math::NumSeq::PlanePathTurn, Math::NumSeq::PlanePathN</p>
<p>Math::PlanePath</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
