---
title: "larrr(3)"
name: "larrr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larrr/"
description: "larrr – larrr: step in stemr, test to do expensive tridiag eig algorithm"
---

<p>larrr – larrr: step in stemr, test to do expensive tridiag eig algorithm</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlarrr (n, d, e, info) DLARRR performs tests to decide whether the symmetric tridiagonal matrix T warrants expensive computations which guarantee high relative accuracy in the eigenvalues. subroutine slarrr (n, d, e, info) SLARRR performs tests to decide whether the symmetric tridiagonal matrix T warrants expensive computations which guarantee high relative accuracy in the eigenvalues.</p> <h2>Function Documentation</h2> <h3>subroutine dlarrr (integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, integer info)</h3>
<p><b>DLARRR</b> performs tests to decide whether the symmetric tridiagonal matrix T warrants expensive computations which guarantee high relative accuracy in the eigenvalues.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Perform tests to decide whether the symmetric tridiagonal matrix T
!&gt; warrants expensive computations which guarantee high relative accuracy
!&gt; in the eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix. N &gt; 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The N diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the first (N-1) entries contain the subdiagonal
!&gt;          elements of the tridiagonal matrix T; E(N) is set to ZERO.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          INFO = 0(default) : the matrix warrants computations preserving
!&gt;                              relative accuracy.
!&gt;          INFO = 1          : the matrix warrants computations guaranteeing
!&gt;                              only absolute accuracy.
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
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine slarrr (integer n, real, dimension( * ) d, real, dimension( * ) e, integer info)</h3>
<p><b>SLARRR</b> performs tests to decide whether the symmetric tridiagonal matrix T warrants expensive computations which guarantee high relative accuracy in the eigenvalues.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Perform tests to decide whether the symmetric tridiagonal matrix T
!&gt; warrants expensive computations which guarantee high relative accuracy
!&gt; in the eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix. N &gt; 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The N diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          On entry, the first (N-1) entries contain the subdiagonal
!&gt;          elements of the tridiagonal matrix T; E(N) is set to ZERO.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          INFO = 0(default) : the matrix warrants computations preserving
!&gt;                              relative accuracy.
!&gt;          INFO = 1          : the matrix warrants computations guaranteeing
!&gt;                              only absolute accuracy.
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
