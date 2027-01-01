---
title: "gtcon(3)"
name: "gtcon"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gtcon/"
description: "gtcon – gtcon: condition number estimate"
---

<p>gtcon – gtcon: condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgtcon (norm, n, dl, d, du, du2, ipiv, anorm, rcond, work, info) CGTCON subroutine dgtcon (norm, n, dl, d, du, du2, ipiv, anorm, rcond, work, iwork, info) DGTCON subroutine sgtcon (norm, n, dl, d, du, du2, ipiv, anorm, rcond, work, iwork, info) SGTCON subroutine zgtcon (norm, n, dl, d, du, du2, ipiv, anorm, rcond, work, info) ZGTCON</p> <h2>Function Documentation</h2> <h3>subroutine cgtcon (character norm, integer n, complex, dimension( * ) dl, complex, dimension( * ) d, complex, dimension( * ) du, complex, dimension( * ) du2, integer, dimension( * ) ipiv, real anorm, real rcond, complex, dimension( * ) work, integer info)</h3>
<p><b>CGTCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGTCON estimates the reciprocal of the condition number of a complex
!&gt; tridiagonal matrix A using the LU factorization as computed by
!&gt; CGTTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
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
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) multipliers that define the matrix L from the
!&gt;          LU factorization of A as computed by CGTTRF.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (N)
!&gt;          The n diagonal elements of the upper triangular matrix U from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) elements of the first superdiagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is COMPLEX array, dimension (N-2)
!&gt;          The (n-2) elements of the second superdiagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          If NORM = '1' or 'O', the 1-norm of the original matrix A.
!&gt;          If NORM = 'I', the infinity-norm of the original matrix A.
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

<p>NAG Ltd.</p> <h3>subroutine dgtcon (character norm, integer n, double precision, dimension( * ) dl, double precision, dimension( * ) d, double precision, dimension( * ) du, double precision, dimension( * ) du2, integer, dimension( * ) ipiv, double precision anorm, double precision rcond, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DGTCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGTCON estimates the reciprocal of the condition number of a real
!&gt; tridiagonal matrix A using the LU factorization as computed by
!&gt; DGTTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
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
<p><i>DL</i></p>

<pre>!&gt;          DL is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) multipliers that define the matrix L from the
!&gt;          LU factorization of A as computed by DGTTRF.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the upper triangular matrix U from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) elements of the first superdiagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is DOUBLE PRECISION array, dimension (N-2)
!&gt;          The (n-2) elements of the second superdiagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          If NORM = '1' or 'O', the 1-norm of the original matrix A.
!&gt;          If NORM = 'I', the infinity-norm of the original matrix A.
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

<p>NAG Ltd.</p> <h3>subroutine sgtcon (character norm, integer n, real, dimension( * ) dl, real, dimension( * ) d, real, dimension( * ) du, real, dimension( * ) du2, integer, dimension( * ) ipiv, real anorm, real rcond, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SGTCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGTCON estimates the reciprocal of the condition number of a real
!&gt; tridiagonal matrix A using the LU factorization as computed by
!&gt; SGTTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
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
<p><i>DL</i></p>

<pre>!&gt;          DL is REAL array, dimension (N-1)
!&gt;          The (n-1) multipliers that define the matrix L from the
!&gt;          LU factorization of A as computed by SGTTRF.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the upper triangular matrix U from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is REAL array, dimension (N-1)
!&gt;          The (n-1) elements of the first superdiagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is REAL array, dimension (N-2)
!&gt;          The (n-2) elements of the second superdiagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is REAL
!&gt;          If NORM = '1' or 'O', the 1-norm of the original matrix A.
!&gt;          If NORM = 'I', the infinity-norm of the original matrix A.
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

<p>NAG Ltd.</p> <h3>subroutine zgtcon (character norm, integer n, complex*16, dimension( * ) dl, complex*16, dimension( * ) d, complex*16, dimension( * ) du, complex*16, dimension( * ) du2, integer, dimension( * ) ipiv, double precision anorm, double precision rcond, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZGTCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGTCON estimates the reciprocal of the condition number of a complex
!&gt; tridiagonal matrix A using the LU factorization as computed by
!&gt; ZGTTRF.
!&gt;
!&gt; An estimate is obtained for norm(inv(A)), and the reciprocal of the
!&gt; condition number is computed as RCOND = 1 / (ANORM * norm(inv(A))).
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
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) multipliers that define the matrix L from the
!&gt;          LU factorization of A as computed by ZGTTRF.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (N)
!&gt;          The n diagonal elements of the upper triangular matrix U from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) elements of the first superdiagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is COMPLEX*16 array, dimension (N-2)
!&gt;          The (n-2) elements of the second superdiagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>ANORM</i></p>

<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          If NORM = '1' or 'O', the 1-norm of the original matrix A.
!&gt;          If NORM = 'I', the infinity-norm of the original matrix A.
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
