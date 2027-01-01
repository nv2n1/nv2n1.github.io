---
title: "gglse(3)"
name: "gglse"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gglse/"
description: "gglse – gglse: equality-constrained least squares"
---

<p>gglse – gglse: equality-constrained least squares</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgglse (m, n, p, a, lda, b, ldb, c, d, x, work, lwork, info) CGGLSE solves overdetermined or underdetermined systems for OTHER matrices subroutine dgglse (m, n, p, a, lda, b, ldb, c, d, x, work, lwork, info) DGGLSE solves overdetermined or underdetermined systems for OTHER matrices subroutine sgglse (m, n, p, a, lda, b, ldb, c, d, x, work, lwork, info) SGGLSE solves overdetermined or underdetermined systems for OTHER matrices subroutine zgglse (m, n, p, a, lda, b, ldb, c, d, x, work, lwork, info) ZGGLSE solves overdetermined or underdetermined systems for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgglse (integer m, integer n, integer p, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) c, complex, dimension( * ) d, complex, dimension( * ) x, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> CGGLSE solves overdetermined or underdetermined systems for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGLSE solves the linear equality-constrained least squares (LSE)
!&gt; problem:
!&gt;
!&gt;         minimize || c - A*x ||_2   subject to   B*x = d
!&gt;
!&gt; where A is an M-by-N matrix, B is a P-by-N matrix, c is a given
!&gt; M-vector, and d is a given P-vector. It is assumed that
!&gt; P &lt;= N &lt;= M+P, and
!&gt;
!&gt;          rank(B) = P and  rank( (A) ) = N.
!&gt;                               ( (B) )
!&gt;
!&gt; These conditions ensure that the LSE problem has a unique solution,
!&gt; which is obtained using a generalized RQ factorization of the
!&gt; matrices (B, A) given by
!&gt;
!&gt;    B = (0 R)*Q,   A = Z*T*Q.
!&gt;
!&gt; Callers of this subroutine should note that the singularity/rank-deficiency checks
!&gt; implemented in this subroutine are rudimentary. The CTRTRS subroutine called by this
!&gt; subroutine only signals a failure due to singularity if the problem is exactly singular.
!&gt;
!&gt; It is conceivable for one (or more) of the factors involved in the generalized RQ
!&gt; factorization of the pair (B, A) to be subnormally close to singularity without this
!&gt; subroutine signalling an error. The solutions computed for such almost-rank-deficient
!&gt; problems may be less accurate due to a loss of numerical precision.
!&gt; 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B. 0 &lt;= P &lt;= N &lt;= M+P.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(M,N)-by-N upper trapezoidal matrix T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, the upper triangle of the subarray B(1:P,N-P+1:N)
!&gt;          contains the P-by-P upper triangular matrix R.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (M)
!&gt;          On entry, C contains the right hand side vector for the
!&gt;          least squares part of the LSE problem.
!&gt;          On exit, the residual sum of squares for the solution
!&gt;          is given by the sum of squares of elements N-P+1 to M of
!&gt;          vector C.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (P)
!&gt;          On entry, D contains the right hand side vector for the
!&gt;          constrained equation.
!&gt;          On exit, D is destroyed.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (N)
!&gt;          On exit, X is the solution of the LSE problem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,M+N+P).
!&gt;          For optimum performance LWORK &gt;= P+min(M,N)+max(M,N)*NB,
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
!&gt;          = 1:  the upper triangular factor R associated with B in the
!&gt;                generalized RQ factorization of the pair (B, A) is exactly
!&gt;                singular, so that rank(B) &lt; P; the least squares
!&gt;                solution could not be computed.
!&gt;          = 2:  the (N-P) by (N-P) part of the upper trapezoidal factor
!&gt;                T associated with A in the generalized RQ factorization
!&gt;                of the pair (B, A) is exactly singular, so that
!&gt;                rank( (A) ) &lt; N; the least squares solution could not
!&gt;                    ( (B) )
!&gt;                be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgglse (integer m, integer n, integer p, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) c, double precision, dimension( * ) d, double precision, dimension( * ) x, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DGGLSE solves overdetermined or underdetermined systems for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGLSE solves the linear equality-constrained least squares (LSE)
!&gt; problem:
!&gt;
!&gt;         minimize || c - A*x ||_2   subject to   B*x = d
!&gt;
!&gt; where A is an M-by-N matrix, B is a P-by-N matrix, c is a given
!&gt; M-vector, and d is a given P-vector. It is assumed that
!&gt; P &lt;= N &lt;= M+P, and
!&gt;
!&gt;          rank(B) = P and  rank( (A) ) = N.
!&gt;                               ( (B) )
!&gt;
!&gt; These conditions ensure that the LSE problem has a unique solution,
!&gt; which is obtained using a generalized RQ factorization of the
!&gt; matrices (B, A) given by
!&gt;
!&gt;    B = (0 R)*Q,   A = Z*T*Q.
!&gt;
!&gt; Callers of this subroutine should note that the singularity/rank-deficiency checks
!&gt; implemented in this subroutine are rudimentary. The DTRTRS subroutine called by this
!&gt; subroutine only signals a failure due to singularity if the problem is exactly singular.
!&gt;
!&gt; It is conceivable for one (or more) of the factors involved in the generalized RQ
!&gt; factorization of the pair (B, A) to be subnormally close to singularity without this
!&gt; subroutine signalling an error. The solutions computed for such almost-rank-deficient
!&gt; problems may be less accurate due to a loss of numerical precision.
!&gt; 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B. 0 &lt;= P &lt;= N &lt;= M+P.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(M,N)-by-N upper trapezoidal matrix T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, the upper triangle of the subarray B(1:P,N-P+1:N)
!&gt;          contains the P-by-P upper triangular matrix R.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (M)
!&gt;          On entry, C contains the right hand side vector for the
!&gt;          least squares part of the LSE problem.
!&gt;          On exit, the residual sum of squares for the solution
!&gt;          is given by the sum of squares of elements N-P+1 to M of
!&gt;          vector C.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (P)
!&gt;          On entry, D contains the right hand side vector for the
!&gt;          constrained equation.
!&gt;          On exit, D is destroyed.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (N)
!&gt;          On exit, X is the solution of the LSE problem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,M+N+P).
!&gt;          For optimum performance LWORK &gt;= P+min(M,N)+max(M,N)*NB,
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
!&gt;          = 1:  the upper triangular factor R associated with B in the
!&gt;                generalized RQ factorization of the pair (B, A) is exactly
!&gt;                singular, so that rank(B) &lt; P; the least squares
!&gt;                solution could not be computed.
!&gt;          = 2:  the (N-P) by (N-P) part of the upper trapezoidal factor
!&gt;                T associated with A in the generalized RQ factorization
!&gt;                of the pair (B, A) is exactly singular, so that
!&gt;                rank( (A) ) &lt; N; the least squares solution could not
!&gt;                    ( (B) )
!&gt;                be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgglse (integer m, integer n, integer p, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) c, real, dimension( * ) d, real, dimension( * ) x, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SGGLSE solves overdetermined or underdetermined systems for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGLSE solves the linear equality-constrained least squares (LSE)
!&gt; problem:
!&gt;
!&gt;         minimize || c - A*x ||_2   subject to   B*x = d
!&gt;
!&gt; where A is an M-by-N matrix, B is a P-by-N matrix, c is a given
!&gt; M-vector, and d is a given P-vector. It is assumed that
!&gt; P &lt;= N &lt;= M+P, and
!&gt;
!&gt;          rank(B) = P and  rank( (A) ) = N.
!&gt;                               ( (B) )
!&gt;
!&gt; These conditions ensure that the LSE problem has a unique solution,
!&gt; which is obtained using a generalized RQ factorization of the
!&gt; matrices (B, A) given by
!&gt;
!&gt;    B = (0 R)*Q,   A = Z*T*Q.
!&gt;
!&gt; Callers of this subroutine should note that the singularity/rank-deficiency checks
!&gt; implemented in this subroutine are rudimentary. The STRTRS subroutine called by this
!&gt; subroutine only signals a failure due to singularity if the problem is exactly singular.
!&gt;
!&gt; It is conceivable for one (or more) of the factors involved in the generalized RQ
!&gt; factorization of the pair (B, A) to be subnormally close to singularity without this
!&gt; subroutine signalling an error. The solutions computed for such almost-rank-deficient
!&gt; problems may be less accurate due to a loss of numerical precision.
!&gt; 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B. 0 &lt;= P &lt;= N &lt;= M+P.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(M,N)-by-N upper trapezoidal matrix T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, the upper triangle of the subarray B(1:P,N-P+1:N)
!&gt;          contains the P-by-P upper triangular matrix R.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (M)
!&gt;          On entry, C contains the right hand side vector for the
!&gt;          least squares part of the LSE problem.
!&gt;          On exit, the residual sum of squares for the solution
!&gt;          is given by the sum of squares of elements N-P+1 to M of
!&gt;          vector C.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (P)
!&gt;          On entry, D contains the right hand side vector for the
!&gt;          constrained equation.
!&gt;          On exit, D is destroyed.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (N)
!&gt;          On exit, X is the solution of the LSE problem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,M+N+P).
!&gt;          For optimum performance LWORK &gt;= P+min(M,N)+max(M,N)*NB,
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
!&gt;          = 1:  the upper triangular factor R associated with B in the
!&gt;                generalized RQ factorization of the pair (B, A) is exactly
!&gt;                singular, so that rank(B) &lt; P; the least squares
!&gt;                solution could not be computed.
!&gt;          = 2:  the (N-P) by (N-P) part of the upper trapezoidal factor
!&gt;                T associated with A in the generalized RQ factorization
!&gt;                of the pair (B, A) is exactly singular, so that
!&gt;                rank( (A) ) &lt; N; the least squares solution could not
!&gt;                    ( (B) )
!&gt;                be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgglse (integer m, integer n, integer p, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) c, complex*16, dimension( * ) d, complex*16, dimension( * ) x, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> ZGGLSE solves overdetermined or underdetermined systems for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGLSE solves the linear equality-constrained least squares (LSE)
!&gt; problem:
!&gt;
!&gt;         minimize || c - A*x ||_2   subject to   B*x = d
!&gt;
!&gt; where A is an M-by-N matrix, B is a P-by-N matrix, c is a given
!&gt; M-vector, and d is a given P-vector. It is assumed that
!&gt; P &lt;= N &lt;= M+P, and
!&gt;
!&gt;          rank(B) = P and  rank( (A) ) = N.
!&gt;                               ( (B) )
!&gt;
!&gt; These conditions ensure that the LSE problem has a unique solution,
!&gt; which is obtained using a generalized RQ factorization of the
!&gt; matrices (B, A) given by
!&gt;
!&gt;    B = (0 R)*Q,   A = Z*T*Q.
!&gt;
!&gt; Callers of this subroutine should note that the singularity/rank-deficiency checks
!&gt; implemented in this subroutine are rudimentary. The ZTRTRS subroutine called by this
!&gt; subroutine only signals a failure due to singularity if the problem is exactly singular.
!&gt;
!&gt; It is conceivable for one (or more) of the factors involved in the generalized RQ
!&gt; factorization of the pair (B, A) to be subnormally close to singularity without this
!&gt; subroutine signalling an error. The solutions computed for such almost-rank-deficient
!&gt; problems may be less accurate due to a loss of numerical precision.
!&gt; 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B. 0 &lt;= P &lt;= N &lt;= M+P.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(M,N)-by-N upper trapezoidal matrix T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, the upper triangle of the subarray B(1:P,N-P+1:N)
!&gt;          contains the P-by-P upper triangular matrix R.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (M)
!&gt;          On entry, C contains the right hand side vector for the
!&gt;          least squares part of the LSE problem.
!&gt;          On exit, the residual sum of squares for the solution
!&gt;          is given by the sum of squares of elements N-P+1 to M of
!&gt;          vector C.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (P)
!&gt;          On entry, D contains the right hand side vector for the
!&gt;          constrained equation.
!&gt;          On exit, D is destroyed.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (N)
!&gt;          On exit, X is the solution of the LSE problem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,M+N+P).
!&gt;          For optimum performance LWORK &gt;= P+min(M,N)+max(M,N)*NB,
!&gt;          where NB is an upper bound for the optimal blocksizes for
!&gt;          ZGEQRF, CGERQF, ZUNMQR and CUNMRQ.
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
!&gt;          = 1:  the upper triangular factor R associated with B in the
!&gt;                generalized RQ factorization of the pair (B, A) is exactly
!&gt;                singular, so that rank(B) &lt; P; the least squares
!&gt;                solution could not be computed.
!&gt;          = 2:  the (N-P) by (N-P) part of the upper trapezoidal factor
!&gt;                T associated with A in the generalized RQ factorization
!&gt;                of the pair (B, A) is exactly singular, so that
!&gt;                rank( (A) ) &lt; N; the least squares solution could not
!&gt;                    ( (B) )
!&gt;                be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
