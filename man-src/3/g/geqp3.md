---
title: "geqp3(3)"
name: "geqp3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geqp3/"
description: "geqp3 – geqp3: QR factor with pivoting, level 3"
---

<p>geqp3 – geqp3: QR factor with pivoting, level 3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgeqp3 (m, n, a, lda, jpvt, tau, work, lwork, rwork, info) CGEQP3 subroutine dgeqp3 (m, n, a, lda, jpvt, tau, work, lwork, info) DGEQP3 subroutine sgeqp3 (m, n, a, lda, jpvt, tau, work, lwork, info) SGEQP3 subroutine zgeqp3 (m, n, a, lda, jpvt, tau, work, lwork, rwork, info) ZGEQP3</p> <h2>Function Documentation</h2> <h3>subroutine cgeqp3 (integer m, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, complex, dimension( * ) tau, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b>CGEQP3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEQP3 computes a QR factorization with column pivoting of a
!&gt; matrix A:  A*P = Q*R  using Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the upper triangle of the array contains the
!&gt;          min(M,N)-by-N upper trapezoidal matrix R; the elements below
!&gt;          the diagonal, together with the array TAU, represent the
!&gt;          unitary matrix Q as a product of min(M,N) elementary
!&gt;          reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(J).ne.0, the J-th column of A is permuted
!&gt;          to the front of A*P (a leading column); if JPVT(J)=0,
!&gt;          the J-th column of A is a free column.
!&gt;          On exit, if JPVT(J)=K, then the J-th column of A*P was the
!&gt;          the K-th column of A.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO=0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= N+1.
!&gt;          For optimal performance LWORK &gt;= ( N+1 )*NB, where NB
!&gt;          is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit.
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value.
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
!&gt;  where tau is a complex scalar, and v is a real/complex vector
!&gt;  with v(1:i-1) = 0 and v(i) = 1; v(i+1:m) is stored on exit in
!&gt;  A(i+1:m,i), and tau in TAU(i).
!&gt; </pre> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA</p> <h3>subroutine dgeqp3 (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGEQP3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEQP3 computes a QR factorization with column pivoting of a
!&gt; matrix A:  A*P = Q*R  using Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the upper triangle of the array contains the
!&gt;          min(M,N)-by-N upper trapezoidal matrix R; the elements below
!&gt;          the diagonal, together with the array TAU, represent the
!&gt;          orthogonal matrix Q as a product of min(M,N) elementary
!&gt;          reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(J).ne.0, the J-th column of A is permuted
!&gt;          to the front of A*P (a leading column); if JPVT(J)=0,
!&gt;          the J-th column of A is a free column.
!&gt;          On exit, if JPVT(J)=K, then the J-th column of A*P was the
!&gt;          the K-th column of A.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO=0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 3*N+1.
!&gt;          For optimal performance LWORK &gt;= 2*N+( N+1 )*NB, where NB
!&gt;          is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit.
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value.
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
!&gt;  where tau is a real scalar, and v is a real/complex vector
!&gt;  with v(1:i-1) = 0 and v(i) = 1; v(i+1:m) is stored on exit in
!&gt;  A(i+1:m,i), and tau in TAU(i).
!&gt; </pre> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA</p> <h3>subroutine sgeqp3 (integer m, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, real, dimension( * ) tau, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGEQP3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEQP3 computes a QR factorization with column pivoting of a
!&gt; matrix A:  A*P = Q*R  using Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the upper triangle of the array contains the
!&gt;          min(M,N)-by-N upper trapezoidal matrix R; the elements below
!&gt;          the diagonal, together with the array TAU, represent the
!&gt;          orthogonal matrix Q as a product of min(M,N) elementary
!&gt;          reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(J).ne.0, the J-th column of A is permuted
!&gt;          to the front of A*P (a leading column); if JPVT(J)=0,
!&gt;          the J-th column of A is a free column.
!&gt;          On exit, if JPVT(J)=K, then the J-th column of A*P was the
!&gt;          the K-th column of A.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO=0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 3*N+1.
!&gt;          For optimal performance LWORK &gt;= 2*N+( N+1 )*NB, where NB
!&gt;          is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit.
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value.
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
!&gt;  where tau is a real scalar, and v is a real/complex vector
!&gt;  with v(1:i-1) = 0 and v(i) = 1; v(i+1:m) is stored on exit in
!&gt;  A(i+1:m,i), and tau in TAU(i).
!&gt; </pre> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA</p> <h3>subroutine zgeqp3 (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZGEQP3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEQP3 computes a QR factorization with column pivoting of a
!&gt; matrix A:  A*P = Q*R  using Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the upper triangle of the array contains the
!&gt;          min(M,N)-by-N upper trapezoidal matrix R; the elements below
!&gt;          the diagonal, together with the array TAU, represent the
!&gt;          unitary matrix Q as a product of min(M,N) elementary
!&gt;          reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(J).ne.0, the J-th column of A is permuted
!&gt;          to the front of A*P (a leading column); if JPVT(J)=0,
!&gt;          the J-th column of A is a free column.
!&gt;          On exit, if JPVT(J)=K, then the J-th column of A*P was the
!&gt;          the K-th column of A.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO=0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= N+1.
!&gt;          For optimal performance LWORK &gt;= ( N+1 )*NB, where NB
!&gt;          is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit.
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value.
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
!&gt;  where tau is a complex scalar, and v is a real/complex vector
!&gt;  with v(1:i-1) = 0 and v(i) = 1; v(i+1:m) is stored on exit in
!&gt;  A(i+1:m,i), and tau in TAU(i).
!&gt; </pre> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
