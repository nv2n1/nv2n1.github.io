---
title: "tptrs(3)"
name: "tptrs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tptrs/"
description: "tptrs – tptrs: triangular solve"
---

<p>tptrs – tptrs: triangular solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctptrs (uplo, trans, diag, n, nrhs, ap, b, ldb, info) CTPTRS subroutine dtptrs (uplo, trans, diag, n, nrhs, ap, b, ldb, info) DTPTRS subroutine stptrs (uplo, trans, diag, n, nrhs, ap, b, ldb, info) STPTRS subroutine ztptrs (uplo, trans, diag, n, nrhs, ap, b, ldb, info) ZTPTRS</p> <h2>Function Documentation</h2> <h3>subroutine ctptrs (character uplo, character trans, character diag, integer n, integer nrhs, complex, dimension( * ) ap, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CTPTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B,  A**T * X = B,  or  A**H * X = B,
!&gt;
!&gt; where A is a triangular matrix of order N stored in packed format, and B is an N-by-NRHS matrix.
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
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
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

<p>NAG Ltd.</p> <h3>subroutine dtptrs (character uplo, character trans, character diag, integer n, integer nrhs, double precision, dimension( * ) ap, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>DTPTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B  or  A**T * X = B,
!&gt;
!&gt; where A is a triangular matrix of order N stored in packed format, and B is an N-by-NRHS matrix.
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
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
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

<p>NAG Ltd.</p> <h3>subroutine stptrs (character uplo, character trans, character diag, integer n, integer nrhs, real, dimension( * ) ap, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>STPTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B  or  A**T * X = B,
!&gt;
!&gt; where A is a triangular matrix of order N stored in packed format, and B is an N-by-NRHS matrix.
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
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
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

<p>NAG Ltd.</p> <h3>subroutine ztptrs (character uplo, character trans, character diag, integer n, integer nrhs, complex*16, dimension( * ) ap, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZTPTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B,  A**T * X = B,  or  A**H * X = B,
!&gt;
!&gt; where A is a triangular matrix of order N stored in packed format, and B is an N-by-NRHS matrix.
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
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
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
