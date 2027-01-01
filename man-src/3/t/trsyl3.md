---
title: "trsyl3(3)"
name: "trsyl3"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trsyl3/"
description: "trsyl3 – trsyl3: Sylvester equation, level 3"
---

<p>trsyl3 – trsyl3: Sylvester equation, level 3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrsyl3 (trana, tranb, isgn, m, n, a, lda, b, ldb, c, ldc, scale, swork, ldswork, info) CTRSYL3 subroutine dtrsyl3 (trana, tranb, isgn, m, n, a, lda, b, ldb, c, ldc, scale, iwork, liwork, swork, ldswork, info) DTRSYL3 subroutine strsyl3 (trana, tranb, isgn, m, n, a, lda, b, ldb, c, ldc, scale, iwork, liwork, swork, ldswork, info) STRSYL3 subroutine ztrsyl3 (trana, tranb, isgn, m, n, a, lda, b, ldb, c, ldc, scale, swork, ldswork, info) ZTRSYL3</p> <h2>Function Documentation</h2> <h3>subroutine ctrsyl3 (character trana, character tranb, integer isgn, integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldc, * ) c, integer ldc, real scale, real, dimension( ldswork, * ) swork, integer ldswork, integer info)</h3>
<p><b>CTRSYL3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  CTRSYL3 solves the complex Sylvester matrix equation:
!&gt;
!&gt;     op(A)*X + X*op(B) = scale*C or
!&gt;     op(A)*X - X*op(B) = scale*C,
!&gt;
!&gt;  where op(A) = A or A**H, and  A and B are both upper triangular. A is
!&gt;  M-by-M and B is N-by-N; the right hand side C and the solution X are
!&gt;  M-by-N; and scale is an output scale factor, set &lt;= 1 to avoid
!&gt;  overflow in X.
!&gt;
!&gt;  This is the block version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANA</i></p>
<pre>!&gt;          TRANA is CHARACTER*1
!&gt;          Specifies the option op(A):
!&gt;          = 'N': op(A) = A    (No transpose)
!&gt;          = 'C': op(A) = A**H (Conjugate transpose)
!&gt; </pre>
<p><i>TRANB</i></p>

<pre>!&gt;          TRANB is CHARACTER*1
!&gt;          Specifies the option op(B):
!&gt;          = 'N': op(B) = B    (No transpose)
!&gt;          = 'C': op(B) = B**H (Conjugate transpose)
!&gt; </pre>
<p><i>ISGN</i></p>

<pre>!&gt;          ISGN is INTEGER
!&gt;          Specifies the sign in the equation:
!&gt;          = +1: solve op(A)*X + X*op(B) = scale*C
!&gt;          = -1: solve op(A)*X - X*op(B) = scale*C
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The order of the matrix A, and the number of rows in the
!&gt;          matrices X and C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix B, and the number of columns in the
!&gt;          matrices X and C. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,M)
!&gt;          The upper triangular matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          The upper triangular matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC,N)
!&gt;          On entry, the M-by-N right hand side matrix C.
!&gt;          On exit, C is overwritten by the solution matrix X.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M)
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          The scale factor, scale, set &lt;= 1 to avoid overflow in X.
!&gt; </pre>
<p><i>SWORK</i></p>

<pre>!&gt;          SWORK is REAL array, dimension (MAX(2, ROWS), MAX(1,COLS)).
!&gt;          On exit, if INFO = 0, SWORK(1) returns the optimal value ROWS
!&gt;          and SWORK(2) returns the optimal COLS.
!&gt; </pre>
<p><i>LDSWORK</i></p>

