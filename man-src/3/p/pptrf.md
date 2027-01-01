---
title: "pptrf(3)"
name: "pptrf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pptrf/"
description: "pptrf – pptrf: triangular factor"
---

<p>pptrf – pptrf: triangular factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpptrf (uplo, n, ap, info) CPPTRF subroutine dpptrf (uplo, n, ap, info) DPPTRF subroutine spptrf (uplo, n, ap, info) SPPTRF subroutine zpptrf (uplo, n, ap, info) ZPPTRF</p> <h2>Function Documentation</h2> <h3>subroutine cpptrf (character uplo, integer n, complex, dimension( * ) ap, integer info)</h3>
<p><b>CPPTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPPTRF computes the Cholesky factorization of a complex Hermitian
!&gt; positive definite matrix A stored in packed format.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**H * U,  if UPLO = 'U', or
!&gt;    A = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**H*U or A = L*L**H, in the same
!&gt;          storage format as A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive definite, and the factorization could
!&gt;                not be completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the Hermitian matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = conjg(aji))
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine dpptrf (character uplo, integer n, double precision, dimension( * ) ap, integer info)</h3>
<p><b>DPPTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPPTRF computes the Cholesky factorization of a real symmetric
!&gt; positive definite matrix A stored in packed format.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**T * U,  if UPLO = 'U', or
!&gt;    A = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**T*U or A = L*L**T, in the same
!&gt;          storage format as A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the factorization could not be
!&gt;                completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = aji)
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine spptrf (character uplo, integer n, real, dimension( * ) ap, integer info)</h3>
<p><b>SPPTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPPTRF computes the Cholesky factorization of a real symmetric
!&gt; positive definite matrix A stored in packed format.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**T * U,  if UPLO = 'U', or
!&gt;    A = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**T*U or A = L*L**T, in the same
!&gt;          storage format as A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the factorization could not be
!&gt;                completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = aji)
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine zpptrf (character uplo, integer n, complex*16, dimension( * ) ap, integer info)</h3>
<p><b>ZPPTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPPTRF computes the Cholesky factorization of a complex Hermitian
!&gt; positive definite matrix A stored in packed format.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**H * U,  if UPLO = 'U', or
!&gt;    A = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**H*U or A = L*L**H, in the same
!&gt;          storage format as A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the factorization could not be
!&gt;                completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the Hermitian matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = conjg(aji))
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
