---
title: "larrc(3)"
name: "larrc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larrc/"
description: "larrc – larrc: step in stemr"
---

<p>larrc – larrc: step in stemr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlarrc (jobt, n, vl, vu, d, e, pivmin, eigcnt, lcnt, rcnt, info) DLARRC computes the number of eigenvalues of the symmetric tridiagonal matrix. subroutine slarrc (jobt, n, vl, vu, d, e, pivmin, eigcnt, lcnt, rcnt, info) SLARRC computes the number of eigenvalues of the symmetric tridiagonal matrix.</p> <h2>Function Documentation</h2> <h3>subroutine dlarrc (character jobt, integer n, double precision vl, double precision vu, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision pivmin, integer eigcnt, integer lcnt, integer rcnt, integer info)</h3>
<p><b>DLARRC</b> computes the number of eigenvalues of the symmetric tridiagonal matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Find the number of eigenvalues of the symmetric tridiagonal matrix T
!&gt; that are in the interval (VL,VU] if JOBT = 'T', and of L D L^T
!&gt; if JOBT = 'L'.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBT</i></p>
<pre>!&gt;          JOBT is CHARACTER*1
!&gt;          = 'T':  Compute Sturm count for matrix T.
!&gt;          = 'L':  Compute Sturm count for matrix L D L^T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix. N &gt; 0.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;          The lower bound for the eigenvalues.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
!&gt;          The upper bound for the eigenvalues.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          JOBT = 'T': The N diagonal elements of the tridiagonal matrix T.
!&gt;          JOBT = 'L': The N diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          JOBT = 'T': The N-1 offdiagonal elements of the matrix T.
!&gt;          JOBT = 'L': The N-1 offdiagonal elements of the matrix L.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;          The minimum pivot in the Sturm sequence for T.
!&gt; </pre>
<p><i>EIGCNT</i></p>

<pre>!&gt;          EIGCNT is INTEGER
!&gt;          The number of eigenvalues of the symmetric tridiagonal matrix T
!&gt;          that are in the interval (VL,VU]
!&gt; </pre>
<p><i>LCNT</i></p>

<pre>!&gt;          LCNT is INTEGER
!&gt; </pre>
<p><i>RCNT</i></p>

<pre>!&gt;          RCNT is INTEGER
!&gt;          The left and right negcounts of the interval.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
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
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine slarrc (character jobt, integer n, real vl, real vu, real, dimension( * ) d, real, dimension( * ) e, real pivmin, integer eigcnt, integer lcnt, integer rcnt, integer info)</h3>
<p><b>SLARRC</b> computes the number of eigenvalues of the symmetric tridiagonal matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Find the number of eigenvalues of the symmetric tridiagonal matrix T
!&gt; that are in the interval (VL,VU] if JOBT = 'T', and of L D L^T
!&gt; if JOBT = 'L'.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBT</i></p>
<pre>!&gt;          JOBT is CHARACTER*1
!&gt;          = 'T':  Compute Sturm count for matrix T.
!&gt;          = 'L':  Compute Sturm count for matrix L D L^T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix. N &gt; 0.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;          The lower bound for the eigenvalues.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
!&gt;          The upper bound for the eigenvalues.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          JOBT = 'T': The N diagonal elements of the tridiagonal matrix T.
!&gt;          JOBT = 'L': The N diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          JOBT = 'T': The N-1 offdiagonal elements of the matrix T.
!&gt;          JOBT = 'L': The N-1 offdiagonal elements of the matrix L.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;          The minimum pivot in the Sturm sequence for T.
!&gt; </pre>
<p><i>EIGCNT</i></p>

<pre>!&gt;          EIGCNT is INTEGER
!&gt;          The number of eigenvalues of the symmetric tridiagonal matrix T
!&gt;          that are in the interval (VL,VU]
!&gt; </pre>
<p><i>LCNT</i></p>

<pre>!&gt;          LCNT is INTEGER
!&gt; </pre>
<p><i>RCNT</i></p>

<pre>!&gt;          RCNT is INTEGER
!&gt;          The left and right negcounts of the interval.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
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
