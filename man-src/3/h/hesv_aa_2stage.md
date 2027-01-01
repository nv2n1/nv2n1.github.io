---
title: "hesv_aa_2stage(3)"
name: "hesv_aa_2stage"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hesv_aa_2stage/"
description: "hesv_aa_2stage – {he,sy}sv_aa_2stage: Aasen, blocked 2-stage"
---

<p>hesv_aa_2stage – {he,sy}sv_aa_2stage: Aasen, blocked 2-stage</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chesv_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, work, lwork, info) CHESV_AA_2STAGE computes the solution to system of linear equations A * X = B for HE matrices subroutine csysv_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, work, lwork, info) CSYSV_AA_2STAGE computes the solution to system of linear equations A * X = B for SY matrices subroutine dsysv_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, work, lwork, info) DSYSV_AA_2STAGE computes the solution to system of linear equations A * X = B for SY matrices subroutine ssysv_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, work, lwork, info) SSYSV_AA_2STAGE computes the solution to system of linear equations A * X = B for SY matrices subroutine zhesv_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, work, lwork, info) ZHESV_AA_2STAGE computes the solution to system of linear equations A * X = B for HE matrices subroutine zsysv_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, work, lwork, info) ZSYSV_AA_2STAGE computes the solution to system of linear equations A * X = B for SY matrices</p> <h2>Function Documentation</h2> <h3>subroutine chesv_aa_2stage (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> CHESV_AA_2STAGE computes the solution to system of linear equations A * X = B for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHESV_AA_2STAGE computes the solution to a complex system of 
!&gt; linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Aasen's 2-stage algorithm is used to factor A as
!&gt;    A = U**H * T * U,  if UPLO = 'U', or
!&gt;    A = L * T * L**H,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is Hermitian and band. The matrix T is
!&gt; then LU-factored with partial pivoting. The factored form of A
!&gt; is then used to solve the system of equations A * X = B.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX array, dimension (MAX(1,LTB)).
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= MAX(1,4*N), internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX workspace of size (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= MAX(1,N), internally used to
!&gt;          select NB such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine csysv_aa_2stage (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> CSYSV_AA_2STAGE computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYSV_AA_2STAGE computes the solution to a complex system of
!&gt; linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Aasen's 2-stage algorithm is used to factor A as
!&gt;    A = U**T * T * U,  if UPLO = 'U', or
!&gt;    A = L * T * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is symmetric and band. The matrix T is
!&gt; then LU-factored with partial pivoting. The factored form of A
!&gt; is then used to solve the system of equations A * X = B.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX array, dimension (LTB)
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= 4*N, internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX workspace of size LWORK
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= N, internally used to select NB
!&gt;          such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsysv_aa_2stage (character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DSYSV_AA_2STAGE computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYSV_AA_2STAGE computes the solution to a real system of
!&gt; linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Aasen's 2-stage algorithm is used to factor A as
!&gt;    A = U**T * T * U,  if UPLO = 'U', or
!&gt;    A = L * T * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is symmetric and band. The matrix T is
!&gt; then LU-factored with partial pivoting. The factored form of A
!&gt; is then used to solve the system of equations A * X = B.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is DOUBLE PRECISION array, dimension (MAX(1,LTB))
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= MAX(1,4*N), internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION workspace of size (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= MAX(1,N), internally used to
!&gt;          select NB such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssysv_aa_2stage (character uplo, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SSYSV_AA_2STAGE computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYSV_AA_2STAGE computes the solution to a real system of
!&gt; linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Aasen's 2-stage algorithm is used to factor A as
!&gt;    A = U**T * T * U,  if UPLO = 'U', or
!&gt;    A = L * T * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is symmetric and band. The matrix T is
!&gt; then LU-factored with partial pivoting. The factored form of A
!&gt; is then used to solve the system of equations A * X = B.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is REAL array, dimension (MAX(1,LTB))
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= MAX(1,4*N), internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL workspace of size (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= MAX(1,N), internally used to
!&gt;          select NB such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhesv_aa_2stage (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> ZHESV_AA_2STAGE computes the solution to system of linear equations A * X = B for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHESV_AA_2STAGE computes the solution to a complex system of 
!&gt; linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Aasen's 2-stage algorithm is used to factor A as
!&gt;    A = U**H * T * U,  if UPLO = 'U', or
!&gt;    A = L * T * L**H,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is Hermitian and band. The matrix T is
!&gt; then LU-factored with partial pivoting. The factored form of A
!&gt; is then used to solve the system of equations A * X = B.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX*16 array, dimension (MAX(1,LTB)).
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= MAX(1,4*N), internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 workspace of size (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= MAX(1,N), internally used to
!&gt;          select NB such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsysv_aa_2stage (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> ZSYSV_AA_2STAGE computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYSV_AA_2STAGE computes the solution to a complex system of
!&gt; linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Aasen's 2-stage algorithm is used to factor A as
!&gt;    A = U**T * T * U,  if UPLO = 'U', or
!&gt;    A = L * T * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is symmetric and band. The matrix T is
!&gt; then LU-factored with partial pivoting. The factored form of A
!&gt; is then used to solve the system of equations A * X = B.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX*16 array, dimension (LTB)
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= 4*N, internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 workspace of size LWORK
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= N, internally used to select NB
!&gt;          such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
