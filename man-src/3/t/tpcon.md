---
title: "tpcon(3)"
name: "tpcon"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpcon/"
description: "tpcon – tpcon: condition number estimate"
---

<p>tpcon – tpcon: condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctpcon (norm, uplo, diag, n, ap, rcond, work, rwork, info) CTPCON subroutine dtpcon (norm, uplo, diag, n, ap, rcond, work, iwork, info) DTPCON subroutine stpcon (norm, uplo, diag, n, ap, rcond, work, iwork, info) STPCON subroutine ztpcon (norm, uplo, diag, n, ap, rcond, work, rwork, info) ZTPCON</p> <h2>Function Documentation</h2> <h3>subroutine ctpcon (character norm, character uplo, character diag, integer n, complex, dimension( * ) ap, real rcond, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CTPCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPCON estimates the reciprocal of the condition number of a packed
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          If DIAG = 'U', the diagonal elements of A are not referenced
!&gt;          and are assumed to be 1.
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

<p>NAG Ltd.</p> <h3>subroutine dtpcon (character norm, character uplo, character diag, integer n, double precision, dimension( * ) ap, double precision rcond, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DTPCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPCON estimates the reciprocal of the condition number of a packed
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
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          If DIAG = 'U', the diagonal elements of A are not referenced
!&gt;          and are assumed to be 1.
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

<p>NAG Ltd.</p> <h3>subroutine stpcon (character norm, character uplo, character diag, integer n, real, dimension( * ) ap, real rcond, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>STPCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPCON estimates the reciprocal of the condition number of a packed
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
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          If DIAG = 'U', the diagonal elements of A are not referenced
!&gt;          and are assumed to be 1.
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

<p>NAG Ltd.</p> <h3>subroutine ztpcon (character norm, character uplo, character diag, integer n, complex*16, dimension( * ) ap, double precision rcond, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZTPCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPCON estimates the reciprocal of the condition number of a packed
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          If DIAG = 'U', the diagonal elements of A are not referenced
!&gt;          and are assumed to be 1.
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
