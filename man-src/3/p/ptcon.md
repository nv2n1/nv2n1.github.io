---
title: "ptcon(3)"
name: "ptcon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ptcon/"
description: "ptcon – ptcon: condition number estimate"
---

<p>ptcon – ptcon: condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cptcon (n, d, e, anorm, rcond, rwork, info) CPTCON subroutine dptcon (n, d, e, anorm, rcond, work, info) DPTCON subroutine sptcon (n, d, e, anorm, rcond, work, info) SPTCON subroutine zptcon (n, d, e, anorm, rcond, rwork, info) ZPTCON</p> <h2>Function Documentation</h2> <h3>subroutine cptcon (integer n, real, dimension( * ) d, complex, dimension( * ) e, real anorm, real rcond, real, dimension( * ) rwork, integer info)</h3>
<p><b>CPTCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPTCON computes the reciprocal of the condition number (in the
!&gt; 1-norm) of a complex Hermitian positive definite tridiagonal matrix
!&gt; using the factorization A = L*D*L**H or A = U**H*D*U computed by
!&gt; CPTTRF.
!&gt;
!&gt; Norm(inv(A)) is computed by a direct method, and the reciprocal of
!&gt; the condition number is computed as
!&gt;                  RCOND = 1 / (ANORM * norm(inv(A))).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from the
!&gt;          factorization of A, as computed by CPTTRF.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the unit bidiagonal factor
!&gt;          U or L from the factorization of A, as computed by CPTTRF.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          The 1-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is the
!&gt;          1-norm of inv(A) computed in this routine.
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The method used is described in Nicholas J. Higham, , SIAM J. Sci. Stat. Comput., Vol. 7, No. 1, January 1986.
!&gt; </pre> <h3>subroutine dptcon (integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision anorm, double precision rcond, double precision, dimension( * ) work, integer info)</h3>
<p><b>DPTCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPTCON computes the reciprocal of the condition number (in the
!&gt; 1-norm) of a real symmetric positive definite tridiagonal matrix
!&gt; using the factorization A = L*D*L**T or A = U**T*D*U computed by
!&gt; DPTTRF.
!&gt;
!&gt; Norm(inv(A)) is computed by a direct method, and the reciprocal of
!&gt; the condition number is computed as
!&gt;              RCOND = 1 / (ANORM * norm(inv(A))).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from the
!&gt;          factorization of A, as computed by DPTTRF.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the unit bidiagonal factor
!&gt;          U or L from the factorization of A,  as computed by DPTTRF.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          The 1-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is the
!&gt;          1-norm of inv(A) computed in this routine.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The method used is described in Nicholas J. Higham, , SIAM J. Sci. Stat. Comput., Vol. 7, No. 1, January 1986.
!&gt; </pre> <h3>subroutine sptcon (integer n, real, dimension( * ) d, real, dimension( * ) e, real anorm, real rcond, real, dimension( * ) work, integer info)</h3>
<p><b>SPTCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPTCON computes the reciprocal of the condition number (in the
!&gt; 1-norm) of a real symmetric positive definite tridiagonal matrix
!&gt; using the factorization A = L*D*L**T or A = U**T*D*U computed by
!&gt; SPTTRF.
!&gt;
!&gt; Norm(inv(A)) is computed by a direct method, and the reciprocal of
!&gt; the condition number is computed as
!&gt;              RCOND = 1 / (ANORM * norm(inv(A))).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from the
!&gt;          factorization of A, as computed by SPTTRF.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the unit bidiagonal factor
!&gt;          U or L from the factorization of A,  as computed by SPTTRF.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          The 1-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is the
!&gt;          1-norm of inv(A) computed in this routine.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The method used is described in Nicholas J. Higham, , SIAM J. Sci. Stat. Comput., Vol. 7, No. 1, January 1986.
!&gt; </pre> <h3>subroutine zptcon (integer n, double precision, dimension( * ) d, complex*16, dimension( * ) e, double precision anorm, double precision rcond, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZPTCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPTCON computes the reciprocal of the condition number (in the
!&gt; 1-norm) of a complex Hermitian positive definite tridiagonal matrix
!&gt; using the factorization A = L*D*L**H or A = U**H*D*U computed by
!&gt; ZPTTRF.
!&gt;
!&gt; Norm(inv(A)) is computed by a direct method, and the reciprocal of
!&gt; the condition number is computed as
!&gt;                  RCOND = 1 / (ANORM * norm(inv(A))).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from the
!&gt;          factorization of A, as computed by ZPTTRF.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the unit bidiagonal factor
!&gt;          U or L from the factorization of A, as computed by ZPTTRF.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          The 1-norm of the original matrix A.
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The reciprocal of the condition number of the matrix A,
!&gt;          computed as RCOND = 1/(ANORM * AINVNM), where AINVNM is the
!&gt;          1-norm of inv(A) computed in this routine.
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The method used is described in Nicholas J. Higham, , SIAM J. Sci. Stat. Comput., Vol. 7, No. 1, January 1986.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
