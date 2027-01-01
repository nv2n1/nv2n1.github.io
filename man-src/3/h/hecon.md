---
title: "hecon(3)"
name: "hecon"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hecon/"
description: "hecon – {he,sy}con: condition number estimate"
---

<p>hecon – {he,sy}con: condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine checon (uplo, n, a, lda, ipiv, anorm, rcond, work, info) CHECON subroutine csycon (uplo, n, a, lda, ipiv, anorm, rcond, work, info) CSYCON subroutine dsycon (uplo, n, a, lda, ipiv, anorm, rcond, work, iwork, info) DSYCON subroutine ssycon (uplo, n, a, lda, ipiv, anorm, rcond, work, iwork, info) SSYCON subroutine zhecon (uplo, n, a, lda, ipiv, anorm, rcond, work, info) ZHECON subroutine zsycon (uplo, n, a, lda, ipiv, anorm, rcond, work, info) ZSYCON</p> <h2>Function Documentation</h2> <h3>subroutine checon (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real anorm, real rcond, complex, dimension( * ) work, integer info)</h3>
<p><b>CHECON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHECON estimates the reciprocal of the condition number of a complex
!&gt; Hermitian matrix A using the factorization A = U*D*U**H or
!&gt; A = L*D*L**H computed by CHETRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**H;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**H.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The block diagonal matrix D and the multipliers used to
!&gt;          obtain the factor U or L as computed by CHETRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CHETRF.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          The 1-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is an
!&gt;          estimate of the 1-norm of inv(A) computed in this routine.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine csycon (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real anorm, real rcond, complex, dimension( * ) work, integer info)</h3>
<p><b>CSYCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a complex symmetric matrix A using the factorization
!&gt; A = U*D*U**T or A = L*D*L**T computed by CSYTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The block diagonal matrix D and the multipliers used to
!&gt;          obtain the factor U or L as computed by CSYTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CSYTRF.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          The 1-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is an
!&gt;          estimate of the 1-norm of inv(A) computed in this routine.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsycon (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision anorm, double precision rcond, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DSYCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a real symmetric matrix A using the factorization
!&gt; A = U*D*U**T or A = L*D*L**T computed by DSYTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The block diagonal matrix D and the multipliers used to
!&gt;          obtain the factor U or L as computed by DSYTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by DSYTRF.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          The 1-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is an
!&gt;          estimate of the 1-norm of inv(A) computed in this routine.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssycon (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real anorm, real rcond, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SSYCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a real symmetric matrix A using the factorization
!&gt; A = U*D*U**T or A = L*D*L**T computed by SSYTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The block diagonal matrix D and the multipliers used to
!&gt;          obtain the factor U or L as computed by SSYTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by SSYTRF.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          The 1-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is an
!&gt;          estimate of the 1-norm of inv(A) computed in this routine.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhecon (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision anorm, double precision rcond, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZHECON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHECON estimates the reciprocal of the condition number of a complex
!&gt; Hermitian matrix A using the factorization A = U*D*U**H or
!&gt; A = L*D*L**H computed by ZHETRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**H;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**H.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The block diagonal matrix D and the multipliers used to
!&gt;          obtain the factor U or L as computed by ZHETRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZHETRF.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          The 1-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is an
!&gt;          estimate of the 1-norm of inv(A) computed in this routine.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsycon (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision anorm, double precision rcond, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZSYCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a complex symmetric matrix A using the factorization
!&gt; A = U*D*U**T or A = L*D*L**T computed by ZSYTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The block diagonal matrix D and the multipliers used to
!&gt;          obtain the factor U or L as computed by ZSYTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZSYTRF.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          The 1-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is an
!&gt;          estimate of the 1-norm of inv(A) computed in this routine.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N)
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
