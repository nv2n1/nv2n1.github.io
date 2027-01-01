---
title: "sterf(3)"
name: "sterf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sterf/"
description: "sterf – sterf: eig, QR iteration"
---

<p>sterf – sterf: eig, QR iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dsterf (n, d, e, info) DSTERF subroutine ssterf (n, d, e, info) SSTERF</p> <h2>Function Documentation</h2> <h3>subroutine dsterf (integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, integer info)</h3>
<p><b>DSTERF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSTERF computes all eigenvalues of a symmetric tridiagonal matrix
!&gt; using the Pal-Walker-Kahan variant of the QL or QR algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix.
!&gt;          On exit, if INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  the algorithm failed to find all of the eigenvalues in
!&gt;                a total of 30*N iterations; if INFO = i, then i
!&gt;                elements of E have not converged to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssterf (integer n, real, dimension( * ) d, real, dimension( * ) e, integer info)</h3>
<p><b>SSTERF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSTERF computes all eigenvalues of a symmetric tridiagonal matrix
!&gt; using the Pal-Walker-Kahan variant of the QL or QR algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix.
!&gt;          On exit, if INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  the algorithm failed to find all of the eigenvalues in
!&gt;                a total of 30*N iterations; if INFO = i, then i
!&gt;                elements of E have not converged to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
