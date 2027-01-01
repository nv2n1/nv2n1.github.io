---
title: "ptts2(3)"
name: "ptts2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ptts2/"
description: "ptts2 – ptts2: triangular solve using factor, unblocked"
---

<p>ptts2 – ptts2: triangular solve using factor, unblocked</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cptts2 (iuplo, n, nrhs, d, e, b, ldb) CPTTS2 solves a tridiagonal system of the form AX=B using the L D LH factorization computed by spttrf. subroutine dptts2 (n, nrhs, d, e, b, ldb) DPTTS2 solves a tridiagonal system of the form AX=B using the L D LH factorization computed by spttrf. subroutine sptts2 (n, nrhs, d, e, b, ldb) SPTTS2 solves a tridiagonal system of the form AX=B using the L D LH factorization computed by spttrf. subroutine zptts2 (iuplo, n, nrhs, d, e, b, ldb) ZPTTS2 solves a tridiagonal system of the form AX=B using the L D LH factorization computed by spttrf.</p> <h2>Function Documentation</h2> <h3>subroutine cptts2 (integer iuplo, integer n, integer nrhs, real, dimension( * ) d, complex, dimension( * ) e, complex, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>CPTTS2</b> solves a tridiagonal system of the form AX=B using the L D LH factorization computed by spttrf.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPTTS2 solves a tridiagonal system of the form
!&gt;    A * X = B
!&gt; using the factorization A = U**H*D*U or A = L*D*L**H computed by CPTTRF.
!&gt; D is a diagonal matrix specified in the vector D, U (or L) is a unit
!&gt; bidiagonal matrix whose superdiagonal (subdiagonal) is specified in
!&gt; the vector E, and X and B are N by NRHS matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IUPLO</i></p>
<pre>!&gt;          IUPLO is INTEGER
!&gt;          Specifies the form of the factorization and whether the
!&gt;          vector E is the superdiagonal of the upper bidiagonal factor
!&gt;          U or the subdiagonal of the lower bidiagonal factor L.
!&gt;          = 1:  A = U**H *D*U, E is the superdiagonal of U
!&gt;          = 0:  A = L*D*L**H, E is the subdiagonal of L
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the tridiagonal matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from the
!&gt;          factorization A = U**H *D*U or A = L*D*L**H.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N-1)
!&gt;          If IUPLO = 1, the (n-1) superdiagonal elements of the unit
!&gt;          bidiagonal factor U from the factorization A = U**H*D*U.
!&gt;          If IUPLO = 0, the (n-1) subdiagonal elements of the unit
!&gt;          bidiagonal factor L from the factorization A = L*D*L**H.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side vectors B for the system of
!&gt;          linear equations.
!&gt;          On exit, the solution vectors, X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dptts2 (integer n, integer nrhs, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>DPTTS2</b> solves a tridiagonal system of the form AX=B using the L D LH factorization computed by spttrf.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPTTS2 solves a tridiagonal system of the form
!&gt;    A * X = B
!&gt; using the L*D*L**T factorization of A computed by DPTTRF.  D is a
!&gt; diagonal matrix specified in the vector D, L is a unit bidiagonal
!&gt; matrix whose subdiagonal is specified in the vector E, and X and B
!&gt; are N by NRHS matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the tridiagonal matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from the
!&gt;          L*D*L**T factorization of A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the unit bidiagonal factor
!&gt;          L from the L*D*L**T factorization of A.  E can also be regarded
!&gt;          as the superdiagonal of the unit bidiagonal factor U from the
!&gt;          factorization A = U**T*D*U.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side vectors B for the system of
!&gt;          linear equations.
!&gt;          On exit, the solution vectors, X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sptts2 (integer n, integer nrhs, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>SPTTS2</b> solves a tridiagonal system of the form AX=B using the L D LH factorization computed by spttrf.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPTTS2 solves a tridiagonal system of the form
!&gt;    A * X = B
!&gt; using the L*D*L**T factorization of A computed by SPTTRF.  D is a
!&gt; diagonal matrix specified in the vector D, L is a unit bidiagonal
!&gt; matrix whose subdiagonal is specified in the vector E, and X and B
!&gt; are N by NRHS matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the tridiagonal matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from the
!&gt;          L*D*L**T factorization of A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the unit bidiagonal factor
!&gt;          L from the L*D*L**T factorization of A.  E can also be regarded
!&gt;          as the superdiagonal of the unit bidiagonal factor U from the
!&gt;          factorization A = U**T*D*U.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side vectors B for the system of
!&gt;          linear equations.
!&gt;          On exit, the solution vectors, X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zptts2 (integer iuplo, integer n, integer nrhs, double precision, dimension( * ) d, complex*16, dimension( * ) e, complex*16, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>ZPTTS2</b> solves a tridiagonal system of the form AX=B using the L D LH factorization computed by spttrf.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPTTS2 solves a tridiagonal system of the form
!&gt;    A * X = B
!&gt; using the factorization A = U**H *D*U or A = L*D*L**H computed by ZPTTRF.
!&gt; D is a diagonal matrix specified in the vector D, U (or L) is a unit
!&gt; bidiagonal matrix whose superdiagonal (subdiagonal) is specified in
!&gt; the vector E, and X and B are N by NRHS matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IUPLO</i></p>
<pre>!&gt;          IUPLO is INTEGER
!&gt;          Specifies the form of the factorization and whether the
!&gt;          vector E is the superdiagonal of the upper bidiagonal factor
!&gt;          U or the subdiagonal of the lower bidiagonal factor L.
!&gt;          = 1:  A = U**H *D*U, E is the superdiagonal of U
!&gt;          = 0:  A = L*D*L**H, E is the subdiagonal of L
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the tridiagonal matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from the
!&gt;          factorization A = U**H *D*U or A = L*D*L**H.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N-1)
!&gt;          If IUPLO = 1, the (n-1) superdiagonal elements of the unit
!&gt;          bidiagonal factor U from the factorization A = U**H*D*U.
!&gt;          If IUPLO = 0, the (n-1) subdiagonal elements of the unit
!&gt;          bidiagonal factor L from the factorization A = L*D*L**H.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side vectors B for the system of
!&gt;          linear equations.
!&gt;          On exit, the solution vectors, X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
