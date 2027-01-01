---
title: "pbequ(3)"
name: "pbequ"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pbequ/"
description: "pbequ – pbequ: equilibration"
---

<p>pbequ – pbequ: equilibration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpbequ (uplo, n, kd, ab, ldab, s, scond, amax, info) CPBEQU subroutine dpbequ (uplo, n, kd, ab, ldab, s, scond, amax, info) DPBEQU subroutine spbequ (uplo, n, kd, ab, ldab, s, scond, amax, info) SPBEQU subroutine zpbequ (uplo, n, kd, ab, ldab, s, scond, amax, info) ZPBEQU</p> <h2>Function Documentation</h2> <h3>subroutine cpbequ (character uplo, integer n, integer kd, complex, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) s, real scond, real amax, integer info)</h3>
<p><b>CPBEQU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPBEQU computes row and column scalings intended to equilibrate a
!&gt; Hermitian positive definite band matrix A and reduce its condition
!&gt; number (with respect to the two-norm).  S contains the scale factors,
!&gt; S(i) = 1/sqrt(A(i,i)), chosen so that the scaled matrix B with
!&gt; elements B(i,j) = S(i)*A(i,j)*S(j) has ones on the diagonal.  This
!&gt; choice of S puts the condition number of B within a factor N of the
!&gt; smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular of A is stored;
!&gt;          = 'L':  Lower triangular of A is stored.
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
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          The upper or lower triangle of the Hermitian band matrix A,
!&gt;          stored in the first KD+1 rows of the array.  The j-th column
!&gt;          of A is stored in the j-th column of the array AB as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array A.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i).  If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix element.  If AMAX is very
!&gt;          close to overflow or very close to underflow, the matrix
!&gt;          should be scaled.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dpbequ (character uplo, integer n, integer kd, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) s, double precision scond, double precision amax, integer info)</h3>
<p><b>DPBEQU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPBEQU computes row and column scalings intended to equilibrate a
!&gt; symmetric positive definite band matrix A and reduce its condition
!&gt; number (with respect to the two-norm).  S contains the scale factors,
!&gt; S(i) = 1/sqrt(A(i,i)), chosen so that the scaled matrix B with
!&gt; elements B(i,j) = S(i)*A(i,j)*S(j) has ones on the diagonal.  This
!&gt; choice of S puts the condition number of B within a factor N of the
!&gt; smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular of A is stored;
!&gt;          = 'L':  Lower triangular of A is stored.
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
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          The upper or lower triangle of the symmetric band matrix A,
!&gt;          stored in the first KD+1 rows of the array.  The j-th column
!&gt;          of A is stored in the j-th column of the array AB as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array A.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i).  If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix element.  If AMAX is very
!&gt;          close to overflow or very close to underflow, the matrix
!&gt;          should be scaled.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine spbequ (character uplo, integer n, integer kd, real, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) s, real scond, real amax, integer info)</h3>
<p><b>SPBEQU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPBEQU computes row and column scalings intended to equilibrate a
!&gt; symmetric positive definite band matrix A and reduce its condition
!&gt; number (with respect to the two-norm).  S contains the scale factors,
!&gt; S(i) = 1/sqrt(A(i,i)), chosen so that the scaled matrix B with
!&gt; elements B(i,j) = S(i)*A(i,j)*S(j) has ones on the diagonal.  This
!&gt; choice of S puts the condition number of B within a factor N of the
!&gt; smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular of A is stored;
!&gt;          = 'L':  Lower triangular of A is stored.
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
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          The upper or lower triangle of the symmetric band matrix A,
!&gt;          stored in the first KD+1 rows of the array.  The j-th column
!&gt;          of A is stored in the j-th column of the array AB as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array A.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i).  If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix element.  If AMAX is very
!&gt;          close to overflow or very close to underflow, the matrix
!&gt;          should be scaled.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zpbequ (character uplo, integer n, integer kd, complex*16, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) s, double precision scond, double precision amax, integer info)</h3>
<p><b>ZPBEQU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPBEQU computes row and column scalings intended to equilibrate a
!&gt; Hermitian positive definite band matrix A and reduce its condition
!&gt; number (with respect to the two-norm).  S contains the scale factors,
!&gt; S(i) = 1/sqrt(A(i,i)), chosen so that the scaled matrix B with
!&gt; elements B(i,j) = S(i)*A(i,j)*S(j) has ones on the diagonal.  This
!&gt; choice of S puts the condition number of B within a factor N of the
!&gt; smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangular of A is stored;
!&gt;          = 'L':  Lower triangular of A is stored.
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
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          The upper or lower triangle of the Hermitian band matrix A,
!&gt;          stored in the first KD+1 rows of the array.  The j-th column
!&gt;          of A is stored in the j-th column of the array AB as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array A.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i).  If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix element.  If AMAX is very
!&gt;          close to overflow or very close to underflow, the matrix
!&gt;          should be scaled.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