<pre>!&gt;          LDSWORK is INTEGER
!&gt;          LDSWORK &gt;= MAX(2,ROWS), where ROWS = ((M + NB - 1) / NB + 1)
!&gt;          and NB is the optimal block size.
!&gt;
!&gt;          If LDSWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal dimensions of the SWORK matrix,
!&gt;          returns these values as the first and second entry of the SWORK
!&gt;          matrix, and no error message related LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1: A and B have common or very close eigenvalues; perturbed
!&gt;               values were used to solve the equation (but the matrices
!&gt;               A and B are unchanged).
!&gt; </pre> <h3>subroutine dtrsyl3 (character trana, character tranb, integer isgn, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldc, * ) c, integer ldc, double precision scale, integer, dimension( * ) iwork, integer liwork, double precision, dimension( ldswork, * ) swork, integer ldswork, integer info)</h3>
<p><b>DTRSYL3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  DTRSYL3 solves the real Sylvester matrix equation:
!&gt;
!&gt;     op(A)*X + X*op(B) = scale*C or
!&gt;     op(A)*X - X*op(B) = scale*C,
!&gt;
!&gt;  where op(A) = A or A**T, and  A and B are both upper quasi-
!&gt;  triangular. A is M-by-M and B is N-by-N; the right hand side C and
!&gt;  the solution X are M-by-N; and scale is an output scale factor, set
!&gt;  &lt;= 1 to avoid overflow in X.
!&gt;
!&gt;  A and B must be in Schur canonical form (as returned by DHSEQR), that
!&gt;  is, block upper triangular with 1-by-1 and 2-by-2 diagonal blocks;
!&gt;  each 2-by-2 diagonal block has its diagonal elements equal and its
!&gt;  off-diagonal elements of opposite sign.
!&gt;
!&gt;  This is the block version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANA</i></p>
<pre>!&gt;          TRANA is CHARACTER*1
!&gt;          Specifies the option op(A):
!&gt;          = 'N': op(A) = A    (No transpose)
!&gt;          = 'T': op(A) = A**T (Transpose)
!&gt;          = 'C': op(A) = A**H (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>TRANB</i></p>

<pre>!&gt;          TRANB is CHARACTER*1
!&gt;          Specifies the option op(B):
!&gt;          = 'N': op(B) = B    (No transpose)
!&gt;          = 'T': op(B) = B**T (Transpose)
!&gt;          = 'C': op(B) = B**H (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>ISGN</i></p>

<pre>!&gt;          ISGN is INTEGER
!&gt;          Specifies the sign in the equation:
!&gt;          = +1: solve op(A)*X + X*op(B) = scale*C
!&gt;          = -1: solve op(A)*X - X*op(B) = scale*C
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The order of the matrix A, and the number of rows in the
!&gt;          matrices X and C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix B, and the number of columns in the
!&gt;          matrices X and C. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,M)
!&gt;          The upper quasi-triangular matrix A, in Schur canonical form.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          The upper quasi-triangular matrix B, in Schur canonical form.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC,N)
!&gt;          On entry, the M-by-N right hand side matrix C.
!&gt;          On exit, C is overwritten by the solution matrix X.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M)
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          The scale factor, scale, set &lt;= 1 to avoid overflow in X.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          IWORK is INTEGER
!&gt;          The dimension of the array IWORK. LIWORK &gt;=  ((M + NB - 1) / NB + 1)
!&gt;          + ((N + NB - 1) / NB + 1), where NB is the optimal block size.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal dimension of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>SWORK</i></p>

<pre>!&gt;          SWORK is DOUBLE PRECISION array, dimension (MAX(2, ROWS),
!&gt;          MAX(1,COLS)).
!&gt;          On exit, if INFO = 0, SWORK(1) returns the optimal value ROWS
!&gt;          and SWORK(2) returns the optimal COLS.
!&gt; </pre>
<p><i>LDSWORK</i></p>

<pre>!&gt;          LDSWORK is INTEGER
!&gt;          LDSWORK &gt;= MAX(2,ROWS), where ROWS = ((M + NB - 1) / NB + 1)
!&gt;          and NB is the optimal block size.
!&gt;
!&gt;          If LDSWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal dimensions of the SWORK matrix,
!&gt;          returns these values as the first and second entry of the SWORK
!&gt;          matrix, and no error message related LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1: A and B have common or very close eigenvalues; perturbed
!&gt;               values were used to solve the equation (but the matrices
!&gt;               A and B are unchanged).
!&gt; </pre> <h3>subroutine strsyl3 (character trana, character tranb, integer isgn, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldc, * ) c, integer ldc, real scale, integer, dimension( * ) iwork, integer liwork, real, dimension( ldswork, * ) swork, integer ldswork, integer info)</h3>
<p><b>STRSYL3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  STRSYL3 solves the real Sylvester matrix equation:
!&gt;
!&gt;     op(A)*X + X*op(B) = scale*C or
!&gt;     op(A)*X - X*op(B) = scale*C,
!&gt;
!&gt;  where op(A) = A or A**T, and  A and B are both upper quasi-
!&gt;  triangular. A is M-by-M and B is N-by-N; the right hand side C and
!&gt;  the solution X are M-by-N; and scale is an output scale factor, set
!&gt;  &lt;= 1 to avoid overflow in X.
!&gt;
!&gt;  A and B must be in Schur canonical form (as returned by SHSEQR), that
!&gt;  is, block upper triangular with 1-by-1 and 2-by-2 diagonal blocks;
!&gt;  each 2-by-2 diagonal block has its diagonal elements equal and its
!&gt;  off-diagonal elements of opposite sign.
!&gt;
!&gt;  This is the block version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANA</i></p>
<pre>!&gt;          TRANA is CHARACTER*1
!&gt;          Specifies the option op(A):
!&gt;          = 'N': op(A) = A    (No transpose)
!&gt;          = 'T': op(A) = A**T (Transpose)
!&gt;          = 'C': op(A) = A**H (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>TRANB</i></p>

<pre>!&gt;          TRANB is CHARACTER*1
!&gt;          Specifies the option op(B):
!&gt;          = 'N': op(B) = B    (No transpose)
!&gt;          = 'T': op(B) = B**T (Transpose)
!&gt;          = 'C': op(B) = B**H (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>ISGN</i></p>

<pre>!&gt;          ISGN is INTEGER
!&gt;          Specifies the sign in the equation:
!&gt;          = +1: solve op(A)*X + X*op(B) = scale*C
!&gt;          = -1: solve op(A)*X - X*op(B) = scale*C
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The order of the matrix A, and the number of rows in the
!&gt;          matrices X and C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix B, and the number of columns in the
!&gt;          matrices X and C. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,M)
!&gt;          The upper quasi-triangular matrix A, in Schur canonical form.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          The upper quasi-triangular matrix B, in Schur canonical form.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC,N)
!&gt;          On entry, the M-by-N right hand side matrix C.
!&gt;          On exit, C is overwritten by the solution matrix X.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M)
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          The scale factor, scale, set &lt;= 1 to avoid overflow in X.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          IWORK is INTEGER
!&gt;          The dimension of the array IWORK. LIWORK &gt;=  ((M + NB - 1) / NB + 1)
!&gt;          + ((N + NB - 1) / NB + 1), where NB is the optimal block size.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal dimension of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>SWORK</i></p>

