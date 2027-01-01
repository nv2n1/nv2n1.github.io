---
title: "lagtm(3)"
name: "lagtm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lagtm/"
description: "lagtm – lagtm: tridiagonal matrix-matrix multiply"
---

<p>lagtm – lagtm: tridiagonal matrix-matrix multiply</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clagtm (trans, n, nrhs, alpha, dl, d, du, x, ldx, beta, b, ldb) CLAGTM performs a matrix-matrix product of the form C = αAB+βC, where A is a tridiagonal matrix, B and C are rectangular matrices, and α and β are scalars, which may be 0, 1, or -1. subroutine dlagtm (trans, n, nrhs, alpha, dl, d, du, x, ldx, beta, b, ldb) DLAGTM performs a matrix-matrix product of the form C = αAB+βC, where A is a tridiagonal matrix, B and C are rectangular matrices, and α and β are scalars, which may be 0, 1, or -1. subroutine slagtm (trans, n, nrhs, alpha, dl, d, du, x, ldx, beta, b, ldb) SLAGTM performs a matrix-matrix product of the form C = αAB+βC, where A is a tridiagonal matrix, B and C are rectangular matrices, and α and β are scalars, which may be 0, 1, or -1. subroutine zlagtm (trans, n, nrhs, alpha, dl, d, du, x, ldx, beta, b, ldb) ZLAGTM performs a matrix-matrix product of the form C = αAB+βC, where A is a tridiagonal matrix, B and C are rectangular matrices, and α and β are scalars, which may be 0, 1, or -1.</p> <h2>Function Documentation</h2> <h3>subroutine clagtm (character trans, integer n, integer nrhs, real alpha, complex, dimension( * ) dl, complex, dimension( * ) d, complex, dimension( * ) du, complex, dimension( ldx, * ) x, integer ldx, real beta, complex, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>CLAGTM</b> performs a matrix-matrix product of the form C = αAB+βC, where A is a tridiagonal matrix, B and C are rectangular matrices, and α and β are scalars, which may be 0, 1, or -1.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAGTM performs a matrix-matrix product of the form
!&gt;
!&gt;    B := alpha * A * X + beta * B
!&gt;
!&gt; where A is a tridiagonal matrix of order N, B and X are N by NRHS
!&gt; matrices, and alpha and beta are real scalars, each of which may be
!&gt; 0., 1., or -1.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  No transpose, B := alpha * A * X + beta * B
!&gt;          = 'T':  Transpose,    B := alpha * A**T * X + beta * B
!&gt;          = 'C':  Conjugate transpose, B := alpha * A**H * X + beta * B
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices X and B.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;          The scalar alpha.  ALPHA must be 0., 1., or -1.; otherwise,
!&gt;          it is assumed to be 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) sub-diagonal elements of T.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (N)
!&gt;          The diagonal elements of T.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) super-diagonal elements of T.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;          The N by NRHS matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(N,1).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL
!&gt;          The scalar beta.  BETA must be 0., 1., or -1.; otherwise,
!&gt;          it is assumed to be 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the N by NRHS matrix B.
!&gt;          On exit, B is overwritten by the matrix expression
!&gt;          B := alpha * A * X + beta * B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(N,1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlagtm (character trans, integer n, integer nrhs, double precision alpha, double precision, dimension( * ) dl, double precision, dimension( * ) d, double precision, dimension( * ) du, double precision, dimension( ldx, * ) x, integer ldx, double precision beta, double precision, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>DLAGTM</b> performs a matrix-matrix product of the form C = αAB+βC, where A is a tridiagonal matrix, B and C are rectangular matrices, and α and β are scalars, which may be 0, 1, or -1.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAGTM performs a matrix-matrix product of the form
!&gt;
!&gt;    B := alpha * A * X + beta * B
!&gt;
!&gt; where A is a tridiagonal matrix of order N, B and X are N by NRHS
!&gt; matrices, and alpha and beta are real scalars, each of which may be
!&gt; 0., 1., or -1.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  No transpose, B := alpha * A * X + beta * B
!&gt;          = 'T':  Transpose,    B := alpha * A'* X + beta * B
!&gt;          = 'C':  Conjugate transpose = Transpose
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices X and B.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION
!&gt;          The scalar alpha.  ALPHA must be 0., 1., or -1.; otherwise,
!&gt;          it is assumed to be 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) sub-diagonal elements of T.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of T.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) super-diagonal elements of T.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NRHS)
!&gt;          The N by NRHS matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(N,1).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION
!&gt;          The scalar beta.  BETA must be 0., 1., or -1.; otherwise,
!&gt;          it is assumed to be 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the N by NRHS matrix B.
!&gt;          On exit, B is overwritten by the matrix expression
!&gt;          B := alpha * A * X + beta * B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(N,1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slagtm (character trans, integer n, integer nrhs, real alpha, real, dimension( * ) dl, real, dimension( * ) d, real, dimension( * ) du, real, dimension( ldx, * ) x, integer ldx, real beta, real, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>SLAGTM</b> performs a matrix-matrix product of the form C = αAB+βC, where A is a tridiagonal matrix, B and C are rectangular matrices, and α and β are scalars, which may be 0, 1, or -1.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAGTM performs a matrix-matrix product of the form
!&gt;
!&gt;    B := alpha * A * X + beta * B
!&gt;
!&gt; where A is a tridiagonal matrix of order N, B and X are N by NRHS
!&gt; matrices, and alpha and beta are real scalars, each of which may be
!&gt; 0., 1., or -1.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  No transpose, B := alpha * A * X + beta * B
!&gt;          = 'T':  Transpose,    B := alpha * A'* X + beta * B
!&gt;          = 'C':  Conjugate transpose = Transpose
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices X and B.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;          The scalar alpha.  ALPHA must be 0., 1., or -1.; otherwise,
!&gt;          it is assumed to be 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is REAL array, dimension (N-1)
!&gt;          The (n-1) sub-diagonal elements of T.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of T.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is REAL array, dimension (N-1)
!&gt;          The (n-1) super-diagonal elements of T.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NRHS)
!&gt;          The N by NRHS matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(N,1).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL
!&gt;          The scalar beta.  BETA must be 0., 1., or -1.; otherwise,
!&gt;          it is assumed to be 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the N by NRHS matrix B.
!&gt;          On exit, B is overwritten by the matrix expression
!&gt;          B := alpha * A * X + beta * B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(N,1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlagtm (character trans, integer n, integer nrhs, double precision alpha, complex*16, dimension( * ) dl, complex*16, dimension( * ) d, complex*16, dimension( * ) du, complex*16, dimension( ldx, * ) x, integer ldx, double precision beta, complex*16, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>ZLAGTM</b> performs a matrix-matrix product of the form C = αAB+βC, where A is a tridiagonal matrix, B and C are rectangular matrices, and α and β are scalars, which may be 0, 1, or -1.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAGTM performs a matrix-matrix product of the form
!&gt;
!&gt;    B := alpha * A * X + beta * B
!&gt;
!&gt; where A is a tridiagonal matrix of order N, B and X are N by NRHS
!&gt; matrices, and alpha and beta are real scalars, each of which may be
!&gt; 0., 1., or -1.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  No transpose, B := alpha * A * X + beta * B
!&gt;          = 'T':  Transpose,    B := alpha * A**T * X + beta * B
!&gt;          = 'C':  Conjugate transpose, B := alpha * A**H * X + beta * B
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices X and B.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION
!&gt;          The scalar alpha.  ALPHA must be 0., 1., or -1.; otherwise,
!&gt;          it is assumed to be 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) sub-diagonal elements of T.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (N)
!&gt;          The diagonal elements of T.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) super-diagonal elements of T.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;          The N by NRHS matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(N,1).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION
!&gt;          The scalar beta.  BETA must be 0., 1., or -1.; otherwise,
!&gt;          it is assumed to be 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the N by NRHS matrix B.
!&gt;          On exit, B is overwritten by the matrix expression
!&gt;          B := alpha * A * X + beta * B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(N,1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
