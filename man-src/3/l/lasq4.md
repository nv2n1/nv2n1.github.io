---
title: "lasq4(3)"
name: "lasq4"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasq4/"
description: "lasq4 – lasq4: dqds step"
---

<p>lasq4 – lasq4: dqds step</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasq4 (i0, n0, z, pp, n0in, dmin, dmin1, dmin2, dn, dn1, dn2, tau, ttype, g) DLASQ4 computes an approximation to the smallest eigenvalue using values of d from the previous transform. Used by sbdsqr. subroutine slasq4 (i0, n0, z, pp, n0in, dmin, dmin1, dmin2, dn, dn1, dn2, tau, ttype, g) SLASQ4 computes an approximation to the smallest eigenvalue using values of d from the previous transform. Used by sbdsqr.</p> <h2>Function Documentation</h2> <h3>subroutine dlasq4 (integer i0, integer n0, double precision, dimension( * ) z, integer pp, integer n0in, double precision dmin, double precision dmin1, double precision dmin2, double precision dn, double precision dn1, double precision dn2, double precision tau, integer ttype, double precision g)</h3>
<p><b>DLASQ4</b> computes an approximation to the smallest eigenvalue using values of d from the previous transform. Used by sbdsqr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASQ4 computes an approximation TAU to the smallest eigenvalue
!&gt; using values of d from the previous transform.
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

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( 4*N0 )
!&gt;        Z holds the qd array.
!&gt; </pre>
<p><i>PP</i></p>

<pre>!&gt;          PP is INTEGER
!&gt;        PP=0 for ping, PP=1 for pong.
!&gt; </pre>
<p><i>N0IN</i></p>

<pre>!&gt;          N0IN is INTEGER
!&gt;        The value of N0 at start of EIGTEST.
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
!&gt;        d(N)
!&gt; </pre>
<p><i>DN1</i></p>

<pre>!&gt;          DN1 is DOUBLE PRECISION
!&gt;        d(N-1)
!&gt; </pre>
<p><i>DN2</i></p>

<pre>!&gt;          DN2 is DOUBLE PRECISION
!&gt;        d(N-2)
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION
!&gt;        This is the shift.
!&gt; </pre>
<p><i>TTYPE</i></p>

<pre>!&gt;          TTYPE is INTEGER
!&gt;        Shift type.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is DOUBLE PRECISION
!&gt;        G is passed as an argument in order to save its value between
!&gt;        calls to DLASQ4.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  CNST1 = 9/16
!&gt; </pre> <h3>subroutine slasq4 (integer i0, integer n0, real, dimension( * ) z, integer pp, integer n0in, real dmin, real dmin1, real dmin2, real dn, real dn1, real dn2, real tau, integer ttype, real g)</h3>
<p><b>SLASQ4</b> computes an approximation to the smallest eigenvalue using values of d from the previous transform. Used by sbdsqr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASQ4 computes an approximation TAU to the smallest eigenvalue
!&gt; using values of d from the previous transform.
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

<pre>!&gt;          Z is REAL array, dimension ( 4*N0 )
!&gt;        Z holds the qd array.
!&gt; </pre>
<p><i>PP</i></p>

<pre>!&gt;          PP is INTEGER
!&gt;        PP=0 for ping, PP=1 for pong.
!&gt; </pre>
<p><i>N0IN</i></p>

<pre>!&gt;          N0IN is INTEGER
!&gt;        The value of N0 at start of EIGTEST.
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
!&gt;        d(N)
!&gt; </pre>
<p><i>DN1</i></p>

<pre>!&gt;          DN1 is REAL
!&gt;        d(N-1)
!&gt; </pre>
<p><i>DN2</i></p>

<pre>!&gt;          DN2 is REAL
!&gt;        d(N-2)
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL
!&gt;        This is the shift.
!&gt; </pre>
<p><i>TTYPE</i></p>

<pre>!&gt;          TTYPE is INTEGER
!&gt;        Shift type.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is REAL
!&gt;        G is passed as an argument in order to save its value between
!&gt;        calls to SLASQ4.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  CNST1 = 9/16
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
