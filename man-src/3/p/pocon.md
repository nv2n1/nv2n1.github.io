---
title: "pocon(3)"
name: "pocon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pocon/"
description: "pocon – pocon: condition number estimate"
---

<p>pocon – pocon: condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpocon (uplo, n, a, lda, anorm, rcond, work, rwork, info) CPOCON subroutine dpocon (uplo, n, a, lda, anorm, rcond, work, iwork, info) DPOCON subroutine spocon (uplo, n, a, lda, anorm, rcond, work, iwork, info) SPOCON subroutine zpocon (uplo, n, a, lda, anorm, rcond, work, rwork, info) ZPOCON</p> <h2>Function Documentation</h2> <h3>subroutine cpocon (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real anorm, real rcond, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CPOCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPOCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a complex Hermitian positive definite matrix using the
!&gt; Cholesky factorization A = U**H*U or A = L*L**H computed by CPOTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**H*U or A = L*L**H, as computed by CPOTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          The 1-norm (or infinity-norm) of the Hermitian matrix A.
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
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dpocon (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision anorm, double precision rcond, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DPOCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPOCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a real symmetric positive definite matrix using the
!&gt; Cholesky factorization A = U**T*U or A = L*L**T computed by DPOTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**T*U or A = L*L**T, as computed by DPOTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          The 1-norm (or infinity-norm) of the symmetric matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is an
!&gt;          estimate of the 1-norm of inv(A) computed in this routine.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (3*N)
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

<p>NAG Ltd.</p> <h3>subroutine spocon (character uplo, integer n, real, dimension( lda, * ) a, integer lda, real anorm, real rcond, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SPOCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPOCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a real symmetric positive definite matrix using the
!&gt; Cholesky factorization A = U**T*U or A = L*L**T computed by SPOTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**T*U or A = L*L**T, as computed by SPOTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          The 1-norm (or infinity-norm) of the symmetric matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is an
!&gt;          estimate of the 1-norm of inv(A) computed in this routine.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (3*N)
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

<p>NAG Ltd.</p> <h3>subroutine zpocon (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision anorm, double precision rcond, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZPOCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPOCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a complex Hermitian positive definite matrix using the
!&gt; Cholesky factorization A = U**H*U or A = L*L**H computed by ZPOTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**H*U or A = L*L**H, as computed by ZPOTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          The 1-norm (or infinity-norm) of the Hermitian matrix A.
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
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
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
