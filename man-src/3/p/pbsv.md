---
title: "pbsv(3)"
name: "pbsv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pbsv/"
description: "pbsv – pbsv: factor and solve"
---

<p>pbsv – pbsv: factor and solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpbsv (uplo, n, kd, nrhs, ab, ldab, b, ldb, info) CPBSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine dpbsv (uplo, n, kd, nrhs, ab, ldab, b, ldb, info) DPBSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine spbsv (uplo, n, kd, nrhs, ab, ldab, b, ldb, info) SPBSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine zpbsv (uplo, n, kd, nrhs, ab, ldab, b, ldb, info) ZPBSV computes the solution to system of linear equations A * X = B for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine cpbsv (character uplo, integer n, integer kd, integer nrhs, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> CPBSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPBSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite band matrix and X
!&gt; and B are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**H * U,  if UPLO = 'U', or
!&gt;    A = L * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular band matrix, and L is a lower
!&gt; triangular band matrix, with the same number of superdiagonals or
!&gt; subdiagonals as A.  The factored form of A is then used to solve the
!&gt; system of equations A * X = B.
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
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(KD+1+i-j,j) = A(i,j) for max(1,j-KD)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(N,j+KD).
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**H*U or A = L*L**H of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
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
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  N = 6, KD = 2, and UPLO = 'U':
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;      *    *   a13  a24  a35  a46      *    *   u13  u24  u35  u46
!&gt;      *   a12  a23  a34  a45  a56      *   u12  u23  u34  u45  u56
!&gt;     a11  a22  a33  a44  a55  a66     u11  u22  u33  u44  u55  u66
!&gt;
!&gt;  Similarly, if UPLO = 'L' the format of A is as follows:
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;     a11  a22  a33  a44  a55  a66     l11  l22  l33  l44  l55  l66
!&gt;     a21  a32  a43  a54  a65   *      l21  l32  l43  l54  l65   *
!&gt;     a31  a42  a53  a64   *    *      l31  l42  l53  l64   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine.
!&gt; </pre> <h3>subroutine dpbsv (character uplo, integer n, integer kd, integer nrhs, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> DPBSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPBSV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite band matrix and X
!&gt; and B are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**T * U,  if UPLO = 'U', or
!&gt;    A = L * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular band matrix, and L is a lower
!&gt; triangular band matrix, with the same number of superdiagonals or
!&gt; subdiagonals as A.  The factored form of A is then used to solve the
!&gt; system of equations A * X = B.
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
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(KD+1+i-j,j) = A(i,j) for max(1,j-KD)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(N,j+KD).
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**T*U or A = L*L**T of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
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
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  N = 6, KD = 2, and UPLO = 'U':
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;      *    *   a13  a24  a35  a46      *    *   u13  u24  u35  u46
!&gt;      *   a12  a23  a34  a45  a56      *   u12  u23  u34  u45  u56
!&gt;     a11  a22  a33  a44  a55  a66     u11  u22  u33  u44  u55  u66
!&gt;
!&gt;  Similarly, if UPLO = 'L' the format of A is as follows:
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;     a11  a22  a33  a44  a55  a66     l11  l22  l33  l44  l55  l66
!&gt;     a21  a32  a43  a54  a65   *      l21  l32  l43  l54  l65   *
!&gt;     a31  a42  a53  a64   *    *      l31  l42  l53  l64   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine.
!&gt; </pre> <h3>subroutine spbsv (character uplo, integer n, integer kd, integer nrhs, real, dimension( ldab, * ) ab, integer ldab, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> SPBSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPBSV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite band matrix and X
!&gt; and B are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**T * U,  if UPLO = 'U', or
!&gt;    A = L * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular band matrix, and L is a lower
!&gt; triangular band matrix, with the same number of superdiagonals or
!&gt; subdiagonals as A.  The factored form of A is then used to solve the
!&gt; system of equations A * X = B.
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
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(KD+1+i-j,j) = A(i,j) for max(1,j-KD)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(N,j+KD).
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**T*U or A = L*L**T of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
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
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  N = 6, KD = 2, and UPLO = 'U':
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;      *    *   a13  a24  a35  a46      *    *   u13  u24  u35  u46
!&gt;      *   a12  a23  a34  a45  a56      *   u12  u23  u34  u45  u56
!&gt;     a11  a22  a33  a44  a55  a66     u11  u22  u33  u44  u55  u66
!&gt;
!&gt;  Similarly, if UPLO = 'L' the format of A is as follows:
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;     a11  a22  a33  a44  a55  a66     l11  l22  l33  l44  l55  l66
!&gt;     a21  a32  a43  a54  a65   *      l21  l32  l43  l54  l65   *
!&gt;     a31  a42  a53  a64   *    *      l31  l42  l53  l64   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine.
!&gt; </pre> <h3>subroutine zpbsv (character uplo, integer n, integer kd, integer nrhs, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> ZPBSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPBSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite band matrix and X
!&gt; and B are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**H * U,  if UPLO = 'U', or
!&gt;    A = L * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular band matrix, and L is a lower
!&gt; triangular band matrix, with the same number of superdiagonals or
!&gt; subdiagonals as A.  The factored form of A is then used to solve the
!&gt; system of equations A * X = B.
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
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(KD+1+i-j,j) = A(i,j) for max(1,j-KD)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(N,j+KD).
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**H *U or A = L*L**H of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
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
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  N = 6, KD = 2, and UPLO = 'U':
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;      *    *   a13  a24  a35  a46      *    *   u13  u24  u35  u46
!&gt;      *   a12  a23  a34  a45  a56      *   u12  u23  u34  u45  u56
!&gt;     a11  a22  a33  a44  a55  a66     u11  u22  u33  u44  u55  u66
!&gt;
!&gt;  Similarly, if UPLO = 'L' the format of A is as follows:
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;     a11  a22  a33  a44  a55  a66     l11  l22  l33  l44  l55  l66
!&gt;     a21  a32  a43  a54  a65   *      l21  l32  l43  l54  l65   *
!&gt;     a31  a42  a53  a64   *    *      l31  l42  l53  l64   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
