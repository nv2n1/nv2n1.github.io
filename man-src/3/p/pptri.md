---
title: "pptri(3)"
name: "pptri"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pptri/"
description: "pptri – pptri: triangular inverse"
---

<p>pptri – pptri: triangular inverse</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpptri (uplo, n, ap, info) CPPTRI subroutine dpptri (uplo, n, ap, info) DPPTRI subroutine spptri (uplo, n, ap, info) SPPTRI subroutine zpptri (uplo, n, ap, info) ZPPTRI</p> <h2>Function Documentation</h2> <h3>subroutine cpptri (character uplo, integer n, complex, dimension( * ) ap, integer info)</h3>
<p><b>CPPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPPTRI computes the inverse of a complex Hermitian positive definite
!&gt; matrix A using the Cholesky factorization A = U**H*U or A = L*L**H
!&gt; computed by CPPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular factor is stored in AP;
!&gt;          = 'L':  Lower triangular factor is stored in AP.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H, packed columnwise as
!&gt;          a linear array.  The j-th column of U or L is stored in the
!&gt;          array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = U(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = L(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the upper or lower triangle of the (Hermitian)
!&gt;          inverse of A, overwriting the input factor U or L.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the (i,i) element of the factor U or L is
!&gt;                zero, and the inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dpptri (character uplo, integer n, double precision, dimension( * ) ap, integer info)</h3>
<p><b>DPPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPPTRI computes the inverse of a real symmetric positive definite
!&gt; matrix A using the Cholesky factorization A = U**T*U or A = L*L**T
!&gt; computed by DPPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular factor is stored in AP;
!&gt;          = 'L':  Lower triangular factor is stored in AP.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T, packed columnwise as
!&gt;          a linear array.  The j-th column of U or L is stored in the
!&gt;          array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = U(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = L(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the upper or lower triangle of the (symmetric)
!&gt;          inverse of A, overwriting the input factor U or L.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the (i,i) element of the factor U or L is
!&gt;                zero, and the inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine spptri (character uplo, integer n, real, dimension( * ) ap, integer info)</h3>
<p><b>SPPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPPTRI computes the inverse of a real symmetric positive definite
!&gt; matrix A using the Cholesky factorization A = U**T*U or A = L*L**T
!&gt; computed by SPPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular factor is stored in AP;
!&gt;          = 'L':  Lower triangular factor is stored in AP.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T, packed columnwise as
!&gt;          a linear array.  The j-th column of U or L is stored in the
!&gt;          array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = U(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = L(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the upper or lower triangle of the (symmetric)
!&gt;          inverse of A, overwriting the input factor U or L.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the (i,i) element of the factor U or L is
!&gt;                zero, and the inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zpptri (character uplo, integer n, complex*16, dimension( * ) ap, integer info)</h3>
<p><b>ZPPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPPTRI computes the inverse of a complex Hermitian positive definite
!&gt; matrix A using the Cholesky factorization A = U**H*U or A = L*L**H
!&gt; computed by ZPPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular factor is stored in AP;
!&gt;          = 'L':  Lower triangular factor is stored in AP.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H, packed columnwise as
!&gt;          a linear array.  The j-th column of U or L is stored in the
!&gt;          array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = U(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = L(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the upper or lower triangle of the (Hermitian)
!&gt;          inverse of A, overwriting the input factor U or L.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the (i,i) element of the factor U or L is
!&gt;                zero, and the inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
