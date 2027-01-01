---
title: "trsyl(3)"
name: "trsyl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trsyl/"
description: "trsyl – trsyl: Sylvester equation"
---

<p>trsyl – trsyl: Sylvester equation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrsyl (trana, tranb, isgn, m, n, a, lda, b, ldb, c, ldc, scale, info) CTRSYL subroutine dtrsyl (trana, tranb, isgn, m, n, a, lda, b, ldb, c, ldc, scale, info) DTRSYL subroutine strsyl (trana, tranb, isgn, m, n, a, lda, b, ldb, c, ldc, scale, info) STRSYL subroutine ztrsyl (trana, tranb, isgn, m, n, a, lda, b, ldb, c, ldc, scale, info) ZTRSYL</p> <h2>Function Documentation</h2> <h3>subroutine ctrsyl (character trana, character tranb, integer isgn, integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldc, * ) c, integer ldc, real scale, integer info)</h3>
<p><b>CTRSYL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTRSYL solves the complex Sylvester matrix equation:
!&gt;
!&gt;    op(A)*X + X*op(B) = scale*C or
!&gt;    op(A)*X - X*op(B) = scale*C,
!&gt;
!&gt; where op(A) = A or A**H, and A and B are both upper triangular. A is
!&gt; M-by-M and B is N-by-N; the right hand side C and the solution X are
!&gt; M-by-N; and scale is an output scale factor, set &lt;= 1 to avoid
!&gt; overflow in X.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1: A and B have common or very close eigenvalues; perturbed
!&gt;               values were used to solve the equation (but the matrices
!&gt;               A and B are unchanged).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dtrsyl (character trana, character tranb, integer isgn, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldc, * ) c, integer ldc, double precision scale, integer info)</h3>
<p><b>DTRSYL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTRSYL solves the real Sylvester matrix equation:
!&gt;
!&gt;    op(A)*X + X*op(B) = scale*C or
!&gt;    op(A)*X - X*op(B) = scale*C,
!&gt;
!&gt; where op(A) = A or A**T, and  A and B are both upper quasi-
!&gt; triangular. A is M-by-M and B is N-by-N; the right hand side C and
!&gt; the solution X are M-by-N; and scale is an output scale factor, set
!&gt; &lt;= 1 to avoid overflow in X.
!&gt;
!&gt; A and B must be in Schur canonical form (as returned by DHSEQR), that
!&gt; is, block upper triangular with 1-by-1 and 2-by-2 diagonal blocks;
!&gt; each 2-by-2 diagonal block has its diagonal elements equal and its
!&gt; off-diagonal elements of opposite sign.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1: A and B have common or very close eigenvalues; perturbed
!&gt;               values were used to solve the equation (but the matrices
!&gt;               A and B are unchanged).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine strsyl (character trana, character tranb, integer isgn, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldc, * ) c, integer ldc, real scale, integer info)</h3>
<p><b>STRSYL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STRSYL solves the real Sylvester matrix equation:
!&gt;
!&gt;    op(A)*X + X*op(B) = scale*C or
!&gt;    op(A)*X - X*op(B) = scale*C,
!&gt;
!&gt; where op(A) = A or A**T, and  A and B are both upper quasi-
!&gt; triangular. A is M-by-M and B is N-by-N; the right hand side C and
!&gt; the solution X are M-by-N; and scale is an output scale factor, set
!&gt; &lt;= 1 to avoid overflow in X.
!&gt;
!&gt; A and B must be in Schur canonical form (as returned by SHSEQR), that
!&gt; is, block upper triangular with 1-by-1 and 2-by-2 diagonal blocks;
!&gt; each 2-by-2 diagonal block has its diagonal elements equal and its
!&gt; off-diagonal elements of opposite sign.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1: A and B have common or very close eigenvalues; perturbed
!&gt;               values were used to solve the equation (but the matrices
!&gt;               A and B are unchanged).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ztrsyl (character trana, character tranb, integer isgn, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldc, * ) c, integer ldc, double precision scale, integer info)</h3>
<p><b>ZTRSYL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTRSYL solves the complex Sylvester matrix equation:
!&gt;
!&gt;    op(A)*X + X*op(B) = scale*C or
!&gt;    op(A)*X - X*op(B) = scale*C,
!&gt;
!&gt; where op(A) = A or A**H, and A and B are both upper triangular. A is
!&gt; M-by-M and B is N-by-N; the right hand side C and the solution X are
!&gt; M-by-N; and scale is an output scale factor, set &lt;= 1 to avoid
!&gt; overflow in X.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1: A and B have common or very close eigenvalues; perturbed
!&gt;               values were used to solve the equation (but the matrices
!&gt;               A and B are unchanged).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
