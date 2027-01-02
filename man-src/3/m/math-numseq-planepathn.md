---
title: "Math::NumSeq::PlanePathN(3)"
name: "math-numseq-planepathn"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-numseq-planepathn/"
description: "Math::NumSeq::PlanePathN – sequence of N values from PlanePath module"
---

<p>Math::NumSeq::PlanePathN -- sequence of N values from PlanePath module</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::NumSeq::PlanePathN;
 my $seq = Math::NumSeq::PlanePathN-&gt;new (planepath =&gt; 'SquareSpiral',
                                          line_type =&gt; 'X_axis');
 my ($i, $value) = $seq-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This module presents N values from a &quot;Math::PlanePath&quot; as a sequence. The default is the X axis, or the &quot;line_type&quot; parameter (a string) can choose among</p>

<pre>    &quot;X_axis&quot;        X axis (positive part)
    &quot;Y_axis&quot;        Y axis (positive part)
    &quot;X_neg&quot;         X negative axis
    &quot;Y_neg&quot;         Y negative axis
    &quot;Diagonal&quot;      leading diagonal X=i, Y=i
    &quot;Diagonal_NW&quot;   north-west diagonal X=-i, Y=i
    &quot;Diagonal_SW&quot;   south-west diagonal X=-i, Y=-i
    &quot;Diagonal_SE&quot;   south-east diagonal X=i, Y=-i
    &quot;Depth_start&quot;   first N at depth=i
    &quot;Depth_end&quot;     last N at depth=i
</pre>
<p>For example the &quot;SquareSpiral&quot; X axis starts i=0 with values 1, 2, 11, 28, 53, 86, etc.</p>
<p>&quot;X_neg&quot;, &quot;Y_neg&quot;, &quot;Diagonal_NW&quot;, etc, on paths which don't traverse negative X or Y have just a single value from X=0,Y=0.</p>
<p>The behaviour on paths which visit only some of the points on the respective axis is unspecified as yet, as is behaviour on paths with repeat points, such as the &quot;DragonCurve&quot;.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::NumSeq for behaviour common to all sequence classes.</p>
<dl> 
<dt>&quot;$seq = Math::NumSeq::PlanePathN-&gt;new (key=&gt;value,...)&quot;</dt> 
<dd>Create and return a new sequence object. The options are  <pre>    planepath          string, name of a PlanePath module
    planepath_object   PlanePath object
    line_type          string, as described above
    </pre> <p>&quot;planepath&quot; can be either the module part such as &quot;SquareSpiral&quot; or a full class name &quot;Math::PlanePath::SquareSpiral&quot;.</p> </dd> 
<dt>&quot;$value = $seq-&gt;ith($i)&quot;</dt> 
<dd>Return the N value at $i in the PlanePath. $i gives a position on the respective &quot;line_type&quot;, so the X,Y to lookup a &quot;$value=N&quot; is  <pre>     X,Y       line_type
    -----      ---------
    $i, 0      &quot;X_axis&quot;
    0, $i      &quot;Y_axis&quot;
    -$i, 0     &quot;X_neg&quot;
    0, -$i     &quot;Y_neg&quot;
    $i, $i     &quot;Diagonal&quot;
    $i, -$i    &quot;Diagonal_NW&quot;
    -$i, -$i   &quot;Diagonal_SW&quot;
    $i, -$i    &quot;Diagonal_SE&quot;
    </pre> </dd> 
<dt>&quot;$bool = $seq-&gt;pred($value)&quot;</dt> 
<dd>Return true if $value occurs in the sequence. <p>This means $value is an integer N which is on the respective &quot;line_type&quot;, ie. that &quot;($path-&gt;n_to_xy($value)&quot; is on the line type.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::NumSeq, Math::NumSeq::PlanePathCoord, Math::NumSeq::PlanePathDelta</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
