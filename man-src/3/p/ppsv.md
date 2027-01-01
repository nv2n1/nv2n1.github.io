---
title: "ppsv(3)"
name: "ppsv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppsv/"
description: "ppsv – ppsv: factor and solve"
---

<p>ppsv – ppsv: factor and solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cppsv (uplo, n, nrhs, ap, b, ldb, info) CPPSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine dppsv (uplo, n, nrhs, ap, b, ldb, info) DPPSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine sppsv (uplo, n, nrhs, ap, b, ldb, info) SPPSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine zppsv (uplo, n, nrhs, ap, b, ldb, info) ZPPSV computes the solution to system of linear equations A * X = B for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine cppsv (character uplo, integer n, integer nrhs, complex, dimension( * ) ap, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> CPPSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPPSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite matrix stored in
!&gt; packed format and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**H * U,  if UPLO = 'U', or
!&gt;    A = L * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is a lower triangular
!&gt; matrix.  The factored form of A is then used to solve the system of
!&gt; equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H, in the same storage
!&gt;          format as A.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                of A is not positive, so the factorization could not
!&gt;                be completed, and the solution has not been computed.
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
!&gt; </pre> <h3>subroutine dppsv (character uplo, integer n, integer nrhs, double precision, dimension( * ) ap, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> DPPSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPPSV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite matrix stored in
!&gt; packed format and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**T* U,  if UPLO = 'U', or
!&gt;    A = L * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is a lower triangular
!&gt; matrix.  The factored form of A is then used to solve the system of
!&gt; equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T, in the same storage
!&gt;          format as A.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                of A is not positive, so the factorization could not
!&gt;                be completed, and the solution has not been computed.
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
!&gt;             a33 a34     (aij = conjg(aji))
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine sppsv (character uplo, integer n, integer nrhs, real, dimension( * ) ap, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> SPPSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPPSV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite matrix stored in
!&gt; packed format and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**T* U,  if UPLO = 'U', or
!&gt;    A = L * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is a lower triangular
!&gt; matrix.  The factored form of A is then used to solve the system of
!&gt; equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T, in the same storage
!&gt;          format as A.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                of A is not positive, so the factorization could not
!&gt;                be completed, and the solution has not been computed.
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
!&gt;             a33 a34     (aij = conjg(aji))
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine zppsv (character uplo, integer n, integer nrhs, complex*16, dimension( * ) ap, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> ZPPSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPPSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite matrix stored in
!&gt; packed format and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**H * U,  if UPLO = 'U', or
!&gt;    A = L * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is a lower triangular
!&gt; matrix.  The factored form of A is then used to solve the system of
!&gt; equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H, in the same storage
!&gt;          format as A.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                of A is not positive, so the factorization could not
!&gt;                be completed, and the solution has not been computed.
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
