---
title: "la_wwaddw(3)"
name: "la_wwaddw"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_wwaddw/"
description: "la_wwaddw – la_wwaddw: add to double-double or single-single vector"
---

<p>la_wwaddw – la_wwaddw: add to double-double or single-single vector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cla_wwaddw (n, x, y, w) CLA_WWADDW adds a vector into a doubled-single vector. subroutine dla_wwaddw (n, x, y, w) DLA_WWADDW adds a vector into a doubled-single vector. subroutine sla_wwaddw (n, x, y, w) SLA_WWADDW adds a vector into a doubled-single vector. subroutine zla_wwaddw (n, x, y, w) ZLA_WWADDW adds a vector into a doubled-single vector.</p> <h2>Function Documentation</h2> <h3>subroutine cla_wwaddw (integer n, complex, dimension( * ) x, complex, dimension( * ) y, complex, dimension( * ) w)</h3>
<p><b>CLA_WWADDW</b> adds a vector into a doubled-single vector.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLA_WWADDW adds a vector W into a doubled-single vector (X, Y).
!&gt;
!&gt;    This works for all extant IBM's hex and binary floating point
!&gt;    arithmetic, but not for decimal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;            The length of vectors X, Y, and W.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (N)
!&gt;            The first part of the doubled-single accumulation vector.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension (N)
!&gt;            The second part of the doubled-single accumulation vector.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (N)
!&gt;            The vector to be added.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dla_wwaddw (integer n, double precision, dimension( * ) x, double precision, dimension( * ) y, double precision, dimension( * ) w)</h3>
<p><b>DLA_WWADDW</b> adds a vector into a doubled-single vector.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DLA_WWADDW adds a vector W into a doubled-single vector (X, Y).
!&gt;
!&gt;    This works for all extant IBM's hex and binary floating point
!&gt;    arithmetic, but not for decimal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;            The length of vectors X, Y, and W.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (N)
!&gt;            The first part of the doubled-single accumulation vector.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension (N)
!&gt;            The second part of the doubled-single accumulation vector.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;            The vector to be added.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sla_wwaddw (integer n, real, dimension( * ) x, real, dimension( * ) y, real, dimension( * ) w)</h3>
<p><b>SLA_WWADDW</b> adds a vector into a doubled-single vector.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SLA_WWADDW adds a vector W into a doubled-single vector (X, Y).
!&gt;
!&gt;    This works for all extant IBM's hex and binary floating point
!&gt;    arithmetic, but not for decimal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;            The length of vectors X, Y, and W.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (N)
!&gt;            The first part of the doubled-single accumulation vector.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension (N)
!&gt;            The second part of the doubled-single accumulation vector.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;            The vector to be added.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zla_wwaddw (integer n, complex*16, dimension( * ) x, complex*16, dimension( * ) y, complex*16, dimension( * ) w)</h3>
<p><b>ZLA_WWADDW</b> adds a vector into a doubled-single vector.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLA_WWADDW adds a vector W into a doubled-single vector (X, Y).
!&gt;
!&gt;    This works for all extant IBM's hex and binary floating point
!&gt;    arithmetic, but not for decimal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;            The length of vectors X, Y, and W.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (N)
!&gt;            The first part of the doubled-single accumulation vector.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension (N)
!&gt;            The second part of the doubled-single accumulation vector.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (N)
!&gt;            The vector to be added.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
