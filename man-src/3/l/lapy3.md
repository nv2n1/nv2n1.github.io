---
title: "lapy3(3)"
name: "lapy3"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lapy3/"
description: "lapy3 – lapy3: robust sqrt( x^2 + y^2 + z^2 )"
---

<p>lapy3 – lapy3: robust sqrt( x^2 + y^2 + z^2 )</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>double precision function dlapy3 (x, y, z) DLAPY3 returns sqrt(x2+y2+z2). real function slapy3 (x, y, z) SLAPY3 returns sqrt(x2+y2+z2).</p> <h2>Function Documentation</h2> <h3>double precision function dlapy3 (double precision x, double precision y, double precision z)</h3>
<p><b>DLAPY3</b> returns sqrt(x2+y2+z2).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAPY3 returns sqrt(x**2+y**2+z**2), taking care not to cause
!&gt; unnecessary overflow and unnecessary underflow.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>X</i></p>
<pre>!&gt;          X is DOUBLE PRECISION
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION
!&gt;          X, Y and Z specify the values x, y and z.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function slapy3 (real x, real y, real z)</h3>
<p><b>SLAPY3</b> returns sqrt(x2+y2+z2).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAPY3 returns sqrt(x**2+y**2+z**2), taking care not to cause
!&gt; unnecessary overflow and unnecessary underflow.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>X</i></p>
<pre>!&gt;          X is REAL
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL
!&gt;          X, Y and Z specify the values x, y and z.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
