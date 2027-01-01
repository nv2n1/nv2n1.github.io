---
title: "hptrd(3)"
name: "hptrd"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hptrd/"
description: "hptrd – {hp,sp}trd: reduction to tridiagonal"
---

<p>hptrd – {hp,sp}trd: reduction to tridiagonal</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chptrd (uplo, n, ap, d, e, tau, info) CHPTRD subroutine dsptrd (uplo, n, ap, d, e, tau, info) DSPTRD subroutine ssptrd (uplo, n, ap, d, e, tau, info) SSPTRD subroutine zhptrd (uplo, n, ap, d, e, tau, info) ZHPTRD</p> <h2>Function Documentation</h2> <h3>subroutine chptrd (character uplo, integer n, complex, dimension( * ) ap, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( * ) tau, integer info)</h3>
<p><b>CHPTRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPTRD reduces a complex Hermitian matrix A stored in packed form to
!&gt; real symmetric tridiagonal form T by a unitary similarity
!&gt; transformation: Q**H * A * Q = T.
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
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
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
!&gt;  v(i+1:n) = 0 and v(i) = 1; v(1:i-1) is stored on exit in AP,
!&gt;  overwriting A(1:i-1,i+1), and tau is stored in TAU(i).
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
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+2:n) is stored on exit in AP,
!&gt;  overwriting A(i+2:n,i), and tau is stored in TAU(i).
!&gt; </pre> <h3>subroutine dsptrd (character uplo, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) tau, integer info)</h3>
<p><b>DSPTRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPTRD reduces a real symmetric matrix A stored in packed form to
!&gt; symmetric tridiagonal form T by an orthogonal similarity
!&gt; transformation: Q**T * A * Q = T.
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
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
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
!&gt;  v(i+1:n) = 0 and v(i) = 1; v(1:i-1) is stored on exit in AP,
!&gt;  overwriting A(1:i-1,i+1), and tau is stored in TAU(i).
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
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+2:n) is stored on exit in AP,
!&gt;  overwriting A(i+2:n,i), and tau is stored in TAU(i).
!&gt; </pre> <h3>subroutine ssptrd (character uplo, integer n, real, dimension( * ) ap, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) tau, integer info)</h3>
<p><b>SSPTRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPTRD reduces a real symmetric matrix A stored in packed form to
!&gt; symmetric tridiagonal form T by an orthogonal similarity
!&gt; transformation: Q**T * A * Q = T.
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
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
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
!&gt;  v(i+1:n) = 0 and v(i) = 1; v(1:i-1) is stored on exit in AP,
!&gt;  overwriting A(1:i-1,i+1), and tau is stored in TAU(i).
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
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+2:n) is stored on exit in AP,
!&gt;  overwriting A(i+2:n,i), and tau is stored in TAU(i).
!&gt; </pre> <h3>subroutine zhptrd (character uplo, integer n, complex*16, dimension( * ) ap, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( * ) tau, integer info)</h3>
<p><b>ZHPTRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPTRD reduces a complex Hermitian matrix A stored in packed form to
!&gt; real symmetric tridiagonal form T by a unitary similarity
!&gt; transformation: Q**H * A * Q = T.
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
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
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
!&gt;  v(i+1:n) = 0 and v(i) = 1; v(1:i-1) is stored on exit in AP,
!&gt;  overwriting A(1:i-1,i+1), and tau is stored in TAU(i).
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
!&gt;  v(1:i) = 0 and v(i+1) = 1; v(i+2:n) is stored on exit in AP,
!&gt;  overwriting A(i+2:n,i), and tau is stored in TAU(i).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
