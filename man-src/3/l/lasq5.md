---
title: "lasq5(3)"
name: "lasq5"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasq5/"
description: "lasq5 – lasq5: dqds step"
---

<p>lasq5 – lasq5: dqds step</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasq5 (i0, n0, z, pp, tau, sigma, dmin, dmin1, dmin2, dn, dnm1, dnm2, ieee, eps) DLASQ5 computes one dqds transform in ping-pong form. Used by sbdsqr and sstegr. subroutine slasq5 (i0, n0, z, pp, tau, sigma, dmin, dmin1, dmin2, dn, dnm1, dnm2, ieee, eps) SLASQ5 computes one dqds transform in ping-pong form. Used by sbdsqr and sstegr.</p> <h2>Function Documentation</h2> <h3>subroutine dlasq5 (integer i0, integer n0, double precision, dimension( * ) z, integer pp, double precision tau, double precision sigma, double precision dmin, double precision dmin1, double precision dmin2, double precision dn, double precision dnm1, double precision dnm2, logical ieee, double precision eps)</h3>
<p><b>DLASQ5</b> computes one dqds transform in ping-pong form. Used by sbdsqr and sstegr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASQ5 computes one dqds transform in ping-pong form, one
!&gt; version for IEEE machines another for non IEEE machines.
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
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION
!&gt;        This is the shift.
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is DOUBLE PRECISION
!&gt;        This is the accumulated shift up to this step.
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
!&gt; </pre>
<p><i>IEEE</i></p>

<pre>!&gt;          IEEE is LOGICAL
!&gt;        Flag for IEEE or non IEEE arithmetic.
!&gt; </pre>
<p><i>EPS</i></p>

<pre>!&gt;          EPS is DOUBLE PRECISION
!&gt;        This is the value of epsilon used.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slasq5 (integer i0, integer n0, real, dimension( * ) z, integer pp, real tau, real sigma, real dmin, real dmin1, real dmin2, real dn, real dnm1, real dnm2, logical ieee, real eps)</h3>
<p><b> SLASQ5 computes one dqds transform in ping-pong form. Used by sbdsqr and sstegr. </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASQ5 computes one dqds transform in ping-pong form, one
!&gt; version for IEEE machines another for non IEEE machines.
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
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL
!&gt;        This is the shift.
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is REAL
!&gt;        This is the accumulated shift up to this step.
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
!&gt; </pre>
<p><i>IEEE</i></p>

<pre>!&gt;          IEEE is LOGICAL
!&gt;        Flag for IEEE or non IEEE arithmetic.
!&gt; </pre>
<p><i>EPS</i></p>

<pre>!&gt;         EPS is REAL
!&gt;        This is the value of epsilon used.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