<pre>!&gt;          SWORK is REAL array, dimension (MAX(2, ROWS),
!&gt;          MAX(1,COLS)).
!&gt;          On exit, if INFO = 0, SWORK(1) returns the optimal value ROWS
!&gt;          and SWORK(2) returns the optimal COLS.
!&gt; </pre>
<p><i>LDSWORK</i></p>

<pre>!&gt;          LDSWORK is INTEGER
!&gt;          LDSWORK &gt;= MAX(2,ROWS), where ROWS = ((M + NB - 1) / NB + 1)
!&gt;          and NB is the optimal block size.
!&gt;
!&gt;          If LDSWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal dimensions of the SWORK matrix,
!&gt;          returns these values as the first and second entry of the SWORK
!&gt;          matrix, and no error message related LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1: A and B have common or very close eigenvalues; perturbed
!&gt;               values were used to solve the equation (but the matrices
!&gt;               A and B are unchanged).
!&gt; </pre> <h3>subroutine ztrsyl3 (character trana, character tranb, integer isgn, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldc, * ) c, integer ldc, double precision scale, double precision, dimension( ldswork, * ) swork, integer ldswork, integer info)</h3>
<p><b>ZTRSYL3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  ZTRSYL3 solves the complex Sylvester matrix equation:
!&gt;
!&gt;     op(A)*X + X*op(B) = scale*C or
!&gt;     op(A)*X - X*op(B) = scale*C,
!&gt;
!&gt;  where op(A) = A or A**H, and  A and B are both upper triangular. A is
!&gt;  M-by-M and B is N-by-N; the right hand side C and the solution X are
!&gt;  M-by-N; and scale is an output scale factor, set &lt;= 1 to avoid
!&gt;  overflow in X.
!&gt;
!&gt;  This is the block version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANA</i></p>
<pre>!&gt;          TRANA is CHARACTER*1
!&gt;          Specifies the option op(A):
!&gt;          = 'N': op(A) = A    (No transpose)
!&gt;          = 'C': op(A) = A**H (Conjugate transpose)
!&gt; </pre>
<p><i>TRANB</i></p>

<pre>!&gt;          TRANB is CHARACTER*1
!&gt;          Specifies the option op(B):
!&gt;          = 'N': op(B) = B    (No transpose)
!&gt;          = 'C': op(B) = B**H (Conjugate transpose)
!&gt; </pre>
<p><i>ISGN</i></p>

<pre>!&gt;          ISGN is INTEGER
!&gt;          Specifies the sign in the equation:
!&gt;          = +1: solve op(A)*X + X*op(B) = scale*C
!&gt;          = -1: solve op(A)*X - X*op(B) = scale*C
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The order of the matrix A, and the number of rows in the
!&gt;          matrices X and C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix B, and the number of columns in the
!&gt;          matrices X and C. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,M)
!&gt;          The upper triangular matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          The upper triangular matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC,N)
!&gt;          On entry, the M-by-N right hand side matrix C.
!&gt;          On exit, C is overwritten by the solution matrix X.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M)
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          The scale factor, scale, set &lt;= 1 to avoid overflow in X.
!&gt; </pre>
<p><i>SWORK</i></p>

<pre>!&gt;          SWORK is DOUBLE PRECISION array, dimension (MAX(2, ROWS),
!&gt;          MAX(1,COLS)).
!&gt;          On exit, if INFO = 0, SWORK(1) returns the optimal value ROWS
!&gt;          and SWORK(2) returns the optimal COLS.
!&gt; </pre>
<p><i>LDSWORK</i></p>

<pre>!&gt;          LDSWORK is INTEGER
!&gt;          LDSWORK &gt;= MAX(2,ROWS), where ROWS = ((M + NB - 1) / NB + 1)
!&gt;          and NB is the optimal block size.
!&gt;
!&gt;          If LDSWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal dimensions of the SWORK matrix,
!&gt;          returns these values as the first and second entry of the SWORK
!&gt;          matrix, and no error message related LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1: A and B have common or very close eigenvalues; perturbed
!&gt;               values were used to solve the equation (but the matrices
!&gt;               A and B are unchanged).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
