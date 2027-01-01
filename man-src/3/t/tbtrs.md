---
title: "tbtrs(3)"
name: "tbtrs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tbtrs/"
description: "tbtrs – tbtrs: triangular solve"
---

<p>tbtrs – tbtrs: triangular solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctbtrs (uplo, trans, diag, n, kd, nrhs, ab, ldab, b, ldb, info) CTBTRS subroutine dtbtrs (uplo, trans, diag, n, kd, nrhs, ab, ldab, b, ldb, info) DTBTRS subroutine stbtrs (uplo, trans, diag, n, kd, nrhs, ab, ldab, b, ldb, info) STBTRS subroutine ztbtrs (uplo, trans, diag, n, kd, nrhs, ab, ldab, b, ldb, info) ZTBTRS</p> <h2>Function Documentation</h2> <h3>subroutine ctbtrs (character uplo, character trans, character diag, integer n, integer kd, integer nrhs, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CTBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTBTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B,  A**T * X = B,  or  A**H * X = B,
!&gt;
!&gt; where A is a triangular band matrix of order N, and B is an N-by-NRHS matrix.
!&gt;
!&gt; This subroutine verifies that A is nonsingular, but callers should note that only exact
!&gt; singularity is detected. It is conceivable for one or more diagonal elements of A to be
!&gt; subnormally tiny numbers without this subroutine signalling an error.
!&gt;
!&gt; If a possible loss of numerical precision due to near-singular matrices is a concern, the
!&gt; caller should verify that A is nonsingular within some tolerance before calling this subroutine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations:
!&gt;          = 'N':  A * X = B     (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Conjugate transpose)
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
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals or subdiagonals of the
!&gt;          triangular band matrix A.  KD &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          The upper or lower triangular band matrix A, stored in the
!&gt;          first kd+1 rows of AB.  The j-th column of A is stored
!&gt;          in the j-th column of the array AB as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          If DIAG = 'U', the diagonal elements of A are not referenced
!&gt;          and are assumed to be 1.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, if INFO = 0, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element of A is exactly zero,
!&gt;                indicating that the matrix is singular and the
!&gt;                solutions X have not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dtbtrs (character uplo, character trans, character diag, integer n, integer kd, integer nrhs, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>DTBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTBTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B  or  A**T * X = B,
!&gt;
!&gt; where A is a triangular band matrix of order N, and B is an N-by-NRHS matrix.
!&gt;
!&gt; This subroutine verifies that A is nonsingular, but callers should note that only exact
!&gt; singularity is detected. It is conceivable for one or more diagonal elements of A to be
!&gt; subnormally tiny numbers without this subroutine signalling an error.
!&gt;
!&gt; If a possible loss of numerical precision due to near-singular matrices is a concern, the
!&gt; caller should verify that A is nonsingular within some tolerance before calling this subroutine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form the system of equations:
!&gt;          = 'N':  A * X = B  (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Conjugate transpose = Transpose)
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
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals or subdiagonals of the
!&gt;          triangular band matrix A.  KD &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          The upper or lower triangular band matrix A, stored in the
!&gt;          first kd+1 rows of AB.  The j-th column of A is stored
!&gt;          in the j-th column of the array AB as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          If DIAG = 'U', the diagonal elements of A are not referenced
!&gt;          and are assumed to be 1.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, if INFO = 0, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element of A is exactly zero,
!&gt;                indicating that the matrix is singular and the
!&gt;                solutions X have not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine stbtrs (character uplo, character trans, character diag, integer n, integer kd, integer nrhs, real, dimension( ldab, * ) ab, integer ldab, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>STBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STBTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B  or  A**T * X = B,
!&gt;
!&gt; where A is a triangular band matrix of order N, and B is an N-by-NRHS matrix.
!&gt;
!&gt; This subroutine verifies that A is nonsingular, but callers should note that only exact
!&gt; singularity is detected. It is conceivable for one or more diagonal elements of A to be
!&gt; subnormally tiny numbers without this subroutine signalling an error.
!&gt;
!&gt; If a possible loss of numerical precision due to near-singular matrices is a concern, the
!&gt; caller should verify that A is nonsingular within some tolerance before calling this subroutine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form the system of equations:
!&gt;          = 'N':  A * X = B  (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Conjugate transpose = Transpose)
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
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals or subdiagonals of the
!&gt;          triangular band matrix A.  KD &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          The upper or lower triangular band matrix A, stored in the
!&gt;          first kd+1 rows of AB.  The j-th column of A is stored
!&gt;          in the j-th column of the array AB as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          If DIAG = 'U', the diagonal elements of A are not referenced
!&gt;          and are assumed to be 1.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, if INFO = 0, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element of A is exactly zero,
!&gt;                indicating that the matrix is singular and the
!&gt;                solutions X have not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ztbtrs (character uplo, character trans, character diag, integer n, integer kd, integer nrhs, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZTBTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTBTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B,  A**T * X = B,  or  A**H * X = B,
!&gt;
!&gt; where A is a triangular band matrix of order N, and B is an N-by-NRHS matrix.
!&gt;
!&gt; This subroutine verifies that A is nonsingular, but callers should note that only exact
!&gt; singularity is detected. It is conceivable for one or more diagonal elements of A to be
!&gt; subnormally tiny numbers without this subroutine signalling an error.
!&gt;
!&gt; If a possible loss of numerical precision due to near-singular matrices is a concern, the
!&gt; caller should verify that A is nonsingular within some tolerance before calling this subroutine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations:
!&gt;          = 'N':  A * X = B     (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Conjugate transpose)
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
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals or subdiagonals of the
!&gt;          triangular band matrix A.  KD &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          The upper or lower triangular band matrix A, stored in the
!&gt;          first kd+1 rows of AB.  The j-th column of A is stored
!&gt;          in the j-th column of the array AB as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          If DIAG = 'U', the diagonal elements of A are not referenced
!&gt;          and are assumed to be 1.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, if INFO = 0, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element of A is exactly zero,
!&gt;                indicating that the matrix is singular and the
!&gt;                solutions X have not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
