---
title: "pbtrs(3)"
name: "pbtrs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pbtrs/"
description: "pbtrs – pbtrs: triangular solve using factor"
---

<p>pbtrs – pbtrs: triangular solve using factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpbtrs (uplo, n, kd, nrhs, ab, ldab, b, ldb, info) CPBTRS subroutine dpbtrs (uplo, n, kd, nrhs, ab, ldab, b, ldb, info) DPBTRS subroutine spbtrs (uplo, n, kd, nrhs, ab, ldab, b, ldb, info) SPBTRS subroutine zpbtrs (uplo, n, kd, nrhs, ab, ldab, b, ldb, info) ZPBTRS</p> <h2>Function Documentation</h2> <h3>subroutine cpbtrs (character uplo, integer n, integer kd, integer nrhs, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CPBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPBTRS solves a system of linear equations A*X = B with a Hermitian
!&gt; positive definite band matrix A using the Cholesky factorization
!&gt; A = U**H*U or A = L*L**H computed by CPBTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular factor stored in AB;
!&gt;          = 'L':  Lower triangular factor stored in AB.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**H*U or A = L*L**H of the band matrix A, stored in the
!&gt;          first KD+1 rows of the array.  The j-th column of U or L is
!&gt;          stored in the j-th column of the array AB as follows:
!&gt;          if UPLO ='U', AB(kd+1+i-j,j) = U(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO ='L', AB(1+i-j,j)    = L(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dpbtrs (character uplo, integer n, integer kd, integer nrhs, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>DPBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPBTRS solves a system of linear equations A*X = B with a symmetric
!&gt; positive definite band matrix A using the Cholesky factorization
!&gt; A = U**T*U or A = L*L**T computed by DPBTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular factor stored in AB;
!&gt;          = 'L':  Lower triangular factor stored in AB.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**T*U or A = L*L**T of the band matrix A, stored in the
!&gt;          first KD+1 rows of the array.  The j-th column of U or L is
!&gt;          stored in the j-th column of the array AB as follows:
!&gt;          if UPLO ='U', AB(kd+1+i-j,j) = U(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO ='L', AB(1+i-j,j)    = L(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine spbtrs (character uplo, integer n, integer kd, integer nrhs, real, dimension( ldab, * ) ab, integer ldab, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>SPBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPBTRS solves a system of linear equations A*X = B with a symmetric
!&gt; positive definite band matrix A using the Cholesky factorization
!&gt; A = U**T*U or A = L*L**T computed by SPBTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular factor stored in AB;
!&gt;          = 'L':  Lower triangular factor stored in AB.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**T*U or A = L*L**T of the band matrix A, stored in the
!&gt;          first KD+1 rows of the array.  The j-th column of U or L is
!&gt;          stored in the j-th column of the array AB as follows:
!&gt;          if UPLO ='U', AB(kd+1+i-j,j) = U(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO ='L', AB(1+i-j,j)    = L(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zpbtrs (character uplo, integer n, integer kd, integer nrhs, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZPBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPBTRS solves a system of linear equations A*X = B with a Hermitian
!&gt; positive definite band matrix A using the Cholesky factorization
!&gt; A = U**H *U or A = L*L**H computed by ZPBTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular factor stored in AB;
!&gt;          = 'L':  Lower triangular factor stored in AB.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**H *U or A = L*L**H of the band matrix A, stored in the
!&gt;          first KD+1 rows of the array.  The j-th column of U or L is
!&gt;          stored in the j-th column of the array AB as follows:
!&gt;          if UPLO ='U', AB(kd+1+i-j,j) = U(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO ='L', AB(1+i-j,j)    = L(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
