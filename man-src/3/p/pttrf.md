---
title: "pttrf(3)"
name: "pttrf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pttrf/"
description: "pttrf – pttrf: triangular factor"
---

<p>pttrf – pttrf: triangular factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpttrf (n, d, e, info) CPTTRF subroutine dpttrf (n, d, e, info) DPTTRF subroutine spttrf (n, d, e, info) SPTTRF subroutine zpttrf (n, d, e, info) ZPTTRF</p> <h2>Function Documentation</h2> <h3>subroutine cpttrf (integer n, real, dimension( * ) d, complex, dimension( * ) e, integer info)</h3>
<p><b>CPTTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPTTRF computes the L*D*L**H factorization of a complex Hermitian
!&gt; positive definite tridiagonal matrix A.  The factorization may also
!&gt; be regarded as having the form A = U**H *D*U.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix
!&gt;          A.  On exit, the n diagonal elements of the diagonal matrix
!&gt;          D from the L*D*L**H factorization of A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix A.  On exit, the (n-1) subdiagonal elements of the
!&gt;          unit bidiagonal factor L from the L*D*L**H factorization of A.
!&gt;          E can also be regarded as the superdiagonal of the unit
!&gt;          bidiagonal factor U from the U**H *D*U factorization of A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive; if k &lt; N, the factorization could not
!&gt;               be completed, while if k = N, the factorization was
!&gt;               completed, but D(N) &lt;= 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dpttrf (integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, integer info)</h3>
<p><b>DPTTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPTTRF computes the L*D*L**T factorization of a real symmetric
!&gt; positive definite tridiagonal matrix A.  The factorization may also
!&gt; be regarded as having the form A = U**T*D*U.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix
!&gt;          A.  On exit, the n diagonal elements of the diagonal matrix
!&gt;          D from the L*D*L**T factorization of A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix A.  On exit, the (n-1) subdiagonal elements of the
!&gt;          unit bidiagonal factor L from the L*D*L**T factorization of A.
!&gt;          E can also be regarded as the superdiagonal of the unit
!&gt;          bidiagonal factor U from the U**T*D*U factorization of A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive; if k &lt; N, the factorization could not
!&gt;               be completed, while if k = N, the factorization was
!&gt;               completed, but D(N) &lt;= 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine spttrf (integer n, real, dimension( * ) d, real, dimension( * ) e, integer info)</h3>
<p><b>SPTTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPTTRF computes the L*D*L**T factorization of a real symmetric
!&gt; positive definite tridiagonal matrix A.  The factorization may also
!&gt; be regarded as having the form A = U**T*D*U.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix
!&gt;          A.  On exit, the n diagonal elements of the diagonal matrix
!&gt;          D from the L*D*L**T factorization of A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix A.  On exit, the (n-1) subdiagonal elements of the
!&gt;          unit bidiagonal factor L from the L*D*L**T factorization of A.
!&gt;          E can also be regarded as the superdiagonal of the unit
!&gt;          bidiagonal factor U from the U**T*D*U factorization of A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive; if k &lt; N, the factorization could not
!&gt;               be completed, while if k = N, the factorization was
!&gt;               completed, but D(N) &lt;= 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zpttrf (integer n, double precision, dimension( * ) d, complex*16, dimension( * ) e, integer info)</h3>
<p><b>ZPTTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPTTRF computes the L*D*L**H factorization of a complex Hermitian
!&gt; positive definite tridiagonal matrix A.  The factorization may also
!&gt; be regarded as having the form A = U**H *D*U.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix
!&gt;          A.  On exit, the n diagonal elements of the diagonal matrix
!&gt;          D from the L*D*L**H factorization of A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix A.  On exit, the (n-1) subdiagonal elements of the
!&gt;          unit bidiagonal factor L from the L*D*L**H factorization of A.
!&gt;          E can also be regarded as the superdiagonal of the unit
!&gt;          bidiagonal factor U from the U**H *D*U factorization of A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive; if k &lt; N, the factorization could not
!&gt;               be completed, while if k = N, the factorization was
!&gt;               completed, but D(N) &lt;= 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
