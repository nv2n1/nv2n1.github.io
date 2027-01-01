---
title: "geql2(3)"
name: "geql2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geql2/"
description: "geql2 – geql2: QL factor, level 2"
---

<p>geql2 – geql2: QL factor, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgeql2 (m, n, a, lda, tau, work, info) CGEQL2 computes the QL factorization of a general rectangular matrix using an unblocked algorithm. subroutine dgeql2 (m, n, a, lda, tau, work, info) DGEQL2 computes the QL factorization of a general rectangular matrix using an unblocked algorithm. subroutine sgeql2 (m, n, a, lda, tau, work, info) SGEQL2 computes the QL factorization of a general rectangular matrix using an unblocked algorithm. subroutine zgeql2 (m, n, a, lda, tau, work, info) ZGEQL2 computes the QL factorization of a general rectangular matrix using an unblocked algorithm.</p> <h2>Function Documentation</h2> <h3>subroutine cgeql2 (integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer info)</h3>
<p><b>CGEQL2</b> computes the QL factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEQL2 computes a QL factorization of a complex m by n matrix A:
!&gt; A = Q * L.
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
!&gt;          On exit, if m &gt;= n, the lower triangle of the subarray
!&gt;          A(m-n+1:m,1:n) contains the n by n lower triangular matrix L;
!&gt;          if m &lt;= n, the elements on and below the (n-m)-th
!&gt;          superdiagonal contain the m by n lower trapezoidal matrix L;
!&gt;          the remaining elements, with the array TAU, represent the
!&gt;          unitary matrix Q as a product of elementary reflectors
!&gt;          (see Further Details).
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
!&gt;     Q = H(k) . . . H(2) H(1), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(m-k+i+1:m) = 0 and v(m-k+i) = 1; v(1:m-k+i-1) is stored on exit in
!&gt;  A(1:m-k+i-1,n-k+i), and tau in TAU(i).
!&gt; </pre> <h3>subroutine dgeql2 (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer info)</h3>
<p><b>DGEQL2</b> computes the QL factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEQL2 computes a QL factorization of a real m by n matrix A:
!&gt; A = Q * L.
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
!&gt;          On exit, if m &gt;= n, the lower triangle of the subarray
!&gt;          A(m-n+1:m,1:n) contains the n by n lower triangular matrix L;
!&gt;          if m &lt;= n, the elements on and below the (n-m)-th
!&gt;          superdiagonal contain the m by n lower trapezoidal matrix L;
!&gt;          the remaining elements, with the array TAU, represent the
!&gt;          orthogonal matrix Q as a product of elementary reflectors
!&gt;          (see Further Details).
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
!&gt;     Q = H(k) . . . H(2) H(1), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(m-k+i+1:m) = 0 and v(m-k+i) = 1; v(1:m-k+i-1) is stored on exit in
!&gt;  A(1:m-k+i-1,n-k+i), and tau in TAU(i).
!&gt; </pre> <h3>subroutine sgeql2 (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer info)</h3>
<p><b>SGEQL2</b> computes the QL factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEQL2 computes a QL factorization of a real m by n matrix A:
!&gt; A = Q * L.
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
!&gt;          On exit, if m &gt;= n, the lower triangle of the subarray
!&gt;          A(m-n+1:m,1:n) contains the n by n lower triangular matrix L;
!&gt;          if m &lt;= n, the elements on and below the (n-m)-th
!&gt;          superdiagonal contain the m by n lower trapezoidal matrix L;
!&gt;          the remaining elements, with the array TAU, represent the
!&gt;          orthogonal matrix Q as a product of elementary reflectors
!&gt;          (see Further Details).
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
!&gt;     Q = H(k) . . . H(2) H(1), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(m-k+i+1:m) = 0 and v(m-k+i) = 1; v(1:m-k+i-1) is stored on exit in
!&gt;  A(1:m-k+i-1,n-k+i), and tau in TAU(i).
!&gt; </pre> <h3>subroutine zgeql2 (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZGEQL2</b> computes the QL factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEQL2 computes a QL factorization of a complex m by n matrix A:
!&gt; A = Q * L.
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
!&gt;          On exit, if m &gt;= n, the lower triangle of the subarray
!&gt;          A(m-n+1:m,1:n) contains the n by n lower triangular matrix L;
!&gt;          if m &lt;= n, the elements on and below the (n-m)-th
!&gt;          superdiagonal contain the m by n lower trapezoidal matrix L;
!&gt;          the remaining elements, with the array TAU, represent the
!&gt;          unitary matrix Q as a product of elementary reflectors
!&gt;          (see Further Details).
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
!&gt;     Q = H(k) . . . H(2) H(1), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(m-k+i+1:m) = 0 and v(m-k+i) = 1; v(1:m-k+i-1) is stored on exit in
!&gt;  A(1:m-k+i-1,n-k+i), and tau in TAU(i).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
