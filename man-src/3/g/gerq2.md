---
title: "gerq2(3)"
name: "gerq2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gerq2/"
description: "gerq2 – gerq2: RQ factor, level 2"
---

<p>gerq2 – gerq2: RQ factor, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgerq2 (m, n, a, lda, tau, work, info) CGERQ2 computes the RQ factorization of a general rectangular matrix using an unblocked algorithm. subroutine dgerq2 (m, n, a, lda, tau, work, info) DGERQ2 computes the RQ factorization of a general rectangular matrix using an unblocked algorithm. subroutine sgerq2 (m, n, a, lda, tau, work, info) SGERQ2 computes the RQ factorization of a general rectangular matrix using an unblocked algorithm. subroutine zgerq2 (m, n, a, lda, tau, work, info) ZGERQ2 computes the RQ factorization of a general rectangular matrix using an unblocked algorithm.</p> <h2>Function Documentation</h2> <h3>subroutine cgerq2 (integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer info)</h3>
<p><b>CGERQ2</b> computes the RQ factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGERQ2 computes an RQ factorization of a complex m by n matrix A:
!&gt; A = R * Q.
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
!&gt;          On exit, if m &lt;= n, the upper triangle of the subarray
!&gt;          A(1:m,n-m+1:n) contains the m by m upper triangular matrix R;
!&gt;          if m &gt;= n, the elements on and above the (m-n)-th subdiagonal
!&gt;          contain the m by n upper trapezoidal matrix R; the remaining
!&gt;          elements, with the array TAU, represent the unitary matrix
!&gt;          Q as a product of elementary reflectors (see Further
!&gt;          Details).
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
!&gt;     Q = H(1)**H H(2)**H . . . H(k)**H, where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(n-k+i+1:n) = 0 and v(n-k+i) = 1; conjg(v(1:n-k+i-1)) is stored on
!&gt;  exit in A(m-k+i,1:n-k+i-1), and tau in TAU(i).
!&gt; </pre> <h3>subroutine dgerq2 (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer info)</h3>
<p><b>DGERQ2</b> computes the RQ factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGERQ2 computes an RQ factorization of a real m by n matrix A:
!&gt; A = R * Q.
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
!&gt;          On exit, if m &lt;= n, the upper triangle of the subarray
!&gt;          A(1:m,n-m+1:n) contains the m by m upper triangular matrix R;
!&gt;          if m &gt;= n, the elements on and above the (m-n)-th subdiagonal
!&gt;          contain the m by n upper trapezoidal matrix R; the remaining
!&gt;          elements, with the array TAU, represent the orthogonal matrix
!&gt;          Q as a product of elementary reflectors (see Further
!&gt;          Details).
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
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(n-k+i+1:n) = 0 and v(n-k+i) = 1; v(1:n-k+i-1) is stored on exit in
!&gt;  A(m-k+i,1:n-k+i-1), and tau in TAU(i).
!&gt; </pre> <h3>subroutine sgerq2 (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer info)</h3>
<p><b>SGERQ2</b> computes the RQ factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGERQ2 computes an RQ factorization of a real m by n matrix A:
!&gt; A = R * Q.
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
!&gt;          On exit, if m &lt;= n, the upper triangle of the subarray
!&gt;          A(1:m,n-m+1:n) contains the m by m upper triangular matrix R;
!&gt;          if m &gt;= n, the elements on and above the (m-n)-th subdiagonal
!&gt;          contain the m by n upper trapezoidal matrix R; the remaining
!&gt;          elements, with the array TAU, represent the orthogonal matrix
!&gt;          Q as a product of elementary reflectors (see Further
!&gt;          Details).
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
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(n-k+i+1:n) = 0 and v(n-k+i) = 1; v(1:n-k+i-1) is stored on exit in
!&gt;  A(m-k+i,1:n-k+i-1), and tau in TAU(i).
!&gt; </pre> <h3>subroutine zgerq2 (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZGERQ2</b> computes the RQ factorization of a general rectangular matrix using an unblocked algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGERQ2 computes an RQ factorization of a complex m by n matrix A:
!&gt; A = R * Q.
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
!&gt;          On exit, if m &lt;= n, the upper triangle of the subarray
!&gt;          A(1:m,n-m+1:n) contains the m by m upper triangular matrix R;
!&gt;          if m &gt;= n, the elements on and above the (m-n)-th subdiagonal
!&gt;          contain the m by n upper trapezoidal matrix R; the remaining
!&gt;          elements, with the array TAU, represent the unitary matrix
!&gt;          Q as a product of elementary reflectors (see Further
!&gt;          Details).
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
!&gt;     Q = H(1)**H H(2)**H . . . H(k)**H, where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(n-k+i+1:n) = 0 and v(n-k+i) = 1; conjg(v(1:n-k+i-1)) is stored on
!&gt;  exit in A(m-k+i,1:n-k+i-1), and tau in TAU(i).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
