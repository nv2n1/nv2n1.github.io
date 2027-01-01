---
title: "larrk(3)"
name: "larrk"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larrk/"
description: "larrk – larrk: step in stemr, compute one eigval"
---

<p>larrk – larrk: step in stemr, compute one eigval</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlarrk (n, iw, gl, gu, d, e2, pivmin, reltol, w, werr, info) DLARRK computes one eigenvalue of a symmetric tridiagonal matrix T to suitable accuracy. subroutine slarrk (n, iw, gl, gu, d, e2, pivmin, reltol, w, werr, info) SLARRK computes one eigenvalue of a symmetric tridiagonal matrix T to suitable accuracy.</p> <h2>Function Documentation</h2> <h3>subroutine dlarrk (integer n, integer iw, double precision gl, double precision gu, double precision, dimension( * ) d, double precision, dimension( * ) e2, double precision pivmin, double precision reltol, double precision w, double precision werr, integer info)</h3>
<p><b>DLARRK</b> computes one eigenvalue of a symmetric tridiagonal matrix T to suitable accuracy.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARRK computes one eigenvalue of a symmetric tridiagonal
!&gt; matrix T to suitable accuracy. This is an auxiliary code to be
!&gt; called from DSTEMR.
!&gt;
!&gt; To avoid overflow, the matrix must be scaled so that its
!&gt; largest element is no greater than overflow**(1/2) * underflow**(1/4) in absolute value, and for greatest
!&gt; accuracy, it should not be much smaller than that.
!&gt;
!&gt; See W. Kahan , Report CS41, Computer Science Dept., Stanford
!&gt; University, July 21, 1966.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the tridiagonal matrix T.  N &gt;= 0.
!&gt; </pre>
<p><i>IW</i></p>

<pre>!&gt;          IW is INTEGER
!&gt;          The index of the eigenvalues to be returned.
!&gt; </pre>
<p><i>GL</i></p>

<pre>!&gt;          GL is DOUBLE PRECISION
!&gt; </pre>
<p><i>GU</i></p>

<pre>!&gt;          GU is DOUBLE PRECISION
!&gt;          An upper and a lower bound on the eigenvalue.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) squared off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;          The minimum pivot allowed in the Sturm sequence for T.
!&gt; </pre>
<p><i>RELTOL</i></p>

<pre>!&gt;          RELTOL is DOUBLE PRECISION
!&gt;          The minimum relative width of an interval.  When an interval
!&gt;          is narrower than RELTOL times the larger (in
!&gt;          magnitude) endpoint, then it is considered to be
!&gt;          sufficiently small, i.e., converged.  Note: this should
!&gt;          always be at least radix*machine epsilon.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is DOUBLE PRECISION
!&gt;          The error bound on the corresponding eigenvalue approximation
!&gt;          in W.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:       Eigenvalue converged
!&gt;          = -1:      Eigenvalue did NOT converge
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  FUDGE   DOUBLE PRECISION, default = 2
!&gt;          A  to widen the Gershgorin intervals.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slarrk (integer n, integer iw, real gl, real gu, real, dimension( * ) d, real, dimension( * ) e2, real pivmin, real reltol, real w, real werr, integer info)</h3>
<p><b>SLARRK</b> computes one eigenvalue of a symmetric tridiagonal matrix T to suitable accuracy.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARRK computes one eigenvalue of a symmetric tridiagonal
!&gt; matrix T to suitable accuracy. This is an auxiliary code to be
!&gt; called from SSTEMR.
!&gt;
!&gt; To avoid overflow, the matrix must be scaled so that its
!&gt; largest element is no greater than overflow**(1/2) * underflow**(1/4) in absolute value, and for greatest
!&gt; accuracy, it should not be much smaller than that.
!&gt;
!&gt; See W. Kahan , Report CS41, Computer Science Dept., Stanford
!&gt; University, July 21, 1966.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the tridiagonal matrix T.  N &gt;= 0.
!&gt; </pre>
<p><i>IW</i></p>

<pre>!&gt;          IW is INTEGER
!&gt;          The index of the eigenvalues to be returned.
!&gt; </pre>
<p><i>GL</i></p>

<pre>!&gt;          GL is REAL
!&gt; </pre>
<p><i>GU</i></p>

<pre>!&gt;          GU is REAL
!&gt;          An upper and a lower bound on the eigenvalue.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is REAL array, dimension (N-1)
!&gt;          The (n-1) squared off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;          The minimum pivot allowed in the Sturm sequence for T.
!&gt; </pre>
<p><i>RELTOL</i></p>

<pre>!&gt;          RELTOL is REAL
!&gt;          The minimum relative width of an interval.  When an interval
!&gt;          is narrower than RELTOL times the larger (in
!&gt;          magnitude) endpoint, then it is considered to be
!&gt;          sufficiently small, i.e., converged.  Note: this should
!&gt;          always be at least radix*machine epsilon.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is REAL
!&gt;          The error bound on the corresponding eigenvalue approximation
!&gt;          in W.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:       Eigenvalue converged
!&gt;          = -1:      Eigenvalue did NOT converge
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  FUDGE   REAL            , default = 2
!&gt;          A  to widen the Gershgorin intervals.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
