---
title: "lartgs(3)"
name: "lartgs"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lartgs/"
description: "lartgs – lartgs: generate plane rotation for bidiag SVD"
---

<p>lartgs – lartgs: generate plane rotation for bidiag SVD</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlartgs (x, y, sigma, cs, sn) DLARTGS generates a plane rotation designed to introduce a bulge in implicit QR iteration for the bidiagonal SVD problem. subroutine slartgs (x, y, sigma, cs, sn) SLARTGS generates a plane rotation designed to introduce a bulge in implicit QR iteration for the bidiagonal SVD problem.</p> <h2>Function Documentation</h2> <h3>subroutine dlartgs (double precision x, double precision y, double precision sigma, double precision cs, double precision sn)</h3>
<p><b>DLARTGS</b> generates a plane rotation designed to introduce a bulge in implicit QR iteration for the bidiagonal SVD problem.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARTGS generates a plane rotation designed to introduce a bulge in
!&gt; Golub-Reinsch-style implicit QR iteration for the bidiagonal SVD
!&gt; problem. X and Y are the top-row entries, and SIGMA is the shift.
!&gt; The computed CS and SN define a plane rotation satisfying
!&gt;
!&gt;    [  CS  SN  ]  .  [ X^2 - SIGMA ]  =  [ R ],
!&gt;    [ -SN  CS  ]     [    X * Y    ]     [ 0 ]
!&gt;
!&gt; with R nonnegative.  If X^2 - SIGMA and X * Y are 0, then the
!&gt; rotation is by PI/2.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>X</i></p>
<pre>!&gt;          X is DOUBLE PRECISION
!&gt;          The (1,1) entry of an upper bidiagonal matrix.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION
!&gt;          The (1,2) entry of an upper bidiagonal matrix.
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is DOUBLE PRECISION
!&gt;          The shift.
!&gt; </pre>
<p><i>CS</i></p>

<pre>!&gt;          CS is DOUBLE PRECISION
!&gt;          The cosine of the rotation.
!&gt; </pre>
<p><i>SN</i></p>

<pre>!&gt;          SN is DOUBLE PRECISION
!&gt;          The sine of the rotation.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slartgs (real x, real y, real sigma, real cs, real sn)</h3>
<p><b>SLARTGS</b> generates a plane rotation designed to introduce a bulge in implicit QR iteration for the bidiagonal SVD problem.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARTGS generates a plane rotation designed to introduce a bulge in
!&gt; Golub-Reinsch-style implicit QR iteration for the bidiagonal SVD
!&gt; problem. X and Y are the top-row entries, and SIGMA is the shift.
!&gt; The computed CS and SN define a plane rotation satisfying
!&gt;
!&gt;    [  CS  SN  ]  .  [ X^2 - SIGMA ]  =  [ R ],
!&gt;    [ -SN  CS  ]     [    X * Y    ]     [ 0 ]
!&gt;
!&gt; with R nonnegative.  If X^2 - SIGMA and X * Y are 0, then the
!&gt; rotation is by PI/2.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>X</i></p>
<pre>!&gt;          X is REAL
!&gt;          The (1,1) entry of an upper bidiagonal matrix.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL
!&gt;          The (1,2) entry of an upper bidiagonal matrix.
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is REAL
!&gt;          The shift.
!&gt; </pre>
<p><i>CS</i></p>

<pre>!&gt;          CS is REAL
!&gt;          The cosine of the rotation.
!&gt; </pre>
<p><i>SN</i></p>

<pre>!&gt;          SN is REAL
!&gt;          The sine of the rotation.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
