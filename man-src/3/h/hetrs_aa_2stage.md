---
title: "hetrs_aa_2stage(3)"
name: "hetrs_aa_2stage"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetrs_aa_2stage/"
description: "hetrs_aa_2stage – {he,sy}trs_aa_2stage: triangular solve using factor"
---

<p>hetrs_aa_2stage – {he,sy}trs_aa_2stage: triangular solve using factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetrs_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, info) CHETRS_AA_2STAGE subroutine csytrs_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, info) CSYTRS_AA_2STAGE subroutine dsytrs_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, info) DSYTRS_AA_2STAGE subroutine ssytrs_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, info) SSYTRS_AA_2STAGE subroutine zhetrs_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, info) ZHETRS_AA_2STAGE subroutine zsytrs_aa_2stage (uplo, n, nrhs, a, lda, tb, ltb, ipiv, ipiv2, b, ldb, info) ZSYTRS_AA_2STAGE</p> <h2>Function Documentation</h2> <h3>subroutine chetrs_aa_2stage (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CHETRS_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRS_AA_2STAGE solves a system of linear equations A*X = B with a real
!&gt; hermitian matrix A using the factorization A = U**T*T*U or
!&gt; A = L*T*L**T computed by CHETRF_AA_2STAGE.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U**T*T*U;
!&gt;          = 'L':  Lower triangular, form is A = L*T*L**T.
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
!&gt;          Details of factors computed by CHETRF_AA_2STAGE.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX array, dimension (LTB)
!&gt;          Details of factors computed by CHETRF_AA_2STAGE.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= 4*N.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          CHETRF_AA_2STAGE.
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          CHETRF_AA_2STAGE.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine csytrs_aa_2stage (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CSYTRS_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYTRS_AA_2STAGE solves a system of linear equations A*X = B with a complex
!&gt; symmetric matrix A using the factorization A = U**T*T*U or
!&gt; A = L*T*L**T computed by CSYTRF_AA_2STAGE.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U**T*T*U;
!&gt;          = 'L':  Lower triangular, form is A = L*T*L**T.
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
!&gt;          Details of factors computed by CSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX array, dimension (LTB)
!&gt;          Details of factors computed by CSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= 4*N.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          CSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          CSYTRF_AA_2STAGE.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsytrs_aa_2stage (character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>DSYTRS_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRS_AA_2STAGE solves a system of linear equations A*X = B with a real
!&gt; symmetric matrix A using the factorization A = U**T*T*U or
!&gt; A = L*T*L**T computed by DSYTRF_AA_2STAGE.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U**T*T*U;
!&gt;          = 'L':  Lower triangular, form is A = L*T*L**T.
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
!&gt;          Details of factors computed by DSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is DOUBLE PRECISION array, dimension (LTB)
!&gt;          Details of factors computed by DSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= 4*N.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          DSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          DSYTRF_AA_2STAGE.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssytrs_aa_2stage (character uplo, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>SSYTRS_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRS_AA_2STAGE solves a system of linear equations A*X = B with a real
!&gt; symmetric matrix A using the factorization A = U**T*T*U or
!&gt; A = L*T*L**T computed by SSYTRF_AA_2STAGE.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U**T*T*U;
!&gt;          = 'L':  Lower triangular, form is A = L*T*L**T.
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
!&gt;          Details of factors computed by SSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is REAL array, dimension (LTB)
!&gt;          Details of factors computed by SSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= 4*N.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          SSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          SSYTRF_AA_2STAGE.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhetrs_aa_2stage (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZHETRS_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRS_AA_2STAGE solves a system of linear equations A*X = B with a 
!&gt; hermitian matrix A using the factorization A = U**H*T*U or
!&gt; A = L*T*L**H computed by ZHETRF_AA_2STAGE.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U**H*T*U;
!&gt;          = 'L':  Lower triangular, form is A = L*T*L**H.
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
!&gt;          Details of factors computed by ZHETRF_AA_2STAGE.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX*16 array, dimension (LTB)
!&gt;          Details of factors computed by ZHETRF_AA_2STAGE.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= 4*N.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          ZHETRF_AA_2STAGE.
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          ZHETRF_AA_2STAGE.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsytrs_aa_2stage (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZSYTRS_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYTRS_AA_2STAGE solves a system of linear equations A*X = B with a complex
!&gt; symmetric matrix A using the factorization A = U**T*T*U or
!&gt; A = L*T*L**T computed by ZSYTRF_AA_2STAGE.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U**T*T*U;
!&gt;          = 'L':  Lower triangular, form is A = L*T*L**T.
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
!&gt;          Details of factors computed by ZSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX*16 array, dimension (LTB)
!&gt;          Details of factors computed by ZSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= 4*N.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          ZSYTRF_AA_2STAGE.
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          Details of the interchanges as computed by
!&gt;          ZSYTRF_AA_2STAGE.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
