---
title: "latrd(3)"
name: "latrd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latrd/"
description: "latrd – latrd: step in hetrd"
---

<p>latrd – latrd: step in hetrd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clatrd (uplo, n, nb, a, lda, e, tau, w, ldw) CLATRD reduces the first nb rows and columns of a symmetric/Hermitian matrix A to real tridiagonal form by an unitary similarity transformation. subroutine dlatrd (uplo, n, nb, a, lda, e, tau, w, ldw) DLATRD reduces the first nb rows and columns of a symmetric/Hermitian matrix A to real tridiagonal form by an orthogonal similarity transformation. subroutine slatrd (uplo, n, nb, a, lda, e, tau, w, ldw) SLATRD reduces the first nb rows and columns of a symmetric/Hermitian matrix A to real tridiagonal form by an orthogonal similarity transformation. subroutine zlatrd (uplo, n, nb, a, lda, e, tau, w, ldw) ZLATRD reduces the first nb rows and columns of a symmetric/Hermitian matrix A to real tridiagonal form by an unitary similarity transformation.</p> <h2>Function Documentation</h2> <h3>subroutine clatrd (character uplo, integer n, integer nb, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) e, complex, dimension( * ) tau, complex, dimension( ldw, * ) w, integer ldw)</h3>
<p><b>CLATRD</b> reduces the first nb rows and columns of a symmetric/Hermitian matrix A to real tridiagonal form by an unitary similarity transformation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLATRD reduces NB rows and columns of a complex Hermitian matrix A to
!&gt; Hermitian tridiagonal form by a unitary similarity
!&gt; transformation Q**H * A * Q, and returns the matrices V and W which are
!&gt; needed to apply the transformation to the unreduced part of A.
!&gt;
!&gt; If UPLO = 'U', CLATRD reduces the last NB rows and columns of a
!&gt; matrix, of which the upper triangle is supplied;
!&gt; if UPLO = 'L', CLATRD reduces the first NB rows and columns of a
!&gt; matrix, of which the lower triangle is supplied.
!&gt;
!&gt; This is an auxiliary routine called by CHETRD.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored:
!&gt;          = 'U': Upper triangular
!&gt;          = 'L': Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of rows and columns to be reduced.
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
!&gt;          On exit:
!&gt;          if UPLO = 'U', the last NB columns have been reduced to
!&gt;            tridiagonal form, with the diagonal elements overwriting
!&gt;            the diagonal elements of A; the elements above the diagonal
!&gt;            with the array TAU, represent the unitary matrix Q as a
!&gt;            product of elementary reflectors;
!&gt;          if UPLO = 'L', the first NB columns have been reduced to
!&gt;            tridiagonal form, with the diagonal elements overwriting
!&gt;            the diagonal elements of A; the elements below the diagonal
!&gt;            with the array TAU, represent the  unitary matrix Q as a
!&gt;            product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          If UPLO = 'U', E(n-nb:n-1) contains the superdiagonal
!&gt;          elements of the last NB columns of the reduced matrix;
!&gt;          if UPLO = 'L', E(1:nb) contains the subdiagonal elements of
!&gt;          the first NB columns of the reduced matrix.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors, stored in
!&gt;          TAU(n-nb:n-1) if UPLO = 'U', and in TAU(1:nb) if UPLO = 'L'.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (LDW,NB)
!&gt;          The n-by-nb matrix W required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDW</i></p>

