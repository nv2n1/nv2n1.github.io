---
title: "getsls(3)"
name: "getsls"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getsls/"
description: "getsls – getsls: least squares using tall-skinny QR/LQ"
---

<p>getsls – getsls: least squares using tall-skinny QR/LQ</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgetsls (trans, m, n, nrhs, a, lda, b, ldb, work, lwork, info) CGETSLS subroutine dgetsls (trans, m, n, nrhs, a, lda, b, ldb, work, lwork, info) DGETSLS subroutine sgetsls (trans, m, n, nrhs, a, lda, b, ldb, work, lwork, info) SGETSLS subroutine zgetsls (trans, m, n, nrhs, a, lda, b, ldb, work, lwork, info) ZGETSLS</p> <h2>Function Documentation</h2> <h3>subroutine cgetsls (character trans, integer m, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGETSLS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGETSLS solves overdetermined or underdetermined complex linear systems
!&gt; involving an M-by-N matrix A, using a tall skinny QR or short wide LQ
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
!&gt;    an undetermined system A**T * X = B.
!&gt;
!&gt; 4. If TRANS = 'C' and m &lt; n:  find the least squares solution of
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
!&gt;          columns of the matrices B and X. NRHS &gt;=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;          A is overwritten by details of its QR or LQ
!&gt;          factorization as returned by CGEQR or CGELQ.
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
!&gt;          squares solution vectors.
!&gt;          if TRANS = 'N' and m &lt; n, rows 1 to N of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'C' and m &gt;= n, rows 1 to M of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'C' and m &lt; n, rows 1 to M of B contain the
!&gt;          least squares solution vectors.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= MAX(1,M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) contains optimal (or either minimal
!&gt;          or optimal, if query was assumed) LWORK.
!&gt;          See LWORK for details.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1 or -2, then a workspace query is assumed.
!&gt;          If LWORK = -1, the routine calculates optimal size of WORK for the
!&gt;          optimal performance and returns this value in WORK(1).
!&gt;          If LWORK = -2, the routine calculates minimal size of WORK and 
!&gt;          returns this value in WORK(1).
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

<p>NAG Ltd.</p> <h3>subroutine dgetsls (character trans, integer m, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGETSLS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGETSLS solves overdetermined or underdetermined real linear systems
!&gt; involving an M-by-N matrix A, using a tall skinny QR or short wide LQ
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
!&gt;    an undetermined system A**T * X = B.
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
!&gt;          A is overwritten by details of its QR or LQ
!&gt;          factorization as returned by DGEQR or DGELQ.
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
!&gt;          squares solution vectors.
!&gt;          if TRANS = 'N' and m &lt; n, rows 1 to N of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'T' and m &gt;= n, rows 1 to M of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'T' and m &lt; n, rows 1 to M of B contain the
!&gt;          least squares solution vectors.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= MAX(1,M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) contains optimal (or either minimal
!&gt;          or optimal, if query was assumed) LWORK.
!&gt;          See LWORK for details.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1 or -2, then a workspace query is assumed.
!&gt;          If LWORK = -1, the routine calculates optimal size of WORK for the
!&gt;          optimal performance and returns this value in WORK(1).
!&gt;          If LWORK = -2, the routine calculates minimal size of WORK and 
!&gt;          returns this value in WORK(1).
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

<p>NAG Ltd.</p> <h3>subroutine sgetsls (character trans, integer m, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGETSLS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGETSLS solves overdetermined or underdetermined real linear systems
!&gt; involving an M-by-N matrix A, using a tall skinny QR or short wide LQ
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
!&gt;    an undetermined system A**T * X = B.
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
!&gt;          A is overwritten by details of its QR or LQ
!&gt;          factorization as returned by SGEQR or SGELQ.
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
!&gt;          squares solution vectors.
!&gt;          if TRANS = 'N' and m &lt; n, rows 1 to N of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'T' and m &gt;= n, rows 1 to M of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'T' and m &lt; n, rows 1 to M of B contain the
!&gt;          least squares solution vectors.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= MAX(1,M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) contains optimal (or either minimal
!&gt;          or optimal, if query was assumed) LWORK.
!&gt;          See LWORK for details.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1 or -2, then a workspace query is assumed.
!&gt;          If LWORK = -1, the routine calculates optimal size of WORK for the
!&gt;          optimal performance and returns this value in WORK(1).
!&gt;          If LWORK = -2, the routine calculates minimal size of WORK and 
!&gt;          returns this value in WORK(1).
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

<p>NAG Ltd.</p> <h3>subroutine zgetsls (character trans, integer m, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGETSLS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGETSLS solves overdetermined or underdetermined complex linear systems
!&gt; involving an M-by-N matrix A, using a tall skinny QR or short wide LQ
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
!&gt;    an undetermined system A**T * X = B.
!&gt;
!&gt; 4. If TRANS = 'C' and m &lt; n:  find the least squares solution of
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
!&gt;          columns of the matrices B and X. NRHS &gt;=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;          A is overwritten by details of its QR or LQ
!&gt;          factorization as returned by ZGEQR or ZGELQ.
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
!&gt;          squares solution vectors.
!&gt;          if TRANS = 'N' and m &lt; n, rows 1 to N of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'C' and m &gt;= n, rows 1 to M of B contain the
!&gt;          minimum norm solution vectors;
!&gt;          if TRANS = 'C' and m &lt; n, rows 1 to M of B contain the
!&gt;          least squares solution vectors.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= MAX(1,M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) contains optimal (or either minimal
!&gt;          or optimal, if query was assumed) LWORK.
!&gt;          See LWORK for details.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1 or -2, then a workspace query is assumed.
!&gt;          If LWORK = -1, the routine calculates optimal size of WORK for the
!&gt;          optimal performance and returns this value in WORK(1).
!&gt;          If LWORK = -2, the routine calculates minimal size of WORK and 
!&gt;          returns this value in WORK(1).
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
