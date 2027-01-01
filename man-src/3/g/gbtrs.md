---
title: "gbtrs(3)"
name: "gbtrs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gbtrs/"
description: "gbtrs – gbtrs: triangular solve using factor"
---

<p>gbtrs – gbtrs: triangular solve using factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgbtrs (trans, n, kl, ku, nrhs, ab, ldab, ipiv, b, ldb, info) CGBTRS subroutine dgbtrs (trans, n, kl, ku, nrhs, ab, ldab, ipiv, b, ldb, info) DGBTRS subroutine sgbtrs (trans, n, kl, ku, nrhs, ab, ldab, ipiv, b, ldb, info) SGBTRS subroutine zgbtrs (trans, n, kl, ku, nrhs, ab, ldab, ipiv, b, ldb, info) ZGBTRS</p> <h2>Function Documentation</h2> <h3>subroutine cgbtrs (character trans, integer n, integer kl, integer ku, integer nrhs, complex, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CGBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGBTRS solves a system of linear equations
!&gt;    A * X = B,  A**T * X = B,  or  A**H * X = B
!&gt; with a general band matrix A using the LU factorization computed
!&gt; by CGBTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations.
!&gt;          = 'N':  A * X = B     (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Conjugate transpose)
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
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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

<p>NAG Ltd.</p> <h3>subroutine dgbtrs (character trans, integer n, integer kl, integer ku, integer nrhs, double precision, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>DGBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGBTRS solves a system of linear equations
!&gt;    A * X = B  or  A**T * X = B
!&gt; with a general band matrix A using the LU factorization computed
!&gt; by DGBTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations.
!&gt;          = 'N':  A * X = B  (No transpose)
!&gt;          = 'T':  A**T* X = B  (Transpose)
!&gt;          = 'C':  A**T* X = B  (Conjugate transpose = Transpose)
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
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgbtrs (character trans, integer n, integer kl, integer ku, integer nrhs, real, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>SGBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGBTRS solves a system of linear equations
!&gt;    A * X = B  or  A**T * X = B
!&gt; with a general band matrix A using the LU factorization computed
!&gt; by SGBTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations.
!&gt;          = 'N':  A * X = B  (No transpose)
!&gt;          = 'T':  A**T* X = B  (Transpose)
!&gt;          = 'C':  A**T* X = B  (Conjugate transpose = Transpose)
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
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgbtrs (character trans, integer n, integer kl, integer ku, integer nrhs, complex*16, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZGBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGBTRS solves a system of linear equations
!&gt;    A * X = B,  A**T * X = B,  or  A**H * X = B
!&gt; with a general band matrix A using the LU factorization computed
!&gt; by ZGBTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations.
!&gt;          = 'N':  A * X = B     (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Conjugate transpose)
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
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