<pre>!&gt;          LDW is INTEGER
!&gt;          The leading dimension of the array W. LDW &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(n) H(n-1) . . . H(n-nb+1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(i:n) = 0 and v(i-1) = 1; v(1:i-1) is stored on exit in A(1:i-1,i),
!&gt;  and tau in TAU(i-1).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+1:n) is stored on exit in A(i+1:n,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt;  The elements of the vectors v together form the n-by-nb matrix V
!&gt;  which is needed, with W, to apply the transformation to the unreduced
!&gt;  part of the matrix, using a Hermitian rank-2k update of the form:
!&gt;  A := A - V*W**H - W*V**H.
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5 and nb = 2:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  a   a   a   v4  v5 )              (  d                  )
!&gt;    (      a   a   v4  v5 )              (  1   d              )
!&gt;    (          a   1   v5 )              (  v1  1   a          )
!&gt;    (              d   1  )              (  v1  v2  a   a      )
!&gt;    (                  d  )              (  v1  v2  a   a   a  )
!&gt;
!&gt;  where d denotes a diagonal element of the reduced matrix, a denotes
!&gt;  an element of the original matrix that is unchanged, and vi denotes
!&gt;  an element of the vector defining H(i).
!&gt; </pre> <h3>subroutine dlatrd (character uplo, integer n, integer nb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) e, double precision, dimension( * ) tau, double precision, dimension( ldw, * ) w, integer ldw)</h3>
<p><b>DLATRD</b> reduces the first nb rows and columns of a symmetric/Hermitian matrix A to real tridiagonal form by an orthogonal similarity transformation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATRD reduces NB rows and columns of a real symmetric matrix A to
!&gt; symmetric tridiagonal form by an orthogonal similarity
!&gt; transformation Q**T * A * Q, and returns the matrices V and W which are
!&gt; needed to apply the transformation to the unreduced part of A.
!&gt;
!&gt; If UPLO = 'U', DLATRD reduces the last NB rows and columns of a
!&gt; matrix, of which the upper triangle is supplied;
!&gt; if UPLO = 'L', DLATRD reduces the first NB rows and columns of a
!&gt; matrix, of which the lower triangle is supplied.
!&gt;
!&gt; This is an auxiliary routine called by DSYTRD.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U': Upper triangular
!&gt;          = 'L': Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of rows and columns to be reduced.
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
!&gt;          On exit:
!&gt;          if UPLO = 'U', the last NB columns have been reduced to
!&gt;            tridiagonal form, with the diagonal elements overwriting
!&gt;            the diagonal elements of A; the elements above the diagonal
!&gt;            with the array TAU, represent the orthogonal matrix Q as a
!&gt;            product of elementary reflectors;
!&gt;          if UPLO = 'L', the first NB columns have been reduced to
!&gt;            tridiagonal form, with the diagonal elements overwriting
!&gt;            the diagonal elements of A; the elements below the diagonal
!&gt;            with the array TAU, represent the  orthogonal matrix Q as a
!&gt;            product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= (1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          If UPLO = 'U', E(n-nb:n-1) contains the superdiagonal
!&gt;          elements of the last NB columns of the reduced matrix;
!&gt;          if UPLO = 'L', E(1:nb) contains the subdiagonal elements of
!&gt;          the first NB columns of the reduced matrix.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors, stored in
!&gt;          TAU(n-nb:n-1) if UPLO = 'U', and in TAU(1:nb) if UPLO = 'L'.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (LDW,NB)
!&gt;          The n-by-nb matrix W required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDW</i></p>

<pre>!&gt;          LDW is INTEGER
!&gt;          The leading dimension of the array W. LDW &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(n) H(n-1) . . . H(n-nb+1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(i:n) = 0 and v(i-1) = 1; v(1:i-1) is stored on exit in A(1:i-1,i),
!&gt;  and tau in TAU(i-1).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+1:n) is stored on exit in A(i+1:n,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt;  The elements of the vectors v together form the n-by-nb matrix V
!&gt;  which is needed, with W, to apply the transformation to the unreduced
!&gt;  part of the matrix, using a symmetric rank-2k update of the form:
!&gt;  A := A - V*W**T - W*V**T.
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5 and nb = 2:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  a   a   a   v4  v5 )              (  d                  )
!&gt;    (      a   a   v4  v5 )              (  1   d              )
!&gt;    (          a   1   v5 )              (  v1  1   a          )
!&gt;    (              d   1  )              (  v1  v2  a   a      )
!&gt;    (                  d  )              (  v1  v2  a   a   a  )
!&gt;
!&gt;  where d denotes a diagonal element of the reduced matrix, a denotes
!&gt;  an element of the original matrix that is unchanged, and vi denotes
!&gt;  an element of the vector defining H(i).
!&gt; </pre> <h3>subroutine slatrd (character uplo, integer n, integer nb, real, dimension( lda, * ) a, integer lda, real, dimension( * ) e, real, dimension( * ) tau, real, dimension( ldw, * ) w, integer ldw)</h3>
<p><b>SLATRD</b> reduces the first nb rows and columns of a symmetric/Hermitian matrix A to real tridiagonal form by an orthogonal similarity transformation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLATRD reduces NB rows and columns of a real symmetric matrix A to
!&gt; symmetric tridiagonal form by an orthogonal similarity
!&gt; transformation Q**T * A * Q, and returns the matrices V and W which are
!&gt; needed to apply the transformation to the unreduced part of A.
!&gt;
!&gt; If UPLO = 'U', SLATRD reduces the last NB rows and columns of a
!&gt; matrix, of which the upper triangle is supplied;
!&gt; if UPLO = 'L', SLATRD reduces the first NB rows and columns of a
!&gt; matrix, of which the lower triangle is supplied.
!&gt;
!&gt; This is an auxiliary routine called by SSYTRD.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U': Upper triangular
!&gt;          = 'L': Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of rows and columns to be reduced.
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
!&gt;          On exit:
!&gt;          if UPLO = 'U', the last NB columns have been reduced to
!&gt;            tridiagonal form, with the diagonal elements overwriting
!&gt;            the diagonal elements of A; the elements above the diagonal
!&gt;            with the array TAU, represent the orthogonal matrix Q as a
!&gt;            product of elementary reflectors;
!&gt;          if UPLO = 'L', the first NB columns have been reduced to
!&gt;            tridiagonal form, with the diagonal elements overwriting
!&gt;            the diagonal elements of A; the elements below the diagonal
!&gt;            with the array TAU, represent the  orthogonal matrix Q as a
!&gt;            product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= (1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          If UPLO = 'U', E(n-nb:n-1) contains the superdiagonal
!&gt;          elements of the last NB columns of the reduced matrix;
!&gt;          if UPLO = 'L', E(1:nb) contains the subdiagonal elements of
!&gt;          the first NB columns of the reduced matrix.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors, stored in
!&gt;          TAU(n-nb:n-1) if UPLO = 'U', and in TAU(1:nb) if UPLO = 'L'.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (LDW,NB)
!&gt;          The n-by-nb matrix W required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDW</i></p>

<pre>!&gt;          LDW is INTEGER
!&gt;          The leading dimension of the array W. LDW &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(n) H(n-1) . . . H(n-nb+1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(i:n) = 0 and v(i-1) = 1; v(1:i-1) is stored on exit in A(1:i-1,i),
!&gt;  and tau in TAU(i-1).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+1:n) is stored on exit in A(i+1:n,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt;  The elements of the vectors v together form the n-by-nb matrix V
!&gt;  which is needed, with W, to apply the transformation to the unreduced
!&gt;  part of the matrix, using a symmetric rank-2k update of the form:
!&gt;  A := A - V*W**T - W*V**T.
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5 and nb = 2:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  a   a   a   v4  v5 )              (  d                  )
!&gt;    (      a   a   v4  v5 )              (  1   d              )
!&gt;    (          a   1   v5 )              (  v1  1   a          )
!&gt;    (              d   1  )              (  v1  v2  a   a      )
!&gt;    (                  d  )              (  v1  v2  a   a   a  )
!&gt;
!&gt;  where d denotes a diagonal element of the reduced matrix, a denotes
!&gt;  an element of the original matrix that is unchanged, and vi denotes
!&gt;  an element of the vector defining H(i).
!&gt; </pre> <h3>subroutine zlatrd (character uplo, integer n, integer nb, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) e, complex*16, dimension( * ) tau, complex*16, dimension( ldw, * ) w, integer ldw)</h3>
<p><b>ZLATRD</b> reduces the first nb rows and columns of a symmetric/Hermitian matrix A to real tridiagonal form by an unitary similarity transformation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLATRD reduces NB rows and columns of a complex Hermitian matrix A to
!&gt; Hermitian tridiagonal form by a unitary similarity
!&gt; transformation Q**H * A * Q, and returns the matrices V and W which are
!&gt; needed to apply the transformation to the unreduced part of A.
!&gt;
!&gt; If UPLO = 'U', ZLATRD reduces the last NB rows and columns of a
!&gt; matrix, of which the upper triangle is supplied;
!&gt; if UPLO = 'L', ZLATRD reduces the first NB rows and columns of a
!&gt; matrix, of which the lower triangle is supplied.
!&gt;
!&gt; This is an auxiliary routine called by ZHETRD.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored:
!&gt;          = 'U': Upper triangular
!&gt;          = 'L': Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of rows and columns to be reduced.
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
!&gt;          On exit:
!&gt;          if UPLO = 'U', the last NB columns have been reduced to
!&gt;            tridiagonal form, with the diagonal elements overwriting
!&gt;            the diagonal elements of A; the elements above the diagonal
!&gt;            with the array TAU, represent the unitary matrix Q as a
!&gt;            product of elementary reflectors;
!&gt;          if UPLO = 'L', the first NB columns have been reduced to
!&gt;            tridiagonal form, with the diagonal elements overwriting
!&gt;            the diagonal elements of A; the elements below the diagonal
!&gt;            with the array TAU, represent the  unitary matrix Q as a
!&gt;            product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          If UPLO = 'U', E(n-nb:n-1) contains the superdiagonal
!&gt;          elements of the last NB columns of the reduced matrix;
!&gt;          if UPLO = 'L', E(1:nb) contains the subdiagonal elements of
!&gt;          the first NB columns of the reduced matrix.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors, stored in
!&gt;          TAU(n-nb:n-1) if UPLO = 'U', and in TAU(1:nb) if UPLO = 'L'.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (LDW,NB)
!&gt;          The n-by-nb matrix W required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDW</i></p>

<pre>!&gt;          LDW is INTEGER
!&gt;          The leading dimension of the array W. LDW &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(n) H(n-1) . . . H(n-nb+1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(i:n) = 0 and v(i-1) = 1; v(1:i-1) is stored on exit in A(1:i-1,i),
!&gt;  and tau in TAU(i-1).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+1:n) is stored on exit in A(i+1:n,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt;  The elements of the vectors v together form the n-by-nb matrix V
!&gt;  which is needed, with W, to apply the transformation to the unreduced
!&gt;  part of the matrix, using a Hermitian rank-2k update of the form:
!&gt;  A := A - V*W**H - W*V**H.
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5 and nb = 2:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  a   a   a   v4  v5 )              (  d                  )
!&gt;    (      a   a   v4  v5 )              (  1   d              )
!&gt;    (          a   1   v5 )              (  v1  1   a          )
!&gt;    (              d   1  )              (  v1  v2  a   a      )
!&gt;    (                  d  )              (  v1  v2  a   a   a  )
!&gt;
!&gt;  where d denotes a diagonal element of the reduced matrix, a denotes
!&gt;  an element of the original matrix that is unchanged, and vi denotes
!&gt;  an element of the vector defining H(i).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
