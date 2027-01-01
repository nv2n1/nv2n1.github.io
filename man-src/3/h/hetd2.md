---
title: "hetd2(3)"
name: "hetd2"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetd2/"
description: "hetd2 – {he,sy}td2: reduction to tridiagonal, level 2"
---

<p>hetd2 – {he,sy}td2: reduction to tridiagonal, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetd2 (uplo, n, a, lda, d, e, tau, info) CHETD2 reduces a Hermitian matrix to real symmetric tridiagonal form by an unitary similarity transformation (unblocked algorithm). subroutine dsytd2 (uplo, n, a, lda, d, e, tau, info) DSYTD2 reduces a symmetric matrix to real symmetric tridiagonal form by an orthogonal similarity transformation (unblocked algorithm). subroutine ssytd2 (uplo, n, a, lda, d, e, tau, info) SSYTD2 reduces a symmetric matrix to real symmetric tridiagonal form by an orthogonal similarity transformation (unblocked algorithm). subroutine zhetd2 (uplo, n, a, lda, d, e, tau, info) ZHETD2 reduces a Hermitian matrix to real symmetric tridiagonal form by an unitary similarity transformation (unblocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine chetd2 (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( * ) tau, integer info)</h3>
<p><b>CHETD2</b> reduces a Hermitian matrix to real symmetric tridiagonal form by an unitary similarity transformation (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETD2 reduces a complex Hermitian matrix A to real symmetric
!&gt; tridiagonal form T by a unitary similarity transformation:
!&gt; Q**H * A * Q = T.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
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
!&gt; </pre> <h3>subroutine dsytd2 (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) tau, integer info)</h3>
<p><b>DSYTD2</b> reduces a symmetric matrix to real symmetric tridiagonal form by an orthogonal similarity transformation (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTD2 reduces a real symmetric matrix A to symmetric tridiagonal
!&gt; form T by an orthogonal similarity transformation: Q**T * A * Q = T.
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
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
!&gt; </pre> <h3>subroutine ssytd2 (character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) tau, integer info)</h3>
<p><b>SSYTD2</b> reduces a symmetric matrix to real symmetric tridiagonal form by an orthogonal similarity transformation (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTD2 reduces a real symmetric matrix A to symmetric tridiagonal
!&gt; form T by an orthogonal similarity transformation: Q**T * A * Q = T.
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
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
!&gt; </pre> <h3>subroutine zhetd2 (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( * ) tau, integer info)</h3>
<p><b>ZHETD2</b> reduces a Hermitian matrix to real symmetric tridiagonal form by an unitary similarity transformation (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETD2 reduces a complex Hermitian matrix A to real symmetric
!&gt; tridiagonal form T by a unitary similarity transformation:
!&gt; Q**H * A * Q = T.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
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
