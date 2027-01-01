---
title: "larrb(3)"
name: "larrb"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larrb/"
description: "larrb – larrb: step in stemr"
---

<p>larrb – larrb: step in stemr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlarrb (n, d, lld, ifirst, ilast, rtol1, rtol2, offset, w, wgap, werr, work, iwork, pivmin, spdiam, twist, info) DLARRB provides limited bisection to locate eigenvalues for more accuracy. subroutine slarrb (n, d, lld, ifirst, ilast, rtol1, rtol2, offset, w, wgap, werr, work, iwork, pivmin, spdiam, twist, info) SLARRB provides limited bisection to locate eigenvalues for more accuracy.</p> <h2>Function Documentation</h2> <h3>subroutine dlarrb (integer n, double precision, dimension( * ) d, double precision, dimension( * ) lld, integer ifirst, integer ilast, double precision rtol1, double precision rtol2, integer offset, double precision, dimension( * ) w, double precision, dimension( * ) wgap, double precision, dimension( * ) werr, double precision, dimension( * ) work, integer, dimension( * ) iwork, double precision pivmin, double precision spdiam, integer twist, integer info)</h3>
<p><b>DLARRB</b> provides limited bisection to locate eigenvalues for more accuracy.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Given the relatively robust representation(RRR) L D L^T, DLARRB
!&gt; does  bisection to refine the eigenvalues of L D L^T,
!&gt; W( IFIRST-OFFSET ) through W( ILAST-OFFSET ), to more accuracy. Initial
!&gt; guesses for these eigenvalues are input in W, the corresponding estimate
!&gt; of the error in these guesses and their gaps are input in WERR
!&gt; and WGAP, respectively. During bisection, intervals
!&gt; [left, right] are maintained by storing their mid-points and
!&gt; semi-widths in the arrays W and WERR respectively.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The N diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>LLD</i></p>

<pre>!&gt;          LLD is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (N-1) elements L(i)*L(i)*D(i).
!&gt; </pre>
<p><i>IFIRST</i></p>

<pre>!&gt;          IFIRST is INTEGER
!&gt;          The index of the first eigenvalue to be computed.
!&gt; </pre>
<p><i>ILAST</i></p>

<pre>!&gt;          ILAST is INTEGER
!&gt;          The index of the last eigenvalue to be computed.
!&gt; </pre>
<p><i>RTOL1</i></p>

<pre>!&gt;          RTOL1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>RTOL2</i></p>

<pre>!&gt;          RTOL2 is DOUBLE PRECISION
!&gt;          Tolerance for the convergence of the bisection intervals.
!&gt;          An interval [LEFT,RIGHT] has converged if
!&gt;          RIGHT-LEFT &lt; MAX( RTOL1*GAP, RTOL2*MAX(|LEFT|,|RIGHT|) )
!&gt;          where GAP is the (estimated) distance to the nearest
!&gt;          eigenvalue.
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          Offset for the arrays W, WGAP and WERR, i.e., the IFIRST-OFFSET
!&gt;          through ILAST-OFFSET elements of these arrays are to be used.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          On input, W( IFIRST-OFFSET ) through W( ILAST-OFFSET ) are
!&gt;          estimates of the eigenvalues of L D L^T indexed IFIRST through
!&gt;          ILAST.
!&gt;          On output, these estimates are refined.
!&gt; </pre>
<p><i>WGAP</i></p>

<pre>!&gt;          WGAP is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On input, the (estimated) gaps between consecutive
!&gt;          eigenvalues of L D L^T, i.e., WGAP(I-OFFSET) is the gap between
!&gt;          eigenvalues I and I+1. Note that if IFIRST = ILAST
!&gt;          then WGAP(IFIRST-OFFSET) must be set to ZERO.
!&gt;          On output, these gaps are refined.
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
!&gt;          The minimum pivot in the Sturm sequence.
!&gt; </pre>
<p><i>SPDIAM</i></p>

<pre>!&gt;          SPDIAM is DOUBLE PRECISION
!&gt;          The spectral diameter of the matrix.
!&gt; </pre>
<p><i>TWIST</i></p>

