---
title: "hetrd(3)"
name: "hetrd"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetrd/"
description: "hetrd – {he,sy}trd: reduction to tridiagonal"
---

<p>hetrd – {he,sy}trd: reduction to tridiagonal</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetrd (uplo, n, a, lda, d, e, tau, work, lwork, info) CHETRD subroutine dsytrd (uplo, n, a, lda, d, e, tau, work, lwork, info) DSYTRD subroutine ssytrd (uplo, n, a, lda, d, e, tau, work, lwork, info) SSYTRD subroutine zhetrd (uplo, n, a, lda, d, e, tau, work, lwork, info) ZHETRD</p> <h2>Function Documentation</h2> <h3>subroutine chetrd (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( * ) tau, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHETRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRD reduces a complex Hermitian matrix A to real symmetric
!&gt; tridiagonal form T by a unitary similarity transformation:
!&gt; Q**H * A * Q = T.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the diagonal and first superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          tridiagonal matrix T, and the elements above the first
!&gt;          superdiagonal, with the array TAU, represent the unitary
!&gt;          matrix Q as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and first subdiagonal of A are over-
!&gt;          written by the corresponding elements of the tridiagonal
!&gt;          matrix T, and the elements below the first subdiagonal, with
!&gt;          the array TAU, represent the unitary matrix Q as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T:
!&gt;          D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = A(i,i+1) if UPLO = 'U', E(i) = A(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= 1.
!&gt;          For optimum performance LWORK &gt;= N*NB, where NB is the
!&gt;          optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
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
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(n-1) . . . H(2) H(1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(i+1:n) = 0 and v(i) = 1; v(1:i-1) is stored on exit in
!&gt;  A(1:i-1,i+1), and tau in TAU(i).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(n-1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+2:n) is stored on exit in A(i+2:n,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  d   e   v2  v3  v4 )              (  d                  )
!&gt;    (      d   e   v3  v4 )              (  e   d              )
!&gt;    (          d   e   v4 )              (  v1  e   d          )
!&gt;    (              d   e  )              (  v1  v2  e   d      )
!&gt;    (                  d  )              (  v1  v2  v3  e   d  )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of T, and vi
!&gt;  denotes an element of the vector defining H(i).
!&gt; </pre> <h3>subroutine dsytrd (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYTRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRD reduces a real symmetric matrix A to real symmetric
!&gt; tridiagonal form T by an orthogonal similarity transformation:
!&gt; Q**T * A * Q = T.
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the diagonal and first superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          tridiagonal matrix T, and the elements above the first
!&gt;          superdiagonal, with the array TAU, represent the orthogonal
!&gt;          matrix Q as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and first subdiagonal of A are over-
!&gt;          written by the corresponding elements of the tridiagonal
!&gt;          matrix T, and the elements below the first subdiagonal, with
!&gt;          the array TAU, represent the orthogonal matrix Q as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T:
!&gt;          D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = A(i,i+1) if UPLO = 'U', E(i) = A(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= 1.
!&gt;          For optimum performance LWORK &gt;= N*NB, where NB is the
!&gt;          optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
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
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(n-1) . . . H(2) H(1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(i+1:n) = 0 and v(i) = 1; v(1:i-1) is stored on exit in
!&gt;  A(1:i-1,i+1), and tau in TAU(i).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(n-1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+2:n) is stored on exit in A(i+2:n,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  d   e   v2  v3  v4 )              (  d                  )
!&gt;    (      d   e   v3  v4 )              (  e   d              )
!&gt;    (          d   e   v4 )              (  v1  e   d          )
!&gt;    (              d   e  )              (  v1  v2  e   d      )
!&gt;    (                  d  )              (  v1  v2  v3  e   d  )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of T, and vi
!&gt;  denotes an element of the vector defining H(i).
!&gt; </pre> <h3>subroutine ssytrd (character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) tau, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYTRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRD reduces a real symmetric matrix A to real symmetric
!&gt; tridiagonal form T by an orthogonal similarity transformation:
!&gt; Q**T * A * Q = T.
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the diagonal and first superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          tridiagonal matrix T, and the elements above the first
!&gt;          superdiagonal, with the array TAU, represent the orthogonal
!&gt;          matrix Q as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and first subdiagonal of A are over-
!&gt;          written by the corresponding elements of the tridiagonal
!&gt;          matrix T, and the elements below the first subdiagonal, with
!&gt;          the array TAU, represent the orthogonal matrix Q as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T:
!&gt;          D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = A(i,i+1) if UPLO = 'U', E(i) = A(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= 1.
!&gt;          For optimum performance LWORK &gt;= N*NB, where NB is the
!&gt;          optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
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
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(n-1) . . . H(2) H(1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(i+1:n) = 0 and v(i) = 1; v(1:i-1) is stored on exit in
!&gt;  A(1:i-1,i+1), and tau in TAU(i).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(n-1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+2:n) is stored on exit in A(i+2:n,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  d   e   v2  v3  v4 )              (  d                  )
!&gt;    (      d   e   v3  v4 )              (  e   d              )
!&gt;    (          d   e   v4 )              (  v1  e   d          )
!&gt;    (              d   e  )              (  v1  v2  e   d      )
!&gt;    (                  d  )              (  v1  v2  v3  e   d  )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of T, and vi
!&gt;  denotes an element of the vector defining H(i).
!&gt; </pre> <h3>subroutine zhetrd (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHETRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRD reduces a complex Hermitian matrix A to real symmetric
!&gt; tridiagonal form T by a unitary similarity transformation:
!&gt; Q**H * A * Q = T.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the diagonal and first superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          tridiagonal matrix T, and the elements above the first
!&gt;          superdiagonal, with the array TAU, represent the unitary
!&gt;          matrix Q as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and first subdiagonal of A are over-
!&gt;          written by the corresponding elements of the tridiagonal
!&gt;          matrix T, and the elements below the first subdiagonal, with
!&gt;          the array TAU, represent the unitary matrix Q as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T:
!&gt;          D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = A(i,i+1) if UPLO = 'U', E(i) = A(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= 1.
!&gt;          For optimum performance LWORK &gt;= N*NB, where NB is the
!&gt;          optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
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
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(n-1) . . . H(2) H(1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(i+1:n) = 0 and v(i) = 1; v(1:i-1) is stored on exit in
!&gt;  A(1:i-1,i+1), and tau in TAU(i).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(n-1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+2:n) is stored on exit in A(i+2:n,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  d   e   v2  v3  v4 )              (  d                  )
!&gt;    (      d   e   v3  v4 )              (  e   d              )
!&gt;    (          d   e   v4 )              (  v1  e   d          )
!&gt;    (              d   e  )              (  v1  v2  e   d      )
!&gt;    (                  d  )              (  v1  v2  v3  e   d  )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of T, and vi
!&gt;  denotes an element of the vector defining H(i).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
