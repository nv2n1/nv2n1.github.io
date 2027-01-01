---
title: "pbtf2(3)"
name: "pbtf2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pbtf2/"
description: "pbtf2 – pbtf2: triangular factor panel, level 2"
---

<p>pbtf2 – pbtf2: triangular factor panel, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpbtf2 (uplo, n, kd, ab, ldab, info) CPBTF2 computes the Cholesky factorization of a symmetric/Hermitian positive definite band matrix (unblocked algorithm). subroutine dpbtf2 (uplo, n, kd, ab, ldab, info) DPBTF2 computes the Cholesky factorization of a symmetric/Hermitian positive definite band matrix (unblocked algorithm). subroutine spbtf2 (uplo, n, kd, ab, ldab, info) SPBTF2 computes the Cholesky factorization of a symmetric/Hermitian positive definite band matrix (unblocked algorithm). subroutine zpbtf2 (uplo, n, kd, ab, ldab, info) ZPBTF2 computes the Cholesky factorization of a symmetric/Hermitian positive definite band matrix (unblocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine cpbtf2 (character uplo, integer n, integer kd, complex, dimension( ldab, * ) ab, integer ldab, integer info)</h3>
<p><b>CPBTF2</b> computes the Cholesky factorization of a symmetric/Hermitian positive definite band matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPBTF2 computes the Cholesky factorization of a complex Hermitian
!&gt; positive definite band matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**H * U ,  if UPLO = 'U', or
!&gt;    A = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix, U**H is the conjugate transpose
!&gt; of U, and L is lower triangular.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of super-diagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of sub-diagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**H *U or A = L*L**H of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive, and the factorization could not be
!&gt;               completed.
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
!&gt; </pre> <h3>subroutine dpbtf2 (character uplo, integer n, integer kd, double precision, dimension( ldab, * ) ab, integer ldab, integer info)</h3>
<p><b>DPBTF2</b> computes the Cholesky factorization of a symmetric/Hermitian positive definite band matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPBTF2 computes the Cholesky factorization of a real symmetric
!&gt; positive definite band matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**T * U ,  if UPLO = 'U', or
!&gt;    A = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix, U**T is the transpose of U, and
!&gt; L is lower triangular.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of super-diagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of sub-diagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**T*U or A = L*L**T of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive, and the factorization could not be
!&gt;               completed.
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
!&gt; </pre> <h3>subroutine spbtf2 (character uplo, integer n, integer kd, real, dimension( ldab, * ) ab, integer ldab, integer info)</h3>
<p><b>SPBTF2</b> computes the Cholesky factorization of a symmetric/Hermitian positive definite band matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPBTF2 computes the Cholesky factorization of a real symmetric
!&gt; positive definite band matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**T * U ,  if UPLO = 'U', or
!&gt;    A = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix, U**T is the transpose of U, and
!&gt; L is lower triangular.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of super-diagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of sub-diagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**T*U or A = L*L**T of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive, and the factorization could not be
!&gt;               completed.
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
!&gt; </pre> <h3>subroutine zpbtf2 (character uplo, integer n, integer kd, complex*16, dimension( ldab, * ) ab, integer ldab, integer info)</h3>
<p><b>ZPBTF2</b> computes the Cholesky factorization of a symmetric/Hermitian positive definite band matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPBTF2 computes the Cholesky factorization of a complex Hermitian
!&gt; positive definite band matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**H * U ,  if UPLO = 'U', or
!&gt;    A = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix, U**H is the conjugate transpose
!&gt; of U, and L is lower triangular.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of super-diagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of sub-diagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**H *U or A = L*L**H of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive, and the factorization could not be
!&gt;               completed.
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
