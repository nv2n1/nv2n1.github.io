---
title: "Math::PlanePath::ComplexRevolving(3)"
name: "math-planepath-complexrevolving"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-complexrevolving/"
description: "Math::PlanePath::ComplexRevolving – points in revolving complex base i+1"
---

<p>Math::PlanePath::ComplexRevolving -- points in revolving complex base i+1</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::ComplexRevolving;
 my $path = Math::PlanePath::ComplexRevolving-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path traverses points by a complex number base i+1 with turn factor i (+90 degrees) at each 1 bit. This is the &quot;revolving binary representation&quot; of Knuth's Seminumerical Algorithms section 4.1 exercise 28.</p>

<pre>             54 51       38 35            5
          60 53       44 37               4
    39 46 43 58 23 30 27 42               3
       45  8 57  4 29 56 41 52            2
          31  6  3  2 15 22 19 50         1
    16    12  5  0  1 28 21    49     &lt;- Y=0
    55 62 59 10  7 14 11 26              -1
       61 24  9 20 13 40 25 36           -2
          47       18 63       34        -3
    32          48 17          33        -4
                 ^
    -4 -3 -2 -1 X=0 1  2  3  4  5
</pre>
<p>The 1 bits in N are exponents e0 to et, in increasing order,</p>

<pre>    N = 2^e0 + 2^e1 + ... + 2^et        e0 &lt; e1 &lt; ... &lt; et
</pre>
<p>and are applied to a base b=i+1 as</p>

<pre>    X+iY = b^e0 + i * b^e1 + i^2 * b^e2 + ... + i^t * b^et
</pre>
<p>Each 2^ek has become b^ek base b=i+1. The i^k is an extra factor i at each 1 bit of N, causing a rotation by +90 degrees for the bits above it. Notice the factor is i^k not i^ek, ie. it increments only with the 1-bits of N, not the whole exponent.</p>
<p>A single bit N=2^k is the simplest and is X+iY=(i+1)^k. These N=1,2,4,8,16,etc are at successive angles 45, 90, 135, etc degrees (the same as in &quot;ComplexPlus&quot;). But points N=2^k+1 with two bits means X+iY=(i+1) + i*(i+1)^k and that factor &quot;i*&quot; is a rotation by 90 degrees so points N=3,5,9,17,33,etc are in the next quadrant around from their preceding 2,4,8,16,32.</p>
<p>As per the exercise in Knuth it's reasonably easy to show that this calculation is a one-to-one mapping between integer N and complex integer X+iY, so the path covers the plane and visits all points once each.</p> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::ComplexRevolving-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd> 
<dt>&quot;($x,$y) = $path-&gt;n_to_xy ($n)&quot;</dt> 
<dd>Return the X,Y coordinates of point number $n on the path. Points begin at 0 and if &quot;$n &lt; 0&quot; then the return is an empty list.</dd>
</dl> <h3>Level Methods</h3>
<dl> 
<dt>&quot;($n_lo, $n_hi) = $path-&gt;level_to_n_range($level)&quot;</dt> 
<dd>Return &quot;(0, 2**$level - 1)&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::ComplexMinus, Math::PlanePath::ComplexPlus, Math::PlanePath::DragonCurve</p>
<p>Donald Knuth, &quot;The Art of Computer Programming&quot;, volume 2 &quot;Seminumerical Algorithms&quot;, section 4.1 exercise 28.</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
