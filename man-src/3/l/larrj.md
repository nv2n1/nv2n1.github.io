---
title: "larrj(3)"
name: "larrj"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larrj/"
description: "larrj – larrj: step in stemr, refine eigval estimates"
---

<p>larrj – larrj: step in stemr, refine eigval estimates</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlarrj (n, d, e2, ifirst, ilast, rtol, offset, w, werr, work, iwork, pivmin, spdiam, info) DLARRJ performs refinement of the initial estimates of the eigenvalues of the matrix T. subroutine slarrj (n, d, e2, ifirst, ilast, rtol, offset, w, werr, work, iwork, pivmin, spdiam, info) SLARRJ performs refinement of the initial estimates of the eigenvalues of the matrix T.</p> <h2>Function Documentation</h2> <h3>subroutine dlarrj (integer n, double precision, dimension( * ) d, double precision, dimension( * ) e2, integer ifirst, integer ilast, double precision rtol, integer offset, double precision, dimension( * ) w, double precision, dimension( * ) werr, double precision, dimension( * ) work, integer, dimension( * ) iwork, double precision pivmin, double precision spdiam, integer info)</h3>
<p><b>DLARRJ</b> performs refinement of the initial estimates of the eigenvalues of the matrix T.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Given the initial eigenvalue approximations of T, DLARRJ
!&gt; does  bisection to refine the eigenvalues of T,
!&gt; W( IFIRST-OFFSET ) through W( ILAST-OFFSET ), to more accuracy. Initial
!&gt; guesses for these eigenvalues are input in W, the corresponding estimate
!&gt; of the error in these guesses in WERR. During bisection, intervals
!&gt; [left, right] are maintained by storing their mid-points and
!&gt; semi-widths in the arrays W and WERR respectively.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The N diagonal elements of T.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The Squares of the (N-1) subdiagonal elements of T.
!&gt; </pre>
<p><i>IFIRST</i></p>

<pre>!&gt;          IFIRST is INTEGER
!&gt;          The index of the first eigenvalue to be computed.
!&gt; </pre>
<p><i>ILAST</i></p>

<pre>!&gt;          ILAST is INTEGER
!&gt;          The index of the last eigenvalue to be computed.
!&gt; </pre>
<p><i>RTOL</i></p>

<pre>!&gt;          RTOL is DOUBLE PRECISION
!&gt;          Tolerance for the convergence of the bisection intervals.
!&gt;          An interval [LEFT,RIGHT] has converged if
!&gt;          RIGHT-LEFT &lt; RTOL*MAX(|LEFT|,|RIGHT|).
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          Offset for the arrays W and WERR, i.e., the IFIRST-OFFSET
!&gt;          through ILAST-OFFSET elements of these arrays are to be used.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          On input, W( IFIRST-OFFSET ) through W( ILAST-OFFSET ) are
!&gt;          estimates of the eigenvalues of L D L^T indexed IFIRST through
!&gt;          ILAST.
!&gt;          On output, these estimates are refined.
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is DOUBLE PRECISION array, dimension (N)
!&gt;          On input, WERR( IFIRST-OFFSET ) through WERR( ILAST-OFFSET ) are
!&gt;          the errors in the estimates of the corresponding elements in W.
!&gt;          On output, these errors are refined.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt;          Workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (2*N)
!&gt;          Workspace.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;          The minimum pivot in the Sturm sequence for T.
!&gt; </pre>
<p><i>SPDIAM</i></p>

<pre>!&gt;          SPDIAM is DOUBLE PRECISION
!&gt;          The spectral diameter of T.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          Error flag.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine slarrj (integer n, real, dimension( * ) d, real, dimension( * ) e2, integer ifirst, integer ilast, real rtol, integer offset, real, dimension( * ) w, real, dimension( * ) werr, real, dimension( * ) work, integer, dimension( * ) iwork, real pivmin, real spdiam, integer info)</h3>
<p><b>SLARRJ</b> performs refinement of the initial estimates of the eigenvalues of the matrix T.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Given the initial eigenvalue approximations of T, SLARRJ
!&gt; does  bisection to refine the eigenvalues of T,
!&gt; W( IFIRST-OFFSET ) through W( ILAST-OFFSET ), to more accuracy. Initial
!&gt; guesses for these eigenvalues are input in W, the corresponding estimate
!&gt; of the error in these guesses in WERR. During bisection, intervals
!&gt; [left, right] are maintained by storing their mid-points and
!&gt; semi-widths in the arrays W and WERR respectively.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The N diagonal elements of T.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is REAL array, dimension (N-1)
!&gt;          The Squares of the (N-1) subdiagonal elements of T.
!&gt; </pre>
<p><i>IFIRST</i></p>

<pre>!&gt;          IFIRST is INTEGER
!&gt;          The index of the first eigenvalue to be computed.
!&gt; </pre>
<p><i>ILAST</i></p>

<pre>!&gt;          ILAST is INTEGER
!&gt;          The index of the last eigenvalue to be computed.
!&gt; </pre>
<p><i>RTOL</i></p>

<pre>!&gt;          RTOL is REAL
!&gt;          Tolerance for the convergence of the bisection intervals.
!&gt;          An interval [LEFT,RIGHT] has converged if
!&gt;          RIGHT-LEFT &lt; RTOL*MAX(|LEFT|,|RIGHT|).
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          Offset for the arrays W and WERR, i.e., the IFIRST-OFFSET
!&gt;          through ILAST-OFFSET elements of these arrays are to be used.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          On input, W( IFIRST-OFFSET ) through W( ILAST-OFFSET ) are
!&gt;          estimates of the eigenvalues of L D L^T indexed IFIRST through
!&gt;          ILAST.
!&gt;          On output, these estimates are refined.
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is REAL array, dimension (N)
!&gt;          On input, WERR( IFIRST-OFFSET ) through WERR( ILAST-OFFSET ) are
!&gt;          the errors in the estimates of the corresponding elements in W.
!&gt;          On output, these errors are refined.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt;          Workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (2*N)
!&gt;          Workspace.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;          The minimum pivot in the Sturm sequence for T.
!&gt; </pre>
<p><i>SPDIAM</i></p>

<pre>!&gt;          SPDIAM is REAL
!&gt;          The spectral diameter of T.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          Error flag.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
