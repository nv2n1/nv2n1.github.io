---
title: "gbcon(3)"
name: "gbcon"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gbcon/"
description: "gbcon – gbcon: condition number estimate"
---

<p>gbcon – gbcon: condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgbcon (norm, n, kl, ku, ab, ldab, ipiv, anorm, rcond, work, rwork, info) CGBCON subroutine dgbcon (norm, n, kl, ku, ab, ldab, ipiv, anorm, rcond, work, iwork, info) DGBCON subroutine sgbcon (norm, n, kl, ku, ab, ldab, ipiv, anorm, rcond, work, iwork, info) SGBCON subroutine zgbcon (norm, n, kl, ku, ab, ldab, ipiv, anorm, rcond, work, rwork, info) ZGBCON</p> <h2>Function Documentation</h2> <h3>subroutine cgbcon (character norm, integer n, integer kl, integer ku, complex, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, real anorm, real rcond, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CGBCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGBCON estimates the reciprocal of the condition number of a complex
!&gt; general band matrix A, in either the 1-norm or the infinity-norm,
!&gt; using the LU factorization computed by CGBTRF.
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
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          Details of the LU factorization of the band matrix A, as
!&gt;          computed by CGBTRF.  U is stored as an upper triangular band
!&gt;          matrix with KL+KU superdiagonals in rows 1 to KL+KU+1, and
!&gt;          the multipliers used during the factorization are stored in
!&gt;          rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the matrix was
!&gt;          interchanged with row IPIV(i).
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

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgbcon (character norm, integer n, integer kl, integer ku, double precision, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, double precision anorm, double precision rcond, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DGBCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGBCON estimates the reciprocal of the condition number of a real
!&gt; general band matrix A, in either the 1-norm or the infinity-norm,
!&gt; using the LU factorization computed by DGBTRF.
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
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          Details of the LU factorization of the band matrix A, as
!&gt;          computed by DGBTRF.  U is stored as an upper triangular band
!&gt;          matrix with KL+KU superdiagonals in rows 1 to KL+KU+1, and
!&gt;          the multipliers used during the factorization are stored in
!&gt;          rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the matrix was
!&gt;          interchanged with row IPIV(i).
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (3*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgbcon (character norm, integer n, integer kl, integer ku, real, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, real anorm, real rcond, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SGBCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGBCON estimates the reciprocal of the condition number of a real
!&gt; general band matrix A, in either the 1-norm or the infinity-norm,
!&gt; using the LU factorization computed by SGBTRF.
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
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          Details of the LU factorization of the band matrix A, as
!&gt;          computed by SGBTRF.  U is stored as an upper triangular band
!&gt;          matrix with KL+KU superdiagonals in rows 1 to KL+KU+1, and
!&gt;          the multipliers used during the factorization are stored in
!&gt;          rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the matrix was
!&gt;          interchanged with row IPIV(i).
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

<pre>!&gt;          WORK is REAL array, dimension (3*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgbcon (character norm, integer n, integer kl, integer ku, complex*16, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, double precision anorm, double precision rcond, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZGBCON</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGBCON estimates the reciprocal of the condition number of a complex
!&gt; general band matrix A, in either the 1-norm or the infinity-norm,
!&gt; using the LU factorization computed by ZGBTRF.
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
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          Details of the LU factorization of the band matrix A, as
!&gt;          computed by ZGBTRF.  U is stored as an upper triangular band
!&gt;          matrix with KL+KU superdiagonals in rows 1 to KL+KU+1, and
!&gt;          the multipliers used during the factorization are stored in
!&gt;          rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the matrix was
!&gt;          interchanged with row IPIV(i).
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

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
