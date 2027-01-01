---
title: "trtrs(3)"
name: "trtrs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trtrs/"
description: "trtrs – trtrs: triangular solve"
---

<p>trtrs – trtrs: triangular solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrtrs (uplo, trans, diag, n, nrhs, a, lda, b, ldb, info) CTRTRS subroutine dtrtrs (uplo, trans, diag, n, nrhs, a, lda, b, ldb, info) DTRTRS subroutine strtrs (uplo, trans, diag, n, nrhs, a, lda, b, ldb, info) STRTRS subroutine ztrtrs (uplo, trans, diag, n, nrhs, a, lda, b, ldb, info) ZTRTRS</p> <h2>Function Documentation</h2> <h3>subroutine ctrtrs (character uplo, character trans, character diag, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CTRTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTRTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B,  A**T * X = B,  or  A**H * X = B,
!&gt;
!&gt; where A is a triangular matrix of order N, and B is an N-by-NRHS matrix.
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
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element of A is exactly zero,
!&gt;               indicating that the matrix is singular and the solutions
!&gt;               X have not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dtrtrs (character uplo, character trans, character diag, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>DTRTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTRTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B  or  A**T * X = B,
!&gt;
!&gt; where A is a triangular matrix of order N, and B is an N-by-NRHS matrix.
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
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element of A is exactly zero,
!&gt;               indicating that the matrix is singular and the solutions
!&gt;               X have not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine strtrs (character uplo, character trans, character diag, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>STRTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STRTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B  or  A**T * X = B,
!&gt;
!&gt; where A is a triangular matrix of order N, and B is an N-by-NRHS matrix.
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
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element of A is exactly zero,
!&gt;               indicating that the matrix is singular and the solutions
!&gt;               X have not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ztrtrs (character uplo, character trans, character diag, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZTRTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTRTRS solves a triangular system of the form
!&gt;
!&gt;    A * X = B,  A**T * X = B,  or  A**H * X = B,
!&gt;
!&gt; where A is a triangular matrix of order N, and B is an N-by-NRHS matrix.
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
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element of A is exactly zero,
!&gt;               indicating that the matrix is singular and the solutions
!&gt;               X have not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
