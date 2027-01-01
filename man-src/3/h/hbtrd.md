---
title: "hbtrd(3)"
name: "hbtrd"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hbtrd/"
description: "hbtrd – {hb,sb}trd: reduction to tridiagonal"
---

<p>hbtrd – {hb,sb}trd: reduction to tridiagonal</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chbtrd (vect, uplo, n, kd, ab, ldab, d, e, q, ldq, work, info) CHBTRD subroutine dsbtrd (vect, uplo, n, kd, ab, ldab, d, e, q, ldq, work, info) DSBTRD subroutine ssbtrd (vect, uplo, n, kd, ab, ldab, d, e, q, ldq, work, info) SSBTRD subroutine zhbtrd (vect, uplo, n, kd, ab, ldab, d, e, q, ldq, work, info) ZHBTRD</p> <h2>Function Documentation</h2> <h3>subroutine chbtrd (character vect, character uplo, integer n, integer kd, complex, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( * ) work, integer info)</h3>
<p><b>CHBTRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHBTRD reduces a complex Hermitian band matrix A to real symmetric
!&gt; tridiagonal form T by a unitary similarity transformation:
!&gt; Q**H * A * Q = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  do not form Q;
!&gt;          = 'V':  form Q;
!&gt;          = 'U':  update a matrix X, by forming X*Q.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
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
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          On exit, the diagonal elements of AB are overwritten by the
!&gt;          diagonal elements of the tridiagonal matrix T; if KD &gt; 0, the
!&gt;          elements on the first superdiagonal (if UPLO = 'U') or the
!&gt;          first subdiagonal (if UPLO = 'L') are overwritten by the
!&gt;          off-diagonal elements of T; the rest of AB is overwritten by
!&gt;          values generated during the reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = T(i,i+1) if UPLO = 'U'; E(i) = T(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;          On entry, if VECT = 'U', then Q must contain an N-by-N
!&gt;          matrix X; if VECT = 'N' or 'V', then Q need not be set.
!&gt;
!&gt;          On exit:
!&gt;          if VECT = 'V', Q contains the N-by-N unitary matrix Q;
!&gt;          if VECT = 'U', Q contains the product X*Q;
!&gt;          if VECT = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= 1, and LDQ &gt;= N if VECT = 'V' or 'U'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified by Linda Kaufman, Bell Labs.
!&gt; </pre> <h3>subroutine dsbtrd (character vect, character uplo, integer n, integer kd, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( * ) work, integer info)</h3>
<p><b>DSBTRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSBTRD reduces a real symmetric band matrix A to symmetric
!&gt; tridiagonal form T by an orthogonal similarity transformation:
!&gt; Q**T * A * Q = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  do not form Q;
!&gt;          = 'V':  form Q;
!&gt;          = 'U':  update a matrix X, by forming X*Q.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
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
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          On exit, the diagonal elements of AB are overwritten by the
!&gt;          diagonal elements of the tridiagonal matrix T; if KD &gt; 0, the
!&gt;          elements on the first superdiagonal (if UPLO = 'U') or the
!&gt;          first subdiagonal (if UPLO = 'L') are overwritten by the
!&gt;          off-diagonal elements of T; the rest of AB is overwritten by
!&gt;          values generated during the reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = T(i,i+1) if UPLO = 'U'; E(i) = T(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          On entry, if VECT = 'U', then Q must contain an N-by-N
!&gt;          matrix X; if VECT = 'N' or 'V', then Q need not be set.
!&gt;
!&gt;          On exit:
!&gt;          if VECT = 'V', Q contains the N-by-N orthogonal matrix Q;
!&gt;          if VECT = 'U', Q contains the product X*Q;
!&gt;          if VECT = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= 1, and LDQ &gt;= N if VECT = 'V' or 'U'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified by Linda Kaufman, Bell Labs.
!&gt; </pre> <h3>subroutine ssbtrd (character vect, character uplo, integer n, integer kd, real, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldq, * ) q, integer ldq, real, dimension( * ) work, integer info)</h3>
<p><b>SSBTRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSBTRD reduces a real symmetric band matrix A to symmetric
!&gt; tridiagonal form T by an orthogonal similarity transformation:
!&gt; Q**T * A * Q = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  do not form Q;
!&gt;          = 'V':  form Q;
!&gt;          = 'U':  update a matrix X, by forming X*Q.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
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
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          On exit, the diagonal elements of AB are overwritten by the
!&gt;          diagonal elements of the tridiagonal matrix T; if KD &gt; 0, the
!&gt;          elements on the first superdiagonal (if UPLO = 'U') or the
!&gt;          first subdiagonal (if UPLO = 'L') are overwritten by the
!&gt;          off-diagonal elements of T; the rest of AB is overwritten by
!&gt;          values generated during the reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = T(i,i+1) if UPLO = 'U'; E(i) = T(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          On entry, if VECT = 'U', then Q must contain an N-by-N
!&gt;          matrix X; if VECT = 'N' or 'V', then Q need not be set.
!&gt;
!&gt;          On exit:
!&gt;          if VECT = 'V', Q contains the N-by-N orthogonal matrix Q;
!&gt;          if VECT = 'U', Q contains the product X*Q;
!&gt;          if VECT = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= 1, and LDQ &gt;= N if VECT = 'V' or 'U'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified by Linda Kaufman, Bell Labs.
!&gt; </pre> <h3>subroutine zhbtrd (character vect, character uplo, integer n, integer kd, complex*16, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZHBTRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHBTRD reduces a complex Hermitian band matrix A to real symmetric
!&gt; tridiagonal form T by a unitary similarity transformation:
!&gt; Q**H * A * Q = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  do not form Q;
!&gt;          = 'V':  form Q;
!&gt;          = 'U':  update a matrix X, by forming X*Q.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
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
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          On exit, the diagonal elements of AB are overwritten by the
!&gt;          diagonal elements of the tridiagonal matrix T; if KD &gt; 0, the
!&gt;          elements on the first superdiagonal (if UPLO = 'U') or the
!&gt;          first subdiagonal (if UPLO = 'L') are overwritten by the
!&gt;          off-diagonal elements of T; the rest of AB is overwritten by
!&gt;          values generated during the reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = T(i,i+1) if UPLO = 'U'; E(i) = T(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;          On entry, if VECT = 'U', then Q must contain an N-by-N
!&gt;          matrix X; if VECT = 'N' or 'V', then Q need not be set.
!&gt;
!&gt;          On exit:
!&gt;          if VECT = 'V', Q contains the N-by-N unitary matrix Q;
!&gt;          if VECT = 'U', Q contains the product X*Q;
!&gt;          if VECT = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= 1, and LDQ &gt;= N if VECT = 'V' or 'U'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified by Linda Kaufman, Bell Labs.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
