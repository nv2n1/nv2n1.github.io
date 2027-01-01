---
title: "gerqf(3)"
name: "gerqf"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gerqf/"
description: "gerqf – gerqf: RQ factor"
---

<p>gerqf – gerqf: RQ factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgerqf (m, n, a, lda, tau, work, lwork, info) CGERQF subroutine dgerqf (m, n, a, lda, tau, work, lwork, info) DGERQF subroutine sgerqf (m, n, a, lda, tau, work, lwork, info) SGERQF subroutine zgerqf (m, n, a, lda, tau, work, lwork, info) ZGERQF</p> <h2>Function Documentation</h2> <h3>subroutine cgerqf (integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGERQF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGERQF computes an RQ factorization of a complex M-by-N matrix A:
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
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;          if m &lt;= n, the upper triangle of the subarray
!&gt;          A(1:m,n-m+1:n) contains the M-by-M upper triangular matrix R;
!&gt;          if m &gt;= n, the elements on and above the (m-n)-th subdiagonal
!&gt;          contain the M-by-N upper trapezoidal matrix R;
!&gt;          the remaining elements, with the array TAU, represent the
!&gt;          unitary matrix Q as a product of min(m,n) elementary
!&gt;          reflectors (see Further Details).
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

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= M, otherwise.
!&gt;          For optimum performance LWORK &gt;= M*NB, where NB is
!&gt;          the optimal blocksize.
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
!&gt; </pre> <h3>subroutine dgerqf (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGERQF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGERQF computes an RQ factorization of a real M-by-N matrix A:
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
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;          if m &lt;= n, the upper triangle of the subarray
!&gt;          A(1:m,n-m+1:n) contains the M-by-M upper triangular matrix R;
!&gt;          if m &gt;= n, the elements on and above the (m-n)-th subdiagonal
!&gt;          contain the M-by-N upper trapezoidal matrix R;
!&gt;          the remaining elements, with the array TAU, represent the
!&gt;          orthogonal matrix Q as a product of min(m,n) elementary
!&gt;          reflectors (see Further Details).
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= M, otherwise.
!&gt;          For optimum performance LWORK &gt;= M*NB, where NB is
!&gt;          the optimal blocksize.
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
!&gt; </pre> <h3>subroutine sgerqf (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGERQF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGERQF computes an RQ factorization of a real M-by-N matrix A:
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
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;          if m &lt;= n, the upper triangle of the subarray
!&gt;          A(1:m,n-m+1:n) contains the M-by-M upper triangular matrix R;
!&gt;          if m &gt;= n, the elements on and above the (m-n)-th subdiagonal
!&gt;          contain the M-by-N upper trapezoidal matrix R;
!&gt;          the remaining elements, with the array TAU, represent the
!&gt;          orthogonal matrix Q as a product of min(m,n) elementary
!&gt;          reflectors (see Further Details).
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

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= M, otherwise.
!&gt;          For optimum performance LWORK &gt;= M*NB, where NB is
!&gt;          the optimal blocksize.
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
!&gt; </pre> <h3>subroutine zgerqf (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGERQF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGERQF computes an RQ factorization of a complex M-by-N matrix A:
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
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;          if m &lt;= n, the upper triangle of the subarray
!&gt;          A(1:m,n-m+1:n) contains the M-by-M upper triangular matrix R;
!&gt;          if m &gt;= n, the elements on and above the (m-n)-th subdiagonal
!&gt;          contain the M-by-N upper trapezoidal matrix R;
!&gt;          the remaining elements, with the array TAU, represent the
!&gt;          unitary matrix Q as a product of min(m,n) elementary
!&gt;          reflectors (see Further Details).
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= M, otherwise.
!&gt;          For optimum performance LWORK &gt;= M*NB, where NB is
!&gt;          the optimal blocksize.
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
