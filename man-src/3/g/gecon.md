---
title: "gecon(3)"
name: "gecon"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gecon/"
description: "gecon – gecon: condition number estimate"
---

<p>gecon – gecon: condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgecon (norm, n, a, lda, anorm, rcond, work, rwork, info) CGECON subroutine dgecon (norm, n, a, lda, anorm, rcond, work, iwork, info) DGECON subroutine sgecon (norm, n, a, lda, anorm, rcond, work, iwork, info) SGECON subroutine zgecon (norm, n, a, lda, anorm, rcond, work, rwork, info) ZGECON</p> <h2>Function Documentation</h2> <h3>subroutine cgecon (character norm, integer n, complex, dimension( lda, * ) a, integer lda, real anorm, real rcond, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CGECON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGECON estimates the reciprocal of the condition number of a general
!&gt; complex matrix A, in either the 1-norm or the infinity-norm, using
!&gt; the LU factorization computed by CGETRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as
!&gt;    RCOND = 1 / ( norm(A) * norm(inv(A)) ).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies whether the 1-norm condition number or the
!&gt;          infinity-norm condition number is required:
!&gt;          = '1' or 'O':  1-norm;
!&gt;          = 'I':         Infinity-norm.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The factors L and U from the factorization A = P*L*U
!&gt;          as computed by CGETRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          If NORM = '1' or 'O', the 1-norm of the original matrix A.
!&gt;          If NORM = 'I', the infinity-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(norm(A) * norm(inv(A))).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;                NaNs are illegal values for ANORM, and they propagate to
!&gt;                the output parameter RCOND.
!&gt;                Infinity is illegal for ANORM, and it propagates to the output
!&gt;                parameter RCOND as 0.
!&gt;          = 1:  if RCOND = NaN, or
!&gt;                   RCOND = Inf, or
!&gt;                   the computed norm of the inverse of A is 0.
!&gt;                In the latter, RCOND = 0 is returned.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgecon (character norm, integer n, double precision, dimension( lda, * ) a, integer lda, double precision anorm, double precision rcond, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DGECON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGECON estimates the reciprocal of the condition number of a general
!&gt; real matrix A, in either the 1-norm or the infinity-norm, using
!&gt; the LU factorization computed by DGETRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as
!&gt;    RCOND = 1 / ( norm(A) * norm(inv(A)) ).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies whether the 1-norm condition number or the
!&gt;          infinity-norm condition number is required:
!&gt;          = '1' or 'O':  1-norm;
!&gt;          = 'I':         Infinity-norm.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The factors L and U from the factorization A = P*L*U
!&gt;          as computed by DGETRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          If NORM = '1' or 'O', the 1-norm of the original matrix A.
!&gt;          If NORM = 'I', the infinity-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(norm(A) * norm(inv(A))).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (4*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;                NaNs are illegal values for ANORM, and they propagate to
!&gt;                the output parameter RCOND.
!&gt;                Infinity is illegal for ANORM, and it propagates to the output
!&gt;                parameter RCOND as 0.
!&gt;          = 1:  if RCOND = NaN, or
!&gt;                   RCOND = Inf, or
!&gt;                   the computed norm of the inverse of A is 0.
!&gt;                In the latter, RCOND = 0 is returned.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgecon (character norm, integer n, real, dimension( lda, * ) a, integer lda, real anorm, real rcond, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SGECON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGECON estimates the reciprocal of the condition number of a general
!&gt; real matrix A, in either the 1-norm or the infinity-norm, using
!&gt; the LU factorization computed by SGETRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as
!&gt;    RCOND = 1 / ( norm(A) * norm(inv(A)) ).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies whether the 1-norm condition number or the
!&gt;          infinity-norm condition number is required:
!&gt;          = '1' or 'O':  1-norm;
!&gt;          = 'I':         Infinity-norm.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The factors L and U from the factorization A = P*L*U
!&gt;          as computed by SGETRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          If NORM = '1' or 'O', the 1-norm of the original matrix A.
!&gt;          If NORM = 'I', the infinity-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(norm(A) * norm(inv(A))).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (4*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;                NaNs are illegal values for ANORM, and they propagate to
!&gt;                the output parameter RCOND.
!&gt;                Infinity is illegal for ANORM, and it propagates to the output
!&gt;                parameter RCOND as 0.
!&gt;          = 1:  if RCOND = NaN, or
!&gt;                   RCOND = Inf, or
!&gt;                   the computed norm of the inverse of A is 0.
!&gt;                In the latter, RCOND = 0 is returned.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgecon (character norm, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision anorm, double precision rcond, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZGECON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGECON estimates the reciprocal of the condition number of a general
!&gt; complex matrix A, in either the 1-norm or the infinity-norm, using
!&gt; the LU factorization computed by ZGETRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as
!&gt;    RCOND = 1 / ( norm(A) * norm(inv(A)) ).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies whether the 1-norm condition number or the
!&gt;          infinity-norm condition number is required:
!&gt;          = '1' or 'O':  1-norm;
!&gt;          = 'I':         Infinity-norm.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The factors L and U from the factorization A = P*L*U
!&gt;          as computed by ZGETRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          If NORM = '1' or 'O', the 1-norm of the original matrix A.
!&gt;          If NORM = 'I', the infinity-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(norm(A) * norm(inv(A))).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;                NaNs are illegal values for ANORM, and they propagate to
!&gt;                the output parameter RCOND.
!&gt;                Infinity is illegal for ANORM, and it propagates to the output
!&gt;                parameter RCOND as 0.
!&gt;          = 1:  if RCOND = NaN, or
!&gt;                   RCOND = Inf, or
!&gt;                   the computed norm of the inverse of A is 0.
!&gt;                In the latter, RCOND = 0 is returned.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