<pre>!&gt;          TWIST is INTEGER
!&gt;          The twist index for the twisted factorization that is used
!&gt;          for the negcount.
!&gt;          TWIST = N: Compute negcount from L D L^T - LAMBDA I = L+ D+ L+^T
!&gt;          TWIST = 1: Compute negcount from L D L^T - LAMBDA I = U- D- U-^T
!&gt;          TWIST = R: Compute negcount from L D L^T - LAMBDA I = N(r) D(r) N(r)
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
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine slarrb (integer n, real, dimension( * ) d, real, dimension( * ) lld, integer ifirst, integer ilast, real rtol1, real rtol2, integer offset, real, dimension( * ) w, real, dimension( * ) wgap, real, dimension( * ) werr, real, dimension( * ) work, integer, dimension( * ) iwork, real pivmin, real spdiam, integer twist, integer info)</h3>
<p><b>SLARRB</b> provides limited bisection to locate eigenvalues for more accuracy.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Given the relatively robust representation(RRR) L D L^T, SLARRB
!&gt; does  bisection to refine the eigenvalues of L D L^T,
!&gt; W( IFIRST-OFFSET ) through W( ILAST-OFFSET ), to more accuracy. Initial
!&gt; guesses for these eigenvalues are input in W, the corresponding estimate
!&gt; of the error in these guesses and their gaps are input in WERR
!&gt; and WGAP, respectively. During bisection, intervals
!&gt; [left, right] are maintained by storing their mid-points and
!&gt; semi-widths in the arrays W and WERR respectively.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The N diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>LLD</i></p>

<pre>!&gt;          LLD is REAL array, dimension (N-1)
!&gt;          The (N-1) elements L(i)*L(i)*D(i).
!&gt; </pre>
<p><i>IFIRST</i></p>

<pre>!&gt;          IFIRST is INTEGER
!&gt;          The index of the first eigenvalue to be computed.
!&gt; </pre>
<p><i>ILAST</i></p>

<pre>!&gt;          ILAST is INTEGER
!&gt;          The index of the last eigenvalue to be computed.
!&gt; </pre>
<p><i>RTOL1</i></p>

<pre>!&gt;          RTOL1 is REAL
!&gt; </pre>
<p><i>RTOL2</i></p>

<pre>!&gt;          RTOL2 is REAL
!&gt;          Tolerance for the convergence of the bisection intervals.
!&gt;          An interval [LEFT,RIGHT] has converged if
!&gt;          RIGHT-LEFT &lt; MAX( RTOL1*GAP, RTOL2*MAX(|LEFT|,|RIGHT|) )
!&gt;          where GAP is the (estimated) distance to the nearest
!&gt;          eigenvalue.
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          Offset for the arrays W, WGAP and WERR, i.e., the IFIRST-OFFSET
!&gt;          through ILAST-OFFSET elements of these arrays are to be used.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          On input, W( IFIRST-OFFSET ) through W( ILAST-OFFSET ) are
!&gt;          estimates of the eigenvalues of L D L^T indexed IFIRST through
!&gt;          ILAST.
!&gt;          On output, these estimates are refined.
!&gt; </pre>
<p><i>WGAP</i></p>

<pre>!&gt;          WGAP is REAL array, dimension (N-1)
!&gt;          On input, the (estimated) gaps between consecutive
!&gt;          eigenvalues of L D L^T, i.e., WGAP(I-OFFSET) is the gap between
!&gt;          eigenvalues I and I+1. Note that if IFIRST = ILAST
!&gt;          then WGAP(IFIRST-OFFSET) must be set to ZERO.
!&gt;          On output, these gaps are refined.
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
!&gt;          The minimum pivot in the Sturm sequence.
!&gt; </pre>
<p><i>SPDIAM</i></p>

<pre>!&gt;          SPDIAM is REAL
!&gt;          The spectral diameter of the matrix.
!&gt; </pre>
<p><i>TWIST</i></p>

<pre>!&gt;          TWIST is INTEGER
!&gt;          The twist index for the twisted factorization that is used
!&gt;          for the negcount.
!&gt;          TWIST = N: Compute negcount from L D L^T - LAMBDA I = L+ D+ L+^T
!&gt;          TWIST = 1: Compute negcount from L D L^T - LAMBDA I = U- D- U-^T
!&gt;          TWIST = R: Compute negcount from L D L^T - LAMBDA I = N(r) D(r) N(r)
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
