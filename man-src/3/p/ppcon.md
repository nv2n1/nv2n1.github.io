---
title: "ppcon(3)"
name: "ppcon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppcon/"
description: "ppcon – ppcon: condition number estimate"
---

<p>ppcon – ppcon: condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cppcon (uplo, n, ap, anorm, rcond, work, rwork, info) CPPCON subroutine dppcon (uplo, n, ap, anorm, rcond, work, iwork, info) DPPCON subroutine sppcon (uplo, n, ap, anorm, rcond, work, iwork, info) SPPCON subroutine zppcon (uplo, n, ap, anorm, rcond, work, rwork, info) ZPPCON</p> <h2>Function Documentation</h2> <h3>subroutine cppcon (character uplo, integer n, complex, dimension( * ) ap, real anorm, real rcond, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CPPCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPPCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a complex Hermitian positive definite packed matrix using
!&gt; the Cholesky factorization A = U**H*U or A = L*L**H computed by
!&gt; CPPTRF.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**H*U or A = L*L**H, packed columnwise in a linear
!&gt;          array.  The j-th column of U or L is stored in the array AP
!&gt;          as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = U(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = L(i,j) for j&lt;=i&lt;=n.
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

<p>NAG Ltd.</p> <h3>subroutine dppcon (character uplo, integer n, double precision, dimension( * ) ap, double precision anorm, double precision rcond, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DPPCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPPCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a real symmetric positive definite packed matrix using
!&gt; the Cholesky factorization A = U**T*U or A = L*L**T computed by
!&gt; DPPTRF.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**T*U or A = L*L**T, packed columnwise in a linear
!&gt;          array.  The j-th column of U or L is stored in the array AP
!&gt;          as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = U(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = L(i,j) for j&lt;=i&lt;=n.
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

<p>NAG Ltd.</p> <h3>subroutine sppcon (character uplo, integer n, real, dimension( * ) ap, real anorm, real rcond, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SPPCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPPCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a real symmetric positive definite packed matrix using
!&gt; the Cholesky factorization A = U**T*U or A = L*L**T computed by
!&gt; SPPTRF.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**T*U or A = L*L**T, packed columnwise in a linear
!&gt;          array.  The j-th column of U or L is stored in the array AP
!&gt;          as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = U(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = L(i,j) for j&lt;=i&lt;=n.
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

<p>NAG Ltd.</p> <h3>subroutine zppcon (character uplo, integer n, complex*16, dimension( * ) ap, double precision anorm, double precision rcond, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZPPCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPPCON estimates the reciprocal of the condition number (in the
!&gt; 1-norm) of a complex Hermitian positive definite packed matrix using
!&gt; the Cholesky factorization A = U**H*U or A = L*L**H computed by
!&gt; ZPPTRF.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          A = U**H*U or A = L*L**H, packed columnwise in a linear
!&gt;          array.  The j-th column of U or L is stored in the array AP
!&gt;          as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = U(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = L(i,j) for j&lt;=i&lt;=n.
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
