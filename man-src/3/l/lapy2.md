---
title: "lapy2(3)"
name: "lapy2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lapy2/"
description: "lapy2 – lapy2: robust sqrt( x^2 + y^2 )"
---

<p>lapy2 – lapy2: robust sqrt( x^2 + y^2 )</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>double precision function dlapy2 (x, y) DLAPY2 returns sqrt(x2+y2). real function slapy2 (x, y) SLAPY2 returns sqrt(x2+y2).</p> <h2>Function Documentation</h2> <h3>double precision function dlapy2 (double precision x, double precision y)</h3>
<p><b>DLAPY2</b> returns sqrt(x2+y2).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAPY2 returns sqrt(x**2+y**2), taking care not to cause unnecessary
!&gt; overflow and unnecessary underflow.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>X</i></p>
<pre>!&gt;          X is DOUBLE PRECISION
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION
!&gt;          X and Y specify the values x and y.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function slapy2 (real x, real y)</h3>
<p><b>SLAPY2</b> returns sqrt(x2+y2).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAPY2 returns sqrt(x**2+y**2), taking care not to cause unnecessary
!&gt; overflow and unnecessary underflow.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>X</i></p>
<pre>!&gt;          X is REAL
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL
!&gt;          X and Y specify the values x and y.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
