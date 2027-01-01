---
title: "gels(3)"
name: "gels"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gels/"
description: "gels – gels: least squares using QR/LQ"
---

<p>gels – gels: least squares using QR/LQ</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgels (trans, m, n, nrhs, a, lda, b, ldb, work, lwork, info) CGELS solves overdetermined or underdetermined systems for GE matrices subroutine dgels (trans, m, n, nrhs, a, lda, b, ldb, work, lwork, info) DGELS solves overdetermined or underdetermined systems for GE matrices subroutine sgels (trans, m, n, nrhs, a, lda, b, ldb, work, lwork, info) SGELS solves overdetermined or underdetermined systems for GE matrices subroutine zgels (trans, m, n, nrhs, a, lda, b, ldb, work, lwork, info) ZGELS solves overdetermined or underdetermined systems for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgels (character trans, integer m, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> CGELS solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGELS solves overdetermined or underdetermined complex linear systems
!&gt; involving an M-by-N matrix A, or its conjugate-transpose, using a QR
!&gt; or LQ factorization of A.
!&gt;
!&gt; It is assumed that A has full rank, and only a rudimentary protection
!&gt; against rank-deficient matrices is provided. This subroutine only detects
!&gt; exact rank-deficiency, where a diagonal element of the triangular factor
!&gt; of A is exactly zero.
!&gt;
!&gt; It is conceivable for one (or more) of the diagonal elements of the triangular
!&gt; factor of A to be subnormally tiny numbers without this subroutine signalling
!&gt; an error. The solutions computed for such almost-rank-deficient matrices may
!&gt; be less accurate due to a loss of numerical precision.
!&gt;
!&gt; The following options are provided:
!&gt;
!&gt; 1. If TRANS = 'N' and m &gt;= n:  find the least squares solution of
!&gt;    an overdetermined system, i.e., solve the least squares problem
!&gt;                 minimize || B - A*X ||.
!&gt;
!&gt; 2. If TRANS = 'N' and m &lt; n:  find the minimum norm solution of
!&gt;    an underdetermined system A * X = B.
!&gt;
!&gt; 3. If TRANS = 'C' and m &gt;= n:  find the minimum norm solution of
!&gt;    an underdetermined system A**H * X = B.
!&gt;
!&gt; 4. If TRANS = 'C' and m &lt; n:  find the least squares solution of
!&gt;    an overdetermined system, i.e., solve the least squares problem
!&gt;                 minimize || B - A**H * X ||.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution
!&gt; matrix X.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': the linear system involves A;
!&gt;          = 'C': the linear system involves A**H.
!&gt; </pre>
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
!&gt;          columns of the matrices B and X. NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;            if M &gt;= N, A is overwritten by details of its QR
!&gt;                       factorization as returned by CGEQRF;
!&gt;            if M &lt;  N, A is overwritten by details of its LQ
!&gt;                       factorization as returned by CGELQF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the matrix B of right hand side vectors, stored
!&gt;          columnwise; B is M-by-NRHS if TRANS = 'N', or N-by-NRHS
!&gt;          if TRANS = 'C'.
!&gt;          On exit, if INFO = 0, B is overwritten by the solution
!&gt;          vectors, stored columnwise:
!&gt;          if TRANS = 'N' and m &gt;= n, rows 1 to n of B contain the least
!&gt;          squares solution vectors; the residual sum of squares for the
!&gt;          solution in each column is given by the sum of squares of the
!&gt;          modulus of elements N+1 to M in that column;
!&gt;          if TRANS = 'N' and m &lt; n, rows 1 to N of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'C' and m &gt;= n, rows 1 to M of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'C' and m &lt; n, rows 1 to M of B contain the
!&gt;          least squares solution vectors; the residual sum of squares
!&gt;          for the solution in each column is given by the sum of
!&gt;          squares of the modulus of elements M+1 to N in that column.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= MAX(1,M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= max( 1, MN + max( MN, NRHS ) ).
!&gt;          For optimal performance,
!&gt;          LWORK &gt;= max( 1, MN + max( MN, NRHS )*NB ).
!&gt;          where MN = min(M,N) and NB is the optimum block size.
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
!&gt;          &gt; 0:  if INFO =  i, the i-th diagonal element of the
!&gt;                triangular factor of A is exactly zero, so that A does not have
!&gt;                full rank; the least squares solution could not be
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgels (character trans, integer m, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DGELS solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGELS solves overdetermined or underdetermined real linear systems
!&gt; involving an M-by-N matrix A, or its transpose, using a QR or LQ
!&gt; factorization of A.
!&gt;
!&gt; It is assumed that A has full rank, and only a rudimentary protection
!&gt; against rank-deficient matrices is provided. This subroutine only detects
!&gt; exact rank-deficiency, where a diagonal element of the triangular factor
!&gt; of A is exactly zero.
!&gt;
!&gt; It is conceivable for one (or more) of the diagonal elements of the triangular
!&gt; factor of A to be subnormally tiny numbers without this subroutine signalling
!&gt; an error. The solutions computed for such almost-rank-deficient matrices may
!&gt; be less accurate due to a loss of numerical precision.
!&gt;
!&gt; The following options are provided:
!&gt;
!&gt; 1. If TRANS = 'N' and m &gt;= n:  find the least squares solution of
!&gt;    an overdetermined system, i.e., solve the least squares problem
!&gt;                 minimize || B - A*X ||.
!&gt;
!&gt; 2. If TRANS = 'N' and m &lt; n:  find the minimum norm solution of
!&gt;    an underdetermined system A * X = B.
!&gt;
!&gt; 3. If TRANS = 'T' and m &gt;= n:  find the minimum norm solution of
!&gt;    an underdetermined system A**T * X = B.
!&gt;
!&gt; 4. If TRANS = 'T' and m &lt; n:  find the least squares solution of
!&gt;    an overdetermined system, i.e., solve the least squares problem
!&gt;                 minimize || B - A**T * X ||.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution
!&gt; matrix X.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': the linear system involves A;
!&gt;          = 'T': the linear system involves A**T.
!&gt; </pre>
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
!&gt;          columns of the matrices B and X. NRHS &gt;=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;            if M &gt;= N, A is overwritten by details of its QR
!&gt;                       factorization as returned by DGEQRF;
!&gt;            if M &lt;  N, A is overwritten by details of its LQ
!&gt;                       factorization as returned by DGELQF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the matrix B of right hand side vectors, stored
!&gt;          columnwise; B is M-by-NRHS if TRANS = 'N', or N-by-NRHS
!&gt;          if TRANS = 'T'.
!&gt;          On exit, if INFO = 0, B is overwritten by the solution
!&gt;          vectors, stored columnwise:
!&gt;          if TRANS = 'N' and m &gt;= n, rows 1 to n of B contain the least
!&gt;          squares solution vectors; the residual sum of squares for the
!&gt;          solution in each column is given by the sum of squares of
!&gt;          elements N+1 to M in that column;
!&gt;          if TRANS = 'N' and m &lt; n, rows 1 to N of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'T' and m &gt;= n, rows 1 to M of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'T' and m &lt; n, rows 1 to M of B contain the
!&gt;          least squares solution vectors; the residual sum of squares
!&gt;          for the solution in each column is given by the sum of
!&gt;          squares of elements M+1 to N in that column.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= MAX(1,M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= max( 1, MN + max( MN, NRHS ) ).
!&gt;          For optimal performance,
!&gt;          LWORK &gt;= max( 1, MN + max( MN, NRHS )*NB ).
!&gt;          where MN = min(M,N) and NB is the optimum block size.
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
!&gt;          &gt; 0:  if INFO =  i, the i-th diagonal element of the
!&gt;                triangular factor of A is exactly zero, so that A does not have
!&gt;                full rank; the least squares solution could not be
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgels (character trans, integer m, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SGELS solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGELS solves overdetermined or underdetermined real linear systems
!&gt; involving an M-by-N matrix A, or its transpose, using a QR or LQ
!&gt; factorization of A.
!&gt;
!&gt; It is assumed that A has full rank, and only a rudimentary protection
!&gt; against rank-deficient matrices is provided. This subroutine only detects
!&gt; exact rank-deficiency, where a diagonal element of the triangular factor
!&gt; of A is exactly zero.
!&gt;
!&gt; It is conceivable for one (or more) of the diagonal elements of the triangular
!&gt; factor of A to be subnormally tiny numbers without this subroutine signalling
!&gt; an error. The solutions computed for such almost-rank-deficient matrices may
!&gt; be less accurate due to a loss of numerical precision.
!&gt;
!&gt; The following options are provided:
!&gt;
!&gt; 1. If TRANS = 'N' and m &gt;= n:  find the least squares solution of
!&gt;    an overdetermined system, i.e., solve the least squares problem
!&gt;                 minimize || B - A*X ||.
!&gt;
!&gt; 2. If TRANS = 'N' and m &lt; n:  find the minimum norm solution of
!&gt;    an underdetermined system A * X = B.
!&gt;
!&gt; 3. If TRANS = 'T' and m &gt;= n:  find the minimum norm solution of
!&gt;    an underdetermined system A**T * X = B.
!&gt;
!&gt; 4. If TRANS = 'T' and m &lt; n:  find the least squares solution of
!&gt;    an overdetermined system, i.e., solve the least squares problem
!&gt;                 minimize || B - A**T * X ||.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution
!&gt; matrix X.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': the linear system involves A;
!&gt;          = 'T': the linear system involves A**T.
!&gt; </pre>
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
!&gt;          columns of the matrices B and X. NRHS &gt;=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;            if M &gt;= N, A is overwritten by details of its QR
!&gt;                       factorization as returned by SGEQRF;
!&gt;            if M &lt;  N, A is overwritten by details of its LQ
!&gt;                       factorization as returned by SGELQF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the matrix B of right hand side vectors, stored
!&gt;          columnwise; B is M-by-NRHS if TRANS = 'N', or N-by-NRHS
!&gt;          if TRANS = 'T'.
!&gt;          On exit, if INFO = 0, B is overwritten by the solution
!&gt;          vectors, stored columnwise:
!&gt;          if TRANS = 'N' and m &gt;= n, rows 1 to n of B contain the least
!&gt;          squares solution vectors; the residual sum of squares for the
!&gt;          solution in each column is given by the sum of squares of
!&gt;          elements N+1 to M in that column;
!&gt;          if TRANS = 'N' and m &lt; n, rows 1 to N of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'T' and m &gt;= n, rows 1 to M of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'T' and m &lt; n, rows 1 to M of B contain the
!&gt;          least squares solution vectors; the residual sum of squares
!&gt;          for the solution in each column is given by the sum of
!&gt;          squares of elements M+1 to N in that column.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= MAX(1,M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= max( 1, MN + max( MN, NRHS ) ).
!&gt;          For optimal performance,
!&gt;          LWORK &gt;= max( 1, MN + max( MN, NRHS )*NB ).
!&gt;          where MN = min(M,N) and NB is the optimum block size.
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
!&gt;          &gt; 0:  if INFO =  i, the i-th diagonal element of the
!&gt;                triangular factor of A is exactly zero, so that A does not have
!&gt;                full rank; the least squares solution could not be
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgels (character trans, integer m, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> ZGELS solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGELS solves overdetermined or underdetermined complex linear systems
!&gt; involving an M-by-N matrix A, or its conjugate-transpose, using a QR
!&gt; or LQ factorization of A.
!&gt;
!&gt; It is assumed that A has full rank, and only a rudimentary protection
!&gt; against rank-deficient matrices is provided. This subroutine only detects
!&gt; exact rank-deficiency, where a diagonal element of the triangular factor
!&gt; of A is exactly zero.
!&gt;
!&gt; It is conceivable for one (or more) of the diagonal elements of the triangular
!&gt; factor of A to be subnormally tiny numbers without this subroutine signalling
!&gt; an error. The solutions computed for such almost-rank-deficient matrices may
!&gt; be less accurate due to a loss of numerical precision.
!&gt;
!&gt; The following options are provided:
!&gt;
!&gt; 1. If TRANS = 'N' and m &gt;= n:  find the least squares solution of
!&gt;    an overdetermined system, i.e., solve the least squares problem
!&gt;                 minimize || B - A*X ||.
!&gt;
!&gt; 2. If TRANS = 'N' and m &lt; n:  find the minimum norm solution of
!&gt;    an underdetermined system A * X = B.
!&gt;
!&gt; 3. If TRANS = 'C' and m &gt;= n:  find the minimum norm solution of
!&gt;    an underdetermined system A**H * X = B.
!&gt;
!&gt; 4. If TRANS = 'C' and m &lt; n:  find the least squares solution of
!&gt;    an overdetermined system, i.e., solve the least squares problem
!&gt;                 minimize || B - A**H * X ||.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution
!&gt; matrix X.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': the linear system involves A;
!&gt;          = 'C': the linear system involves A**H.
!&gt; </pre>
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
!&gt;          columns of the matrices B and X. NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;            if M &gt;= N, A is overwritten by details of its QR
!&gt;                       factorization as returned by ZGEQRF;
!&gt;            if M &lt;  N, A is overwritten by details of its LQ
!&gt;                       factorization as returned by ZGELQF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the matrix B of right hand side vectors, stored
!&gt;          columnwise; B is M-by-NRHS if TRANS = 'N', or N-by-NRHS
!&gt;          if TRANS = 'C'.
!&gt;          On exit, if INFO = 0, B is overwritten by the solution
!&gt;          vectors, stored columnwise:
!&gt;          if TRANS = 'N' and m &gt;= n, rows 1 to n of B contain the least
!&gt;          squares solution vectors; the residual sum of squares for the
!&gt;          solution in each column is given by the sum of squares of the
!&gt;          modulus of elements N+1 to M in that column;
!&gt;          if TRANS = 'N' and m &lt; n, rows 1 to N of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'C' and m &gt;= n, rows 1 to M of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'C' and m &lt; n, rows 1 to M of B contain the
!&gt;          least squares solution vectors; the residual sum of squares
!&gt;          for the solution in each column is given by the sum of
!&gt;          squares of the modulus of elements M+1 to N in that column.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= MAX(1,M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= max( 1, MN + max( MN, NRHS ) ).
!&gt;          For optimal performance,
!&gt;          LWORK &gt;= max( 1, MN + max( MN, NRHS )*NB ).
!&gt;          where MN = min(M,N) and NB is the optimum block size.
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
!&gt;          &gt; 0:  if INFO =  i, the i-th diagonal element of the
!&gt;                triangular factor of A is exactly zero, so that A does not have
!&gt;                full rank; the least squares solution could not be
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
