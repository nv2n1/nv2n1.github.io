---
title: "Math::NumSeq::PlanePathTurn(3)"
name: "math-numseq-planepathturn"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-numseq-planepathturn/"
description: "Math::NumSeq::PlanePathTurn – turn sequence from PlanePath module"
---

<p>Math::NumSeq::PlanePathTurn -- turn sequence from PlanePath module</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::NumSeq::PlanePathTurn;
 my $seq = Math::NumSeq::PlanePathTurn-&gt;new (planepath =&gt; 'DragonCurve',
                                             turn_type =&gt; 'Left');
 my ($i, $value) = $seq-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This is a tie-in to present turns from a &quot;Math::PlanePath&quot; module in the form of a NumSeq sequence.</p>
<p>The &quot;turn_type&quot; choices are</p>

<pre>    &quot;Left&quot;         1=left,  0=right or straight
    &quot;Right&quot;        1=right, 0=left or straight
    &quot;Straight&quot;     1=straight, 0=left or right
    &quot;NotStraight&quot;  0=straight, 1=left or right
    &quot;LSR&quot;          1=left,  0=straight, -1=right
    &quot;SLR&quot;          0=straight, 1=left,  2=right
    &quot;SRL&quot;          0=straight, 1=right, 2=left
</pre>
<p>In each case the value at sequence index i is the turn at N=i,</p>

<pre>            i+1
             ^
             |
             |
    i-1 ---&gt; i     turn at i
                   first turn at i = n_start + 1
</pre>
<p>For multiple &quot;arms&quot; in the path, the turn follows that particular arm so locations of N = i-arms to i to i+arms. i values start &quot;n_start()+arms_count()&quot; so that i-arms is &quot;n_start()&quot; which is the first N on the path. A single arm path beginning N=0 has its first turn at i=1.</p>
<p>For &quot;Straight&quot;, &quot;LSR&quot;, &quot;SLR&quot;, and &quot;SRL&quot;, straight means either straight ahead or 180-degree reversal, ie. the direction N to N+1 is along the same line as N-1 to N was.</p>
<p>&quot;Left&quot; means to the left side of the N-1 to N line, so not straight or right. Similarly &quot;Right&quot; means to the right side of the N-1 to N line, so not straight or left.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::NumSeq for behaviour common to all sequence classes.</p>
<dl> 
<dt>&quot;$seq = Math::NumSeq::PlanePathTurn-&gt;new (key=&gt;value,...)&quot;</dt> 
<dd>Create and return a new sequence object. The options are  <pre>    planepath          string, name of a PlanePath module
    planepath_object   PlanePath object
    turn_type          string, as described above
    </pre> <p>&quot;planepath&quot; can be either the module part such as &quot;SquareSpiral&quot; or a full class name &quot;Math::PlanePath::SquareSpiral&quot;.</p> </dd> 
<dt>&quot;$value = $seq-&gt;ith($i)&quot;</dt> 
<dd>Return the turn at N=$i in the PlanePath.</dd> 
<dt>&quot;$bool = $seq-&gt;pred($value)&quot;</dt> 
<dd>Return true if $value occurs as a turn. Often this is merely the possible turn values 1,0,-1, etc, but some spiral paths for example only go left or straight in which case only 1 and 0 occur and &quot;pred()&quot; reflects that.</dd> 
<dt>&quot;$i = $seq-&gt;i_start()&quot;</dt> 
<dd>Return the first index $i in the sequence. This is the position &quot;rewind()&quot; returns to. <p>This is &quot;$path-&gt;n_start() - $path-&gt;arms_count()&quot; from the PlanePath object.</p> </dd>
</dl> <h2>FORMULAS</h2> <h3>Turn Left or Right</h3>
<p>A turn left or right is identified by considering the dX,dY at N-1 and at N.</p>

<pre>    N+1      *
             |
             |
             |   dx2,dy2
             |
    N        *
            /
           /
          /  dx1,dy1
    N-1  *
</pre>
<p>With the two vectors dx1,dy1 and dx2,dy2 at a common origin, if the dx2,dy2 is &quot;above&quot; the dx1,dy1 line then it's a turn to the left, or below is a turn to the right</p>

<pre>    dx2,dy2
       *
       ^   * dx1,dy1
       |  ^
       | /
       |/
       o
</pre>
<p>At dx2, the Y value of the dx1,dy1 vector is</p>

<pre>    cmpY = dx2 * dy1/dx1           if dx1 != 0
    left if dy2 &gt; cmpY
            dy2 &gt; dx2 * dy1/dx1
       so   dy2 * dx1 &gt; dx2 * dy1
</pre>
<p>This cross-product comparison dy2*dx1 &gt; dx2*dy1 works when dx1=0 too, ie. when dx1,dy1 is vertical</p>

<pre>    left if dy2 * 0 &gt; dx2 * dy1
                  0 &gt; dx2*dy1
    good, left if dx2 and dy1 opposite signs
</pre>
<p>So</p>

<pre>    dy2*dx1 &gt; dx2*dy1      left
    dy2*dx1 &lt; dx2*dy1      right
    dy2*dx1 = dx2*dy1      straight, including 180 degree reverse
</pre> <h2>SEE ALSO</h2>
<p>Math::NumSeq, Math::NumSeq::PlanePathCoord, Math::NumSeq::PlanePathDelta, Math::NumSeq::PlanePathN</p>
<p>Math::NumberCruncher has a &quot;Clockwise()&quot; turn calculator</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
