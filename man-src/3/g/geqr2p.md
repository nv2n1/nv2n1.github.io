---
title: "geqr2p(3)"
name: "geqr2p"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geqr2p/"
description: "geqr2p – geqr2p: QR factor, diag( R ) ≥ 0, level 2"
---

<p>geqr2p – geqr2p: QR factor, diag( R ) ≥ 0, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgeqr2p (m, n, a, lda, tau, work, info) CGEQR2P computes the QR factorization of a general rectangular matrix with non-negative diagonal elements using an unblocked algorithm. subroutine dgeqr2p (m, n, a, lda, tau, work, info) DGEQR2P computes the QR factorization of a general rectangular matrix with non-negative diagonal elements using an unblocked algorithm. subroutine sgeqr2p (m, n, a, lda, tau, work, info) SGEQR2P computes the QR factorization of a general rectangular matrix with non-negative diagonal elements using an unblocked algorithm. subroutine zgeqr2p (m, n, a, lda, tau, work, info) ZGEQR2P computes the QR factorization of a general rectangular matrix with non-negative diagonal elements using an unblocked algorithm.</p> <h2>Function Documentation</h2> <h3>subroutine cgeqr2p (integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer info)</h3>
<p><b>CGEQR2P</b> computes the QR factorization of a general rectangular matrix with non-negative diagonal elements using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEQR2P computes a QR factorization of a complex m-by-n matrix A:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a m-by-m orthogonal matrix;
!&gt;    R is an upper-triangular n-by-n matrix with nonnegative diagonal
!&gt;    entries;
!&gt;    0 is a (m-n)-by-n zero matrix, if m &gt; n.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the m by n matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(m,n) by n upper trapezoidal matrix R (R is
!&gt;          upper triangular if m &gt;= n). The diagonal entries of R are
!&gt;          real and nonnegative; the elements below the diagonal,
!&gt;          with the array TAU, represent the unitary matrix Q as a
!&gt;          product of elementary reflectors (see Further Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:m) is stored on exit in A(i+1:m,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt; See Lapack Working Note 203 for details
!&gt; </pre> <h3>subroutine dgeqr2p (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer info)</h3>
<p><b>DGEQR2P</b> computes the QR factorization of a general rectangular matrix with non-negative diagonal elements using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEQR2P computes a QR factorization of a real m-by-n matrix A:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a m-by-m orthogonal matrix;
!&gt;    R is an upper-triangular n-by-n matrix with nonnegative diagonal
!&gt;    entries;
!&gt;    0 is a (m-n)-by-n zero matrix, if m &gt; n.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the m by n matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(m,n) by n upper trapezoidal matrix R (R is
!&gt;          upper triangular if m &gt;= n). The diagonal entries of R are
!&gt;          nonnegative; the elements below the diagonal,
!&gt;          with the array TAU, represent the orthogonal matrix Q as a
!&gt;          product of elementary reflectors (see Further Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:m) is stored on exit in A(i+1:m,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt; See Lapack Working Note 203 for details
!&gt; </pre> <h3>subroutine sgeqr2p (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer info)</h3>
<p><b>SGEQR2P</b> computes the QR factorization of a general rectangular matrix with non-negative diagonal elements using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEQR2P computes a QR factorization of a real m-by-n matrix A:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a m-by-m orthogonal matrix;
!&gt;    R is an upper-triangular n-by-n matrix with nonnegative diagonal
!&gt;    entries;
!&gt;    0 is a (m-n)-by-n zero matrix, if m &gt; n.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the m by n matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(m,n) by n upper trapezoidal matrix R (R is
!&gt;          upper triangular if m &gt;= n). The diagonal entries of R
!&gt;          are nonnegative; the elements below the diagonal,
!&gt;          with the array TAU, represent the orthogonal matrix Q as a
!&gt;          product of elementary reflectors (see Further Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:m) is stored on exit in A(i+1:m,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt; See Lapack Working Note 203 for details
!&gt; </pre> <h3>subroutine zgeqr2p (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZGEQR2P</b> computes the QR factorization of a general rectangular matrix with non-negative diagonal elements using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEQR2P computes a QR factorization of a complex m-by-n matrix A:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a m-by-m orthogonal matrix;
!&gt;    R is an upper-triangular n-by-n matrix with nonnegative diagonal
!&gt;    entries;
!&gt;    0 is a (m-n)-by-n zero matrix, if m &gt; n.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the m by n matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(m,n) by n upper trapezoidal matrix R (R is
!&gt;          upper triangular if m &gt;= n). The diagonal entries of R
!&gt;          are real and nonnegative; the elements below the diagonal,
!&gt;          with the array TAU, represent the unitary matrix Q as a
!&gt;          product of elementary reflectors (see Further Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:m) is stored on exit in A(i+1:m,i),
!&gt;  and tau in TAU(i).
!&gt;
!&gt; See Lapack Working Note 203 for details
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
