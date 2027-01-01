---
title: "lasq3(3)"
name: "lasq3"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasq3/"
description: "lasq3 – lasq3: dqds step"
---

<p>lasq3 – lasq3: dqds step</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasq3 (i0, n0, z, pp, dmin, sigma, desig, qmax, nfail, iter, ndiv, ieee, ttype, dmin1, dmin2, dn, dn1, dn2, g, tau) DLASQ3 checks for deflation, computes a shift and calls dqds. Used by sbdsqr. subroutine slasq3 (i0, n0, z, pp, dmin, sigma, desig, qmax, nfail, iter, ndiv, ieee, ttype, dmin1, dmin2, dn, dn1, dn2, g, tau) SLASQ3 checks for deflation, computes a shift and calls dqds. Used by sbdsqr.</p> <h2>Function Documentation</h2> <h3>subroutine dlasq3 (integer i0, integer n0, double precision, dimension( * ) z, integer pp, double precision dmin, double precision sigma, double precision desig, double precision qmax, integer nfail, integer iter, integer ndiv, logical ieee, integer ttype, double precision dmin1, double precision dmin2, double precision dn, double precision dn1, double precision dn2, double precision g, double precision tau)</h3>
<p><b>DLASQ3</b> checks for deflation, computes a shift and calls dqds. Used by sbdsqr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASQ3 checks for deflation, computes a shift (TAU) and calls dqds.
!&gt; In case of failure it changes shifts, and tries again until output
!&gt; is positive.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>I0</i></p>
<pre>!&gt;          I0 is INTEGER
!&gt;         First index.
!&gt; </pre>
<p><i>N0</i></p>

<pre>!&gt;          N0 is INTEGER
!&gt;         Last index.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( 4*N0 )
!&gt;         Z holds the qd array.
!&gt; </pre>
<p><i>PP</i></p>

<pre>!&gt;          PP is INTEGER
!&gt;         PP=0 for ping, PP=1 for pong.
!&gt;         PP=2 indicates that flipping was applied to the Z array
!&gt;         and that the initial tests for deflation should not be
!&gt;         performed.
!&gt; </pre>
<p><i>DMIN</i></p>

<pre>!&gt;          DMIN is DOUBLE PRECISION
!&gt;         Minimum value of d.
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is DOUBLE PRECISION
!&gt;         Sum of shifts used in current segment.
!&gt; </pre>
<p><i>DESIG</i></p>

<pre>!&gt;          DESIG is DOUBLE PRECISION
!&gt;         Lower order part of SIGMA
!&gt; </pre>
<p><i>QMAX</i></p>

<pre>!&gt;          QMAX is DOUBLE PRECISION
!&gt;         Maximum value of q.
!&gt; </pre>
<p><i>NFAIL</i></p>

<pre>!&gt;          NFAIL is INTEGER
!&gt;         Increment NFAIL by 1 each time the shift was too big.
!&gt; </pre>
<p><i>ITER</i></p>

<pre>!&gt;          ITER is INTEGER
!&gt;         Increment ITER by 1 for each iteration.
!&gt; </pre>
<p><i>NDIV</i></p>

<pre>!&gt;          NDIV is INTEGER
!&gt;         Increment NDIV by 1 for each division.
!&gt; </pre>
<p><i>IEEE</i></p>

<pre>!&gt;          IEEE is LOGICAL
!&gt;         Flag for IEEE or non IEEE arithmetic (passed to DLASQ5).
!&gt; </pre>
<p><i>TTYPE</i></p>

<pre>!&gt;          TTYPE is INTEGER
!&gt;         Shift type.
!&gt; </pre>
<p><i>DMIN1</i></p>

<pre>!&gt;          DMIN1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>DMIN2</i></p>

<pre>!&gt;          DMIN2 is DOUBLE PRECISION
!&gt; </pre>
<p><i>DN</i></p>

<pre>!&gt;          DN is DOUBLE PRECISION
!&gt; </pre>
<p><i>DN1</i></p>

<pre>!&gt;          DN1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>DN2</i></p>

<pre>!&gt;          DN2 is DOUBLE PRECISION
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is DOUBLE PRECISION
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION
!&gt;
!&gt;         These are passed as arguments in order to save their values
!&gt;         between calls to DLASQ3.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slasq3 (integer i0, integer n0, real, dimension( * ) z, integer pp, real dmin, real sigma, real desig, real qmax, integer nfail, integer iter, integer ndiv, logical ieee, integer ttype, real dmin1, real dmin2, real dn, real dn1, real dn2, real g, real tau)</h3>
<p><b>SLASQ3</b> checks for deflation, computes a shift and calls dqds. Used by sbdsqr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASQ3 checks for deflation, computes a shift (TAU) and calls dqds.
!&gt; In case of failure it changes shifts, and tries again until output
!&gt; is positive.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>I0</i></p>
<pre>!&gt;          I0 is INTEGER
!&gt;         First index.
!&gt; </pre>
<p><i>N0</i></p>

<pre>!&gt;          N0 is INTEGER
!&gt;         Last index.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( 4*N0 )
!&gt;         Z holds the qd array.
!&gt; </pre>
<p><i>PP</i></p>

<pre>!&gt;          PP is INTEGER
!&gt;         PP=0 for ping, PP=1 for pong.
!&gt;         PP=2 indicates that flipping was applied to the Z array
!&gt;         and that the initial tests for deflation should not be
!&gt;         performed.
!&gt; </pre>
<p><i>DMIN</i></p>

<pre>!&gt;          DMIN is REAL
!&gt;         Minimum value of d.
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is REAL
!&gt;         Sum of shifts used in current segment.
!&gt; </pre>
<p><i>DESIG</i></p>

<pre>!&gt;          DESIG is REAL
!&gt;         Lower order part of SIGMA
!&gt; </pre>
<p><i>QMAX</i></p>

<pre>!&gt;          QMAX is REAL
!&gt;         Maximum value of q.
!&gt; </pre>
<p><i>NFAIL</i></p>

<pre>!&gt;          NFAIL is INTEGER
!&gt;         Increment NFAIL by 1 each time the shift was too big.
!&gt; </pre>
<p><i>ITER</i></p>

<pre>!&gt;          ITER is INTEGER
!&gt;         Increment ITER by 1 for each iteration.
!&gt; </pre>
<p><i>NDIV</i></p>

<pre>!&gt;          NDIV is INTEGER
!&gt;         Increment NDIV by 1 for each division.
!&gt; </pre>
<p><i>IEEE</i></p>

<pre>!&gt;          IEEE is LOGICAL
!&gt;         Flag for IEEE or non IEEE arithmetic (passed to SLASQ5).
!&gt; </pre>
<p><i>TTYPE</i></p>

<pre>!&gt;          TTYPE is INTEGER
!&gt;         Shift type.
!&gt; </pre>
<p><i>DMIN1</i></p>

<pre>!&gt;          DMIN1 is REAL
!&gt; </pre>
<p><i>DMIN2</i></p>

<pre>!&gt;          DMIN2 is REAL
!&gt; </pre>
<p><i>DN</i></p>

<pre>!&gt;          DN is REAL
!&gt; </pre>
<p><i>DN1</i></p>

<pre>!&gt;          DN1 is REAL
!&gt; </pre>
<p><i>DN2</i></p>

<pre>!&gt;          DN2 is REAL
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is REAL
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL
!&gt;
!&gt;         These are passed as arguments in order to save their values
!&gt;         between calls to SLASQ3.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
