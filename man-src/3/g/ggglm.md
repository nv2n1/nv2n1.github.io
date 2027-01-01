---
title: "ggglm(3)"
name: "ggglm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ggglm/"
description: "ggglm – ggglm: Gauss-Markov linear model"
---

<p>ggglm – ggglm: Gauss-Markov linear model</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cggglm (n, m, p, a, lda, b, ldb, d, x, y, work, lwork, info) CGGGLM subroutine dggglm (n, m, p, a, lda, b, ldb, d, x, y, work, lwork, info) DGGGLM subroutine sggglm (n, m, p, a, lda, b, ldb, d, x, y, work, lwork, info) SGGGLM subroutine zggglm (n, m, p, a, lda, b, ldb, d, x, y, work, lwork, info) ZGGGLM</p> <h2>Function Documentation</h2> <h3>subroutine cggglm (integer n, integer m, integer p, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) d, complex, dimension( * ) x, complex, dimension( * ) y, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGGGLM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGGLM solves a general Gauss-Markov linear model (GLM) problem:
!&gt;
!&gt;         minimize || y ||_2   subject to   d = A*x + B*y
!&gt;             x
!&gt;
!&gt; where A is an N-by-M matrix, B is an N-by-P matrix, and d is a
!&gt; given N-vector. It is assumed that M &lt;= N &lt;= M+P, and
!&gt;
!&gt;            rank(A) = M    and    rank( A B ) = N.
!&gt;
!&gt; Under these assumptions, the constrained equation is always
!&gt; consistent, and there is a unique solution x and a minimal 2-norm
!&gt; solution y, which is obtained using a generalized QR factorization
!&gt; of the matrices (A, B) given by
!&gt;
!&gt;    A = Q*(R),   B = Q*T*Z.
!&gt;          (0)
!&gt;
!&gt; In particular, if matrix B is square nonsingular, then the problem
!&gt; GLM is equivalent to the following weighted linear least squares
!&gt; problem
!&gt;
!&gt;              minimize || inv(B)*(d-A*x) ||_2
!&gt;                  x
!&gt;
!&gt; where inv(B) denotes the inverse of B.
!&gt;
!&gt; Callers of this subroutine should note that the singularity/rank-deficiency checks
!&gt; implemented in this subroutine are rudimentary. The CTRTRS subroutine called by this
!&gt; subroutine only signals a failure due to singularity if the problem is exactly singular.
!&gt;
!&gt; It is conceivable for one (or more) of the factors involved in the generalized QR
!&gt; factorization of the pair (A, B) to be subnormally close to singularity without this
!&gt; subroutine signalling an error. The solutions computed for such almost-rank-deficient
!&gt; problems may be less accurate due to a loss of numerical precision.
!&gt; 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix A.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of columns of the matrix B.  P &gt;= N-M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,M)
!&gt;          On entry, the N-by-M matrix A.
!&gt;          On exit, the upper triangular part of the array A contains
!&gt;          the M-by-M upper triangular matrix R.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,P)
!&gt;          On entry, the N-by-P matrix B.
!&gt;          On exit, if N &lt;= P, the upper triangle of the subarray
!&gt;          B(1:N,P-N+1:P) contains the N-by-N upper triangular matrix T;
!&gt;          if N &gt; P, the elements on and above the (N-P)th subdiagonal
!&gt;          contain the N-by-P upper trapezoidal matrix T.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (N)
!&gt;          On entry, D is the left hand side of the GLM equation.
!&gt;          On exit, D is destroyed.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (M)
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension (P)
!&gt;
!&gt;          On exit, X and Y are the solutions of the GLM problem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N+M+P).
!&gt;          For optimum performance, LWORK &gt;= M+min(N,P)+max(N,P)*NB,
!&gt;          where NB is an upper bound for the optimal blocksizes for
!&gt;          CGEQRF, CGERQF, CUNMQR and CUNMRQ.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1:  the upper triangular factor R associated with A in the
!&gt;                generalized QR factorization of the pair (A, B) is exactly
!&gt;                singular, so that rank(A) &lt; M; the least squares
!&gt;                solution could not be computed.
!&gt;          = 2:  the bottom (N-M) by (N-M) part of the upper trapezoidal
!&gt;                factor T associated with B in the generalized QR
!&gt;                factorization of the pair (A, B) is exactly singular, so that
!&gt;                rank( A B ) &lt; N; the least squares solution could not
!&gt;                be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dggglm (integer n, integer m, integer p, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) d, double precision, dimension( * ) x, double precision, dimension( * ) y, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGGGLM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGGLM solves a general Gauss-Markov linear model (GLM) problem:
!&gt;
!&gt;         minimize || y ||_2   subject to   d = A*x + B*y
!&gt;             x
!&gt;
!&gt; where A is an N-by-M matrix, B is an N-by-P matrix, and d is a
!&gt; given N-vector. It is assumed that M &lt;= N &lt;= M+P, and
!&gt;
!&gt;            rank(A) = M    and    rank( A B ) = N.
!&gt;
!&gt; Under these assumptions, the constrained equation is always
!&gt; consistent, and there is a unique solution x and a minimal 2-norm
!&gt; solution y, which is obtained using a generalized QR factorization
!&gt; of the matrices (A, B) given by
!&gt;
!&gt;    A = Q*(R),   B = Q*T*Z.
!&gt;          (0)
!&gt;
!&gt; In particular, if matrix B is square nonsingular, then the problem
!&gt; GLM is equivalent to the following weighted linear least squares
!&gt; problem
!&gt;
!&gt;              minimize || inv(B)*(d-A*x) ||_2
!&gt;                  x
!&gt;
!&gt; where inv(B) denotes the inverse of B.
!&gt;
!&gt; Callers of this subroutine should note that the singularity/rank-deficiency checks
!&gt; implemented in this subroutine are rudimentary. The DTRTRS subroutine called by this
!&gt; subroutine only signals a failure due to singularity if the problem is exactly singular.
!&gt;
!&gt; It is conceivable for one (or more) of the factors involved in the generalized QR
!&gt; factorization of the pair (A, B) to be subnormally close to singularity without this
!&gt; subroutine signalling an error. The solutions computed for such almost-rank-deficient
!&gt; problems may be less accurate due to a loss of numerical precision.
!&gt; 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix A.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of columns of the matrix B.  P &gt;= N-M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,M)
!&gt;          On entry, the N-by-M matrix A.
!&gt;          On exit, the upper triangular part of the array A contains
!&gt;          the M-by-M upper triangular matrix R.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,P)
!&gt;          On entry, the N-by-P matrix B.
!&gt;          On exit, if N &lt;= P, the upper triangle of the subarray
!&gt;          B(1:N,P-N+1:P) contains the N-by-N upper triangular matrix T;
!&gt;          if N &gt; P, the elements on and above the (N-P)th subdiagonal
!&gt;          contain the N-by-P upper trapezoidal matrix T.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, D is the left hand side of the GLM equation.
!&gt;          On exit, D is destroyed.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (M)
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension (P)
!&gt;
!&gt;          On exit, X and Y are the solutions of the GLM problem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N+M+P).
!&gt;          For optimum performance, LWORK &gt;= M+min(N,P)+max(N,P)*NB,
!&gt;          where NB is an upper bound for the optimal blocksizes for
!&gt;          DGEQRF, SGERQF, DORMQR and SORMRQ.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1:  the upper triangular factor R associated with A in the
!&gt;                generalized QR factorization of the pair (A, B) is exactly
!&gt;                singular, so that rank(A) &lt; M; the least squares
!&gt;                solution could not be computed.
!&gt;          = 2:  the bottom (N-M) by (N-M) part of the upper trapezoidal
!&gt;                factor T associated with B in the generalized QR
!&gt;                factorization of the pair (A, B) is exactly singular, so that
!&gt;                rank( A B ) &lt; N; the least squares solution could not
!&gt;                be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sggglm (integer n, integer m, integer p, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) d, real, dimension( * ) x, real, dimension( * ) y, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGGGLM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGGLM solves a general Gauss-Markov linear model (GLM) problem:
!&gt;
!&gt;         minimize || y ||_2   subject to   d = A*x + B*y
!&gt;             x
!&gt;
!&gt; where A is an N-by-M matrix, B is an N-by-P matrix, and d is a
!&gt; given N-vector. It is assumed that M &lt;= N &lt;= M+P, and
!&gt;
!&gt;            rank(A) = M    and    rank( A B ) = N.
!&gt;
!&gt; Under these assumptions, the constrained equation is always
!&gt; consistent, and there is a unique solution x and a minimal 2-norm
!&gt; solution y, which is obtained using a generalized QR factorization
!&gt; of the matrices (A, B) given by
!&gt;
!&gt;    A = Q*(R),   B = Q*T*Z.
!&gt;          (0)
!&gt;
!&gt; In particular, if matrix B is square nonsingular, then the problem
!&gt; GLM is equivalent to the following weighted linear least squares
!&gt; problem
!&gt;
!&gt;              minimize || inv(B)*(d-A*x) ||_2
!&gt;                  x
!&gt;
!&gt; where inv(B) denotes the inverse of B.
!&gt;
!&gt; Callers of this subroutine should note that the singularity/rank-deficiency checks
!&gt; implemented in this subroutine are rudimentary. The STRTRS subroutine called by this
!&gt; subroutine only signals a failure due to singularity if the problem is exactly singular.
!&gt;
!&gt; It is conceivable for one (or more) of the factors involved in the generalized QR
!&gt; factorization of the pair (A, B) to be subnormally close to singularity without this
!&gt; subroutine signalling an error. The solutions computed for such almost-rank-deficient
!&gt; problems may be less accurate due to a loss of numerical precision.
!&gt; 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix A.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of columns of the matrix B.  P &gt;= N-M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,M)
!&gt;          On entry, the N-by-M matrix A.
!&gt;          On exit, the upper triangular part of the array A contains
!&gt;          the M-by-M upper triangular matrix R.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,P)
!&gt;          On entry, the N-by-P matrix B.
!&gt;          On exit, if N &lt;= P, the upper triangle of the subarray
!&gt;          B(1:N,P-N+1:P) contains the N-by-N upper triangular matrix T;
!&gt;          if N &gt; P, the elements on and above the (N-P)th subdiagonal
!&gt;          contain the N-by-P upper trapezoidal matrix T.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, D is the left hand side of the GLM equation.
!&gt;          On exit, D is destroyed.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (M)
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension (P)
!&gt;
!&gt;          On exit, X and Y are the solutions of the GLM problem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N+M+P).
!&gt;          For optimum performance, LWORK &gt;= M+min(N,P)+max(N,P)*NB,
!&gt;          where NB is an upper bound for the optimal blocksizes for
!&gt;          SGEQRF, SGERQF, SORMQR and SORMRQ.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1:  the upper triangular factor R associated with A in the
!&gt;                generalized QR factorization of the pair (A, B) is exactly
!&gt;                singular, so that rank(A) &lt; M; the least squares
!&gt;                solution could not be computed.
!&gt;          = 2:  the bottom (N-M) by (N-M) part of the upper trapezoidal
!&gt;                factor T associated with B in the generalized QR
!&gt;                factorization of the pair (A, B) is exactly singular, so that
!&gt;                rank( A B ) &lt; N; the least squares solution could not
!&gt;                be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zggglm (integer n, integer m, integer p, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) d, complex*16, dimension( * ) x, complex*16, dimension( * ) y, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGGGLM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGGLM solves a general Gauss-Markov linear model (GLM) problem:
!&gt;
!&gt;         minimize || y ||_2   subject to   d = A*x + B*y
!&gt;             x
!&gt;
!&gt; where A is an N-by-M matrix, B is an N-by-P matrix, and d is a
!&gt; given N-vector. It is assumed that M &lt;= N &lt;= M+P, and
!&gt;
!&gt;            rank(A) = M    and    rank( A B ) = N.
!&gt;
!&gt; Under these assumptions, the constrained equation is always
!&gt; consistent, and there is a unique solution x and a minimal 2-norm
!&gt; solution y, which is obtained using a generalized QR factorization
!&gt; of the matrices (A, B) given by
!&gt;
!&gt;    A = Q*(R),   B = Q*T*Z.
!&gt;          (0)
!&gt;
!&gt; In particular, if matrix B is square nonsingular, then the problem
!&gt; GLM is equivalent to the following weighted linear least squares
!&gt; problem
!&gt;
!&gt;              minimize || inv(B)*(d-A*x) ||_2
!&gt;                  x
!&gt;
!&gt; where inv(B) denotes the inverse of B.
!&gt;
!&gt; Callers of this subroutine should note that the singularity/rank-deficiency checks
!&gt; implemented in this subroutine are rudimentary. The ZTRTRS subroutine called by this
!&gt; subroutine only signals a failure due to singularity if the problem is exactly singular.
!&gt;
!&gt; It is conceivable for one (or more) of the factors involved in the generalized QR
!&gt; factorization of the pair (A, B) to be subnormally close to singularity without this
!&gt; subroutine signalling an error. The solutions computed for such almost-rank-deficient
!&gt; problems may be less accurate due to a loss of numerical precision.
!&gt; 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix A.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of columns of the matrix B.  P &gt;= N-M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,M)
!&gt;          On entry, the N-by-M matrix A.
!&gt;          On exit, the upper triangular part of the array A contains
!&gt;          the M-by-M upper triangular matrix R.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,P)
!&gt;          On entry, the N-by-P matrix B.
!&gt;          On exit, if N &lt;= P, the upper triangle of the subarray
!&gt;          B(1:N,P-N+1:P) contains the N-by-N upper triangular matrix T;
!&gt;          if N &gt; P, the elements on and above the (N-P)th subdiagonal
!&gt;          contain the N-by-P upper trapezoidal matrix T.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (N)
!&gt;          On entry, D is the left hand side of the GLM equation.
!&gt;          On exit, D is destroyed.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (M)
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension (P)
!&gt;
!&gt;          On exit, X and Y are the solutions of the GLM problem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N+M+P).
!&gt;          For optimum performance, LWORK &gt;= M+min(N,P)+max(N,P)*NB,
!&gt;          where NB is an upper bound for the optimal blocksizes for
!&gt;          ZGEQRF, ZGERQF, ZUNMQR and ZUNMRQ.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1:  the upper triangular factor R associated with A in the
!&gt;                generalized QR factorization of the pair (A, B) is exactly
!&gt;                singular, so that rank(A) &lt; M; the least squares
!&gt;                solution could not be computed.
!&gt;          = 2:  the bottom (N-M) by (N-M) part of the upper trapezoidal
!&gt;                factor T associated with B in the generalized QR
!&gt;                factorization of the pair (A, B) is exactly singular, so that
!&gt;                rank( A B ) &lt; N; the least squares solution could not
!&gt;                be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
