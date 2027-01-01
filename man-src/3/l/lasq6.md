---
title: "lasq6(3)"
name: "lasq6"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasq6/"
description: "lasq6 – lasq6: dqds step"
---

<p>lasq6 – lasq6: dqds step</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasq6 (i0, n0, z, pp, dmin, dmin1, dmin2, dn, dnm1, dnm2) DLASQ6 computes one dqd transform in ping-pong form. Used by sbdsqr and sstegr. subroutine slasq6 (i0, n0, z, pp, dmin, dmin1, dmin2, dn, dnm1, dnm2) SLASQ6 computes one dqd transform in ping-pong form. Used by sbdsqr and sstegr.</p> <h2>Function Documentation</h2> <h3>subroutine dlasq6 (integer i0, integer n0, double precision, dimension( * ) z, integer pp, double precision dmin, double precision dmin1, double precision dmin2, double precision dn, double precision dnm1, double precision dnm2)</h3>
<p><b>DLASQ6</b> computes one dqd transform in ping-pong form. Used by sbdsqr and sstegr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASQ6 computes one dqd (shift equal to zero) transform in
!&gt; ping-pong form, with protection against underflow and overflow.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>I0</i></p>
<pre>!&gt;          I0 is INTEGER
!&gt;        First index.
!&gt; </pre>
<p><i>N0</i></p>

<pre>!&gt;          N0 is INTEGER
!&gt;        Last index.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( 4*N )
!&gt;        Z holds the qd array. EMIN is stored in Z(4*N0) to avoid
!&gt;        an extra argument.
!&gt; </pre>
<p><i>PP</i></p>

<pre>!&gt;          PP is INTEGER
!&gt;        PP=0 for ping, PP=1 for pong.
!&gt; </pre>
<p><i>DMIN</i></p>

<pre>!&gt;          DMIN is DOUBLE PRECISION
!&gt;        Minimum value of d.
!&gt; </pre>
<p><i>DMIN1</i></p>

<pre>!&gt;          DMIN1 is DOUBLE PRECISION
!&gt;        Minimum value of d, excluding D( N0 ).
!&gt; </pre>
<p><i>DMIN2</i></p>

<pre>!&gt;          DMIN2 is DOUBLE PRECISION
!&gt;        Minimum value of d, excluding D( N0 ) and D( N0-1 ).
!&gt; </pre>
<p><i>DN</i></p>

<pre>!&gt;          DN is DOUBLE PRECISION
!&gt;        d(N0), the last value of d.
!&gt; </pre>
<p><i>DNM1</i></p>

<pre>!&gt;          DNM1 is DOUBLE PRECISION
!&gt;        d(N0-1).
!&gt; </pre>
<p><i>DNM2</i></p>

<pre>!&gt;          DNM2 is DOUBLE PRECISION
!&gt;        d(N0-2).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slasq6 (integer i0, integer n0, real, dimension( * ) z, integer pp, real dmin, real dmin1, real dmin2, real dn, real dnm1, real dnm2)</h3>
<p><b>SLASQ6</b> computes one dqd transform in ping-pong form. Used by sbdsqr and sstegr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASQ6 computes one dqd (shift equal to zero) transform in
!&gt; ping-pong form, with protection against underflow and overflow.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>I0</i></p>
<pre>!&gt;          I0 is INTEGER
!&gt;        First index.
!&gt; </pre>
<p><i>N0</i></p>

<pre>!&gt;          N0 is INTEGER
!&gt;        Last index.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( 4*N )
!&gt;        Z holds the qd array. EMIN is stored in Z(4*N0) to avoid
!&gt;        an extra argument.
!&gt; </pre>
<p><i>PP</i></p>

<pre>!&gt;          PP is INTEGER
!&gt;        PP=0 for ping, PP=1 for pong.
!&gt; </pre>
<p><i>DMIN</i></p>

<pre>!&gt;          DMIN is REAL
!&gt;        Minimum value of d.
!&gt; </pre>
<p><i>DMIN1</i></p>

<pre>!&gt;          DMIN1 is REAL
!&gt;        Minimum value of d, excluding D( N0 ).
!&gt; </pre>
<p><i>DMIN2</i></p>

<pre>!&gt;          DMIN2 is REAL
!&gt;        Minimum value of d, excluding D( N0 ) and D( N0-1 ).
!&gt; </pre>
<p><i>DN</i></p>

<pre>!&gt;          DN is REAL
!&gt;        d(N0), the last value of d.
!&gt; </pre>
<p><i>DNM1</i></p>

<pre>!&gt;          DNM1 is REAL
!&gt;        d(N0-1).
!&gt; </pre>
<p><i>DNM2</i></p>

<pre>!&gt;          DNM2 is REAL
!&gt;        d(N0-2).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
