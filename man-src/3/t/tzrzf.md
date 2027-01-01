---
title: "tzrzf(3)"
name: "tzrzf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tzrzf/"
description: "tzrzf – tzrzf: RZ factor"
---

<p>tzrzf – tzrzf: RZ factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctzrzf (m, n, a, lda, tau, work, lwork, info) CTZRZF subroutine dtzrzf (m, n, a, lda, tau, work, lwork, info) DTZRZF subroutine stzrzf (m, n, a, lda, tau, work, lwork, info) STZRZF subroutine ztzrzf (m, n, a, lda, tau, work, lwork, info) ZTZRZF</p> <h2>Function Documentation</h2> <h3>subroutine ctzrzf (integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CTZRZF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTZRZF reduces the M-by-N ( M&lt;=N ) complex upper trapezoidal matrix A
!&gt; to upper triangular form by means of unitary transformations.
!&gt;
!&gt; The upper trapezoidal matrix A is factored as
!&gt;
!&gt;    A = ( R  0 ) * Z,
!&gt;
!&gt; where Z is an N-by-N unitary matrix and R is an M-by-M upper
!&gt; triangular matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the leading M-by-N upper trapezoidal part of the
!&gt;          array A must contain the matrix to be factorized.
!&gt;          On exit, the leading M-by-M upper triangular part of A
!&gt;          contains the upper triangular matrix R, and elements M+1 to
!&gt;          N of the first M rows of A, with the array TAU, represent the
!&gt;          unitary matrix Z as a product of M elementary reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (M)
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,M).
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The N-by-N matrix Z can be computed by
!&gt;
!&gt;     Z =  Z(1)*Z(2)* ... *Z(M)
!&gt;
!&gt;  where each N-by-N Z(k) is given by
!&gt;
!&gt;     Z(k) = I - tau(k)*v(k)*v(k)**H
!&gt;
!&gt;  with v(k) is the kth row vector of the M-by-N matrix
!&gt;
!&gt;     V = ( I   A(:,M+1:N) )
!&gt;
!&gt;  I is the M-by-M identity matrix, A(:,M+1:N)
!&gt;  is the output stored in A on exit from CTZRZF,
!&gt;  and tau(k) is the kth element of the array TAU.
!&gt;
!&gt; </pre> <h3>subroutine dtzrzf (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DTZRZF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTZRZF reduces the M-by-N ( M&lt;=N ) real upper trapezoidal matrix A
!&gt; to upper triangular form by means of orthogonal transformations.
!&gt;
!&gt; The upper trapezoidal matrix A is factored as
!&gt;
!&gt;    A = ( R  0 ) * Z,
!&gt;
!&gt; where Z is an N-by-N orthogonal matrix and R is an M-by-M upper
!&gt; triangular matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the leading M-by-N upper trapezoidal part of the
!&gt;          array A must contain the matrix to be factorized.
!&gt;          On exit, the leading M-by-M upper triangular part of A
!&gt;          contains the upper triangular matrix R, and elements M+1 to
!&gt;          N of the first M rows of A, with the array TAU, represent the
!&gt;          orthogonal matrix Z as a product of M elementary reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (M)
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,M).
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The N-by-N matrix Z can be computed by
!&gt;
!&gt;     Z =  Z(1)*Z(2)* ... *Z(M)
!&gt;
!&gt;  where each N-by-N Z(k) is given by
!&gt;
!&gt;     Z(k) = I - tau(k)*v(k)*v(k)**T
!&gt;
!&gt;  with v(k) is the kth row vector of the M-by-N matrix
!&gt;
!&gt;     V = ( I   A(:,M+1:N) )
!&gt;
!&gt;  I is the M-by-M identity matrix, A(:,M+1:N)
!&gt;  is the output stored in A on exit from DTZRZF,
!&gt;  and tau(k) is the kth element of the array TAU.
!&gt;
!&gt; </pre> <h3>subroutine stzrzf (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>STZRZF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STZRZF reduces the M-by-N ( M&lt;=N ) real upper trapezoidal matrix A
!&gt; to upper triangular form by means of orthogonal transformations.
!&gt;
!&gt; The upper trapezoidal matrix A is factored as
!&gt;
!&gt;    A = ( R  0 ) * Z,
!&gt;
!&gt; where Z is an N-by-N orthogonal matrix and R is an M-by-M upper
!&gt; triangular matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the leading M-by-N upper trapezoidal part of the
!&gt;          array A must contain the matrix to be factorized.
!&gt;          On exit, the leading M-by-M upper triangular part of A
!&gt;          contains the upper triangular matrix R, and elements M+1 to
!&gt;          N of the first M rows of A, with the array TAU, represent the
!&gt;          orthogonal matrix Z as a product of M elementary reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (M)
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,M).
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The N-by-N matrix Z can be computed by
!&gt;
!&gt;     Z =  Z(1)*Z(2)* ... *Z(M)
!&gt;
!&gt;  where each N-by-N Z(k) is given by
!&gt;
!&gt;     Z(k) = I - tau(k)*v(k)*v(k)**T
!&gt;
!&gt;  with v(k) is the kth row vector of the M-by-N matrix
!&gt;
!&gt;     V = ( I   A(:,M+1:N) )
!&gt;
!&gt;  I is the M-by-M identity matrix, A(:,M+1:N)
!&gt;  is the output stored in A on exit from STZRZF,
!&gt;  and tau(k) is the kth element of the array TAU.
!&gt;
!&gt; </pre> <h3>subroutine ztzrzf (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZTZRZF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTZRZF reduces the M-by-N ( M&lt;=N ) complex upper trapezoidal matrix A
!&gt; to upper triangular form by means of unitary transformations.
!&gt;
!&gt; The upper trapezoidal matrix A is factored as
!&gt;
!&gt;    A = ( R  0 ) * Z,
!&gt;
!&gt; where Z is an N-by-N unitary matrix and R is an M-by-M upper
!&gt; triangular matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the leading M-by-N upper trapezoidal part of the
!&gt;          array A must contain the matrix to be factorized.
!&gt;          On exit, the leading M-by-M upper triangular part of A
!&gt;          contains the upper triangular matrix R, and elements M+1 to
!&gt;          N of the first M rows of A, with the array TAU, represent the
!&gt;          unitary matrix Z as a product of M elementary reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (M)
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,M).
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The N-by-N matrix Z can be computed by
!&gt;
!&gt;     Z =  Z(1)*Z(2)* ... *Z(M)
!&gt;
!&gt;  where each N-by-N Z(k) is given by
!&gt;
!&gt;     Z(k) = I - tau(k)*v(k)*v(k)**H
!&gt;
!&gt;  with v(k) is the kth row vector of the M-by-N matrix
!&gt;
!&gt;     V = ( I   A(:,M+1:N) )
!&gt;
!&gt;  I is the M-by-M identity matrix, A(:,M+1:N)
!&gt;  is the output stored in A on exit from ZTZRZF,
!&gt;  and tau(k) is the kth element of the array TAU.
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
