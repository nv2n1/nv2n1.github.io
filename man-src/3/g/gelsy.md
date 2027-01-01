---
title: "gelsy(3)"
name: "gelsy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelsy/"
description: "gelsy – gelsy: least squares using complete orthogonal factor"
---

<p>gelsy – gelsy: least squares using complete orthogonal factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgelsy (m, n, nrhs, a, lda, b, ldb, jpvt, rcond, rank, work, lwork, rwork, info) CGELSY solves overdetermined or underdetermined systems for GE matrices subroutine dgelsy (m, n, nrhs, a, lda, b, ldb, jpvt, rcond, rank, work, lwork, info) DGELSY solves overdetermined or underdetermined systems for GE matrices subroutine sgelsy (m, n, nrhs, a, lda, b, ldb, jpvt, rcond, rank, work, lwork, info) SGELSY solves overdetermined or underdetermined systems for GE matrices subroutine zgelsy (m, n, nrhs, a, lda, b, ldb, jpvt, rcond, rank, work, lwork, rwork, info) ZGELSY solves overdetermined or underdetermined systems for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgelsy (integer m, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, integer, dimension( * ) jpvt, real rcond, integer rank, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b> CGELSY solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGELSY computes the minimum-norm solution to a complex linear least
!&gt; squares problem:
!&gt;     minimize || A * X - B ||
!&gt; using a complete orthogonal factorization of A.  A is an M-by-N
!&gt; matrix which may be rank-deficient.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution
!&gt; matrix X.
!&gt;
!&gt; The routine first computes a QR factorization with column pivoting:
!&gt;     A * P = Q * [ R11 R12 ]
!&gt;                 [  0  R22 ]
!&gt; with R11 defined as the largest leading submatrix whose estimated
!&gt; condition number is less than 1/RCOND.  The order of R11, RANK,
!&gt; is the effective rank of A.
!&gt;
!&gt; Then, R22 is considered to be negligible, and R12 is annihilated
!&gt; by unitary transformations from the right, arriving at the
!&gt; complete orthogonal factorization:
!&gt;    A * P = Q * [ T11 0 ] * Z
!&gt;                [  0  0 ]
!&gt; The minimum-norm solution is then
!&gt;    X = P * Z**H [ inv(T11)*Q1**H*B ]
!&gt;                 [        0         ]
!&gt; where Q1 consists of the first RANK columns of Q.
!&gt;
!&gt; This routine is basically identical to the original xGELSX except
!&gt; three differences:
!&gt;   o The permutation of matrix B (the right hand side) is faster and
!&gt;     more simple.
!&gt;   o The call to the subroutine xGEQPF has been substituted by the
!&gt;     the call to the subroutine xGEQP3. This subroutine is a Blas-3
!&gt;     version of the QR factorization with column pivoting.
!&gt;   o Matrix B (the right hand side) is updated with Blas-3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of
!&gt;          columns of matrices B and X. NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A has been overwritten by details of its
!&gt;          complete orthogonal factorization.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the M-by-NRHS right hand side matrix B.
!&gt;          On exit, the N-by-NRHS solution matrix X.
!&gt;          If M = 0 or N = 0, B is not referenced.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,M,N).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(i) .ne. 0, the i-th column of A is permuted
!&gt;          to the front of AP, otherwise column i is a free column.
!&gt;          On exit, if JPVT(i) = k, then the i-th column of A*P
!&gt;          was the k-th column of A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          RCOND is used to determine the effective rank of A, which
!&gt;          is defined as the order of the largest leading triangular
!&gt;          submatrix R11 in the QR factorization with pivoting of A,
!&gt;          whose estimated condition number &lt; 1/RCOND.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The effective rank of A, i.e., the order of the submatrix
!&gt;          R11.  This is the same as the order of the submatrix T11
!&gt;          in the complete orthogonal factorization of A.
!&gt;          If NRHS = 0, RANK = 0 on output.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          The unblocked strategy requires that:
!&gt;            LWORK &gt;= MN + MAX( 2*MN, N+1, MN+NRHS )
!&gt;          where MN = min(M,N).
!&gt;          The block algorithm requires that:
!&gt;            LWORK &gt;= MN + MAX( 2*MN, NB*(N+1), MN+MN*NB, MN+NB*NRHS )
!&gt;          where NB is an upper bound on the blocksize returned
!&gt;          by ILAENV for the routines CGEQP3, CTZRZF, CTZRQF, CUNMQR,
!&gt;          and CUNMRZ.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA
<br/>
E. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain
<br/>
G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain
</p> <h3>subroutine dgelsy (integer m, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, integer, dimension( * ) jpvt, double precision rcond, integer rank, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DGELSY solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGELSY computes the minimum-norm solution to a real linear least
!&gt; squares problem:
!&gt;     minimize || A * X - B ||
!&gt; using a complete orthogonal factorization of A.  A is an M-by-N
!&gt; matrix which may be rank-deficient.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution
!&gt; matrix X.
!&gt;
!&gt; The routine first computes a QR factorization with column pivoting:
!&gt;     A * P = Q * [ R11 R12 ]
!&gt;                 [  0  R22 ]
!&gt; with R11 defined as the largest leading submatrix whose estimated
!&gt; condition number is less than 1/RCOND.  The order of R11, RANK,
!&gt; is the effective rank of A.
!&gt;
!&gt; Then, R22 is considered to be negligible, and R12 is annihilated
!&gt; by orthogonal transformations from the right, arriving at the
!&gt; complete orthogonal factorization:
!&gt;    A * P = Q * [ T11 0 ] * Z
!&gt;                [  0  0 ]
!&gt; The minimum-norm solution is then
!&gt;    X = P * Z**T [ inv(T11)*Q1**T*B ]
!&gt;                 [        0         ]
!&gt; where Q1 consists of the first RANK columns of Q.
!&gt;
!&gt; This routine is basically identical to the original xGELSX except
!&gt; three differences:
!&gt;   o The call to the subroutine xGEQPF has been substituted by the
!&gt;     the call to the subroutine xGEQP3. This subroutine is a Blas-3
!&gt;     version of the QR factorization with column pivoting.
!&gt;   o Matrix B (the right hand side) is updated with Blas-3.
!&gt;   o The permutation of matrix B (the right hand side) is faster and
!&gt;     more simple.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of
!&gt;          columns of matrices B and X. NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A has been overwritten by details of its
!&gt;          complete orthogonal factorization.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the M-by-NRHS right hand side matrix B.
!&gt;          On exit, the N-by-NRHS solution matrix X.
!&gt;          If M = 0 or N = 0, B is not referenced.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,M,N).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(i) .ne. 0, the i-th column of A is permuted
!&gt;          to the front of AP, otherwise column i is a free column.
!&gt;          On exit, if JPVT(i) = k, then the i-th column of AP
!&gt;          was the k-th column of A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          RCOND is used to determine the effective rank of A, which
!&gt;          is defined as the order of the largest leading triangular
!&gt;          submatrix R11 in the QR factorization with pivoting of A,
!&gt;          whose estimated condition number &lt; 1/RCOND.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The effective rank of A, i.e., the order of the submatrix
!&gt;          R11.  This is the same as the order of the submatrix T11
!&gt;          in the complete orthogonal factorization of A.
!&gt;          If NRHS = 0, RANK = 0 on output.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          The unblocked strategy requires that:
!&gt;             LWORK &gt;= MAX( MN+3*N+1, 2*MN+NRHS ),
!&gt;          where MN = min( M, N ).
!&gt;          The block algorithm requires that:
!&gt;             LWORK &gt;= MAX( MN+2*N+NB*(N+1), 2*MN+NB*NRHS ),
!&gt;          where NB is an upper bound on the blocksize returned
!&gt;          by ILAENV for the routines DGEQP3, DTZRZF, STZRQF, DORMQR,
!&gt;          and DORMRZ.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: If INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA
<br/>
E. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain
<br/>
G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain
</p> <h3>subroutine sgelsy (integer m, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, integer, dimension( * ) jpvt, real rcond, integer rank, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SGELSY solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGELSY computes the minimum-norm solution to a real linear least
!&gt; squares problem:
!&gt;     minimize || A * X - B ||
!&gt; using a complete orthogonal factorization of A.  A is an M-by-N
!&gt; matrix which may be rank-deficient.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution
!&gt; matrix X.
!&gt;
!&gt; The routine first computes a QR factorization with column pivoting:
!&gt;     A * P = Q * [ R11 R12 ]
!&gt;                 [  0  R22 ]
!&gt; with R11 defined as the largest leading submatrix whose estimated
!&gt; condition number is less than 1/RCOND.  The order of R11, RANK,
!&gt; is the effective rank of A.
!&gt;
!&gt; Then, R22 is considered to be negligible, and R12 is annihilated
!&gt; by orthogonal transformations from the right, arriving at the
!&gt; complete orthogonal factorization:
!&gt;    A * P = Q * [ T11 0 ] * Z
!&gt;                [  0  0 ]
!&gt; The minimum-norm solution is then
!&gt;    X = P * Z**T [ inv(T11)*Q1**T*B ]
!&gt;                 [        0         ]
!&gt; where Q1 consists of the first RANK columns of Q.
!&gt;
!&gt; This routine is basically identical to the original xGELSX except
!&gt; three differences:
!&gt;   o The call to the subroutine xGEQPF has been substituted by the
!&gt;     the call to the subroutine xGEQP3. This subroutine is a Blas-3
!&gt;     version of the QR factorization with column pivoting.
!&gt;   o Matrix B (the right hand side) is updated with Blas-3.
!&gt;   o The permutation of matrix B (the right hand side) is faster and
!&gt;     more simple.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of
!&gt;          columns of matrices B and X. NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A has been overwritten by details of its
!&gt;          complete orthogonal factorization.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the M-by-NRHS right hand side matrix B.
!&gt;          On exit, the N-by-NRHS solution matrix X.
!&gt;          If M = 0 or N = 0, B is not referenced.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,M,N).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(i) .ne. 0, the i-th column of A is permuted
!&gt;          to the front of AP, otherwise column i is a free column.
!&gt;          On exit, if JPVT(i) = k, then the i-th column of AP
!&gt;          was the k-th column of A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          RCOND is used to determine the effective rank of A, which
!&gt;          is defined as the order of the largest leading triangular
!&gt;          submatrix R11 in the QR factorization with pivoting of A,
!&gt;          whose estimated condition number &lt; 1/RCOND.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The effective rank of A, i.e., the order of the submatrix
!&gt;          R11.  This is the same as the order of the submatrix T11
!&gt;          in the complete orthogonal factorization of A.
!&gt;          If NRHS = 0, RANK = 0 on output.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          The unblocked strategy requires that:
!&gt;             LWORK &gt;= MAX( MN+3*N+1, 2*MN+NRHS ),
!&gt;          where MN = min( M, N ).
!&gt;          The block algorithm requires that:
!&gt;             LWORK &gt;= MAX( MN+2*N+NB*(N+1), 2*MN+NB*NRHS ),
!&gt;          where NB is an upper bound on the blocksize returned
!&gt;          by ILAENV for the routines SGEQP3, STZRZF, STZRQF, SORMQR,
!&gt;          and SORMRZ.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: If INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA
<br/>
E. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain
<br/>
G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain
</p> <h3>subroutine zgelsy (integer m, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, integer, dimension( * ) jpvt, double precision rcond, integer rank, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZGELSY solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGELSY computes the minimum-norm solution to a complex linear least
!&gt; squares problem:
!&gt;     minimize || A * X - B ||
!&gt; using a complete orthogonal factorization of A.  A is an M-by-N
!&gt; matrix which may be rank-deficient.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution
!&gt; matrix X.
!&gt;
!&gt; The routine first computes a QR factorization with column pivoting:
!&gt;     A * P = Q * [ R11 R12 ]
!&gt;                 [  0  R22 ]
!&gt; with R11 defined as the largest leading submatrix whose estimated
!&gt; condition number is less than 1/RCOND.  The order of R11, RANK,
!&gt; is the effective rank of A.
!&gt;
!&gt; Then, R22 is considered to be negligible, and R12 is annihilated
!&gt; by unitary transformations from the right, arriving at the
!&gt; complete orthogonal factorization:
!&gt;    A * P = Q * [ T11 0 ] * Z
!&gt;                [  0  0 ]
!&gt; The minimum-norm solution is then
!&gt;    X = P * Z**H [ inv(T11)*Q1**H*B ]
!&gt;                 [        0         ]
!&gt; where Q1 consists of the first RANK columns of Q.
!&gt;
!&gt; This routine is basically identical to the original xGELSX except
!&gt; three differences:
!&gt;   o The permutation of matrix B (the right hand side) is faster and
!&gt;     more simple.
!&gt;   o The call to the subroutine xGEQPF has been substituted by the
!&gt;     the call to the subroutine xGEQP3. This subroutine is a Blas-3
!&gt;     version of the QR factorization with column pivoting.
!&gt;   o Matrix B (the right hand side) is updated with Blas-3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of
!&gt;          columns of matrices B and X. NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A has been overwritten by details of its
!&gt;          complete orthogonal factorization.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the M-by-NRHS right hand side matrix B.
!&gt;          On exit, the N-by-NRHS solution matrix X.
!&gt;          If M = 0 or N = 0, B is not referenced.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,M,N).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(i) .ne. 0, the i-th column of A is permuted
!&gt;          to the front of AP, otherwise column i is a free column.
!&gt;          On exit, if JPVT(i) = k, then the i-th column of A*P
!&gt;          was the k-th column of A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          RCOND is used to determine the effective rank of A, which
!&gt;          is defined as the order of the largest leading triangular
!&gt;          submatrix R11 in the QR factorization with pivoting of A,
!&gt;          whose estimated condition number &lt; 1/RCOND.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The effective rank of A, i.e., the order of the submatrix
!&gt;          R11.  This is the same as the order of the submatrix T11
!&gt;          in the complete orthogonal factorization of A.
!&gt;          If NRHS = 0, RANK = 0 on output.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          The unblocked strategy requires that:
!&gt;            LWORK &gt;= MN + MAX( 2*MN, N+1, MN+NRHS )
!&gt;          where MN = min(M,N).
!&gt;          The block algorithm requires that:
!&gt;            LWORK &gt;= MN + MAX( 2*MN, NB*(N+1), MN+MN*NB, MN+NB*NRHS )
!&gt;          where NB is an upper bound on the blocksize returned
!&gt;          by ILAENV for the routines ZGEQP3, ZTZRZF, CTZRQF, ZUNMQR,
!&gt;          and ZUNMRZ.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA
<br/>
E. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain
<br/>
G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain
</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
