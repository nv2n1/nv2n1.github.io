---
title: "gelq2(3)"
name: "gelq2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelq2/"
description: "gelq2 – gelq2: LQ factor, level 2"
---

<p>gelq2 – gelq2: LQ factor, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgelq2 (m, n, a, lda, tau, work, info) CGELQ2 computes the LQ factorization of a general rectangular matrix using an unblocked algorithm. subroutine dgelq2 (m, n, a, lda, tau, work, info) DGELQ2 computes the LQ factorization of a general rectangular matrix using an unblocked algorithm. subroutine sgelq2 (m, n, a, lda, tau, work, info) SGELQ2 computes the LQ factorization of a general rectangular matrix using an unblocked algorithm. subroutine zgelq2 (m, n, a, lda, tau, work, info) ZGELQ2 computes the LQ factorization of a general rectangular matrix using an unblocked algorithm.</p> <h2>Function Documentation</h2> <h3>subroutine cgelq2 (integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer info)</h3>
<p><b>CGELQ2</b> computes the LQ factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGELQ2 computes an LQ factorization of a complex m-by-n matrix A:
!&gt;
!&gt;    A = ( L 0 ) *  Q
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a n-by-n orthogonal matrix;
!&gt;    L is a lower-triangular m-by-m matrix;
!&gt;    0 is a m-by-(n-m) zero matrix, if m &lt; n.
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
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the m by min(m,n) lower trapezoidal matrix L (L is
!&gt;          lower triangular if m &lt;= n); the elements above the diagonal,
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

<pre>!&gt;          WORK is COMPLEX array, dimension (M)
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
!&gt;     Q = H(k)**H . . . H(2)**H H(1)**H, where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; conjg(v(i+1:n)) is stored on exit in
!&gt;  A(i,i+1:n), and tau in TAU(i).
!&gt; </pre> <h3>subroutine dgelq2 (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer info)</h3>
<p><b>DGELQ2</b> computes the LQ factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGELQ2 computes an LQ factorization of a real m-by-n matrix A:
!&gt;
!&gt;    A = ( L 0 ) *  Q
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a n-by-n orthogonal matrix;
!&gt;    L is a lower-triangular m-by-m matrix;
!&gt;    0 is a m-by-(n-m) zero matrix, if m &lt; n.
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
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the m by min(m,n) lower trapezoidal matrix L (L is
!&gt;          lower triangular if m &lt;= n); the elements above the diagonal,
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (M)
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
!&gt;     Q = H(k) . . . H(2) H(1), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:n) is stored on exit in A(i,i+1:n),
!&gt;  and tau in TAU(i).
!&gt; </pre> <h3>subroutine sgelq2 (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer info)</h3>
<p><b>SGELQ2</b> computes the LQ factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGELQ2 computes an LQ factorization of a real m-by-n matrix A:
!&gt;
!&gt;    A = ( L 0 ) *  Q
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a n-by-n orthogonal matrix;
!&gt;    L is a lower-triangular m-by-m matrix;
!&gt;    0 is a m-by-(n-m) zero matrix, if m &lt; n.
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
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the m by min(m,n) lower trapezoidal matrix L (L is
!&gt;          lower triangular if m &lt;= n); the elements above the diagonal,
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

<pre>!&gt;          WORK is REAL array, dimension (M)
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
!&gt;     Q = H(k) . . . H(2) H(1), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:n) is stored on exit in A(i,i+1:n),
!&gt;  and tau in TAU(i).
!&gt; </pre> <h3>subroutine zgelq2 (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZGELQ2</b> computes the LQ factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGELQ2 computes an LQ factorization of a complex m-by-n matrix A:
!&gt;
!&gt;    A = ( L 0 ) *  Q
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a n-by-n orthogonal matrix;
!&gt;    L is a lower-triangular m-by-m matrix;
!&gt;    0 is a m-by-(n-m) zero matrix, if m &lt; n.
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
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the m by min(m,n) lower trapezoidal matrix L (L is
!&gt;          lower triangular if m &lt;= n); the elements above the diagonal,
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (M)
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
!&gt;     Q = H(k)**H . . . H(2)**H H(1)**H, where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; conjg(v(i+1:n)) is stored on exit in
!&gt;  A(i,i+1:n), and tau in TAU(i).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
