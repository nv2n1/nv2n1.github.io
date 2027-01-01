---
title: "trcon(3)"
name: "trcon"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trcon/"
description: "trcon – trcon: condition number estimate"
---

<p>trcon – trcon: condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrcon (norm, uplo, diag, n, a, lda, rcond, work, rwork, info) CTRCON subroutine dtrcon (norm, uplo, diag, n, a, lda, rcond, work, iwork, info) DTRCON subroutine strcon (norm, uplo, diag, n, a, lda, rcond, work, iwork, info) STRCON subroutine ztrcon (norm, uplo, diag, n, a, lda, rcond, work, rwork, info) ZTRCON</p> <h2>Function Documentation</h2> <h3>subroutine ctrcon (character norm, character uplo, character diag, integer n, complex, dimension( lda, * ) a, integer lda, real rcond, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CTRCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTRCON estimates the reciprocal of the condition number of a
!&gt; triangular matrix A, in either the 1-norm or the infinity-norm.
!&gt;
!&gt; The norm of A is computed and an estimate is obtained for
!&gt; norm(inv(A)), then the reciprocal of the condition number is
!&gt; computed as
!&gt;    RCOND = 1 / ( norm(A) * norm(inv(A)) ).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies whether the 1-norm condition number or the
!&gt;          infinity-norm condition number is required:
!&gt;          = '1' or 'O':  1-norm;
!&gt;          = 'I':         Infinity-norm.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading N-by-N lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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

<p>NAG Ltd.</p> <h3>subroutine dtrcon (character norm, character uplo, character diag, integer n, double precision, dimension( lda, * ) a, integer lda, double precision rcond, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DTRCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTRCON estimates the reciprocal of the condition number of a
!&gt; triangular matrix A, in either the 1-norm or the infinity-norm.
!&gt;
!&gt; The norm of A is computed and an estimate is obtained for
!&gt; norm(inv(A)), then the reciprocal of the condition number is
!&gt; computed as
!&gt;    RCOND = 1 / ( norm(A) * norm(inv(A)) ).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies whether the 1-norm condition number or the
!&gt;          infinity-norm condition number is required:
!&gt;          = '1' or 'O':  1-norm;
!&gt;          = 'I':         Infinity-norm.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading N-by-N lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(norm(A) * norm(inv(A))).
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

<p>NAG Ltd.</p> <h3>subroutine strcon (character norm, character uplo, character diag, integer n, real, dimension( lda, * ) a, integer lda, real rcond, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>STRCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STRCON estimates the reciprocal of the condition number of a
!&gt; triangular matrix A, in either the 1-norm or the infinity-norm.
!&gt;
!&gt; The norm of A is computed and an estimate is obtained for
!&gt; norm(inv(A)), then the reciprocal of the condition number is
!&gt; computed as
!&gt;    RCOND = 1 / ( norm(A) * norm(inv(A)) ).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies whether the 1-norm condition number or the
!&gt;          infinity-norm condition number is required:
!&gt;          = '1' or 'O':  1-norm;
!&gt;          = 'I':         Infinity-norm.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading N-by-N lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(norm(A) * norm(inv(A))).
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

<p>NAG Ltd.</p> <h3>subroutine ztrcon (character norm, character uplo, character diag, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision rcond, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZTRCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTRCON estimates the reciprocal of the condition number of a
!&gt; triangular matrix A, in either the 1-norm or the infinity-norm.
!&gt;
!&gt; The norm of A is computed and an estimate is obtained for
!&gt; norm(inv(A)), then the reciprocal of the condition number is
!&gt; computed as
!&gt;    RCOND = 1 / ( norm(A) * norm(inv(A)) ).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies whether the 1-norm condition number or the
!&gt;          infinity-norm condition number is required:
!&gt;          = '1' or 'O':  1-norm;
!&gt;          = 'I':         Infinity-norm.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading N-by-N lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
