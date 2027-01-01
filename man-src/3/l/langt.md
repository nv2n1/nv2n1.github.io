---
title: "langt(3)"
name: "langt"
section: "3"
letter: "l"
url: "/docs/linux/man/3-langt/"
description: "langt – langt: general matrix, tridiagonal"
---

<p>langt – langt: general matrix, tridiagonal</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function clangt (norm, n, dl, d, du) CLANGT returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general tridiagonal matrix. double precision function dlangt (norm, n, dl, d, du) DLANGT returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general tridiagonal matrix. real function slangt (norm, n, dl, d, du) SLANGT returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general tridiagonal matrix. double precision function zlangt (norm, n, dl, d, du) ZLANGT returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general tridiagonal matrix.</p> <h2>Function Documentation</h2> <h3>real function clangt (character norm, integer n, complex, dimension( * ) dl, complex, dimension( * ) d, complex, dimension( * ) du)</h3>
<p><b>CLANGT</b> returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general tridiagonal matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLANGT  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex tridiagonal matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>CLANGT</p>
<pre>!&gt;
!&gt;    CLANGT = ( max(abs(A(i,j))), NORM = 'M' or 'm'
!&gt;             (
!&gt;             ( norm1(A),         NORM = '1', 'O' or 'o'
!&gt;             (
!&gt;             ( normI(A),         NORM = 'I' or 'i'
!&gt;             (
!&gt;             ( normF(A),         NORM = 'F', 'f', 'E' or 'e'
!&gt;
!&gt; where  norm1  denotes the  one norm of a matrix (maximum column sum),
!&gt; normI  denotes the  infinity norm  of a matrix  (maximum row sum) and
!&gt; normF  denotes the  Frobenius norm of a matrix (square root of sum of
!&gt; squares).  Note that  max(abs(A(i,j)))  is not a consistent matrix norm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies the value to be returned in CLANGT as described
!&gt;          above.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, CLANGT is
!&gt;          set to zero.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) sub-diagonal elements of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (N)
!&gt;          The diagonal elements of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) super-diagonal elements of A.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function dlangt (character norm, integer n, double precision, dimension( * ) dl, double precision, dimension( * ) d, double precision, dimension( * ) du)</h3>
<p><b>DLANGT</b> returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general tridiagonal matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLANGT  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; real tridiagonal matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>DLANGT</p>
<pre>!&gt;
!&gt;    DLANGT = ( max(abs(A(i,j))), NORM = 'M' or 'm'
!&gt;             (
!&gt;             ( norm1(A),         NORM = '1', 'O' or 'o'
!&gt;             (
!&gt;             ( normI(A),         NORM = 'I' or 'i'
!&gt;             (
!&gt;             ( normF(A),         NORM = 'F', 'f', 'E' or 'e'
!&gt;
!&gt; where  norm1  denotes the  one norm of a matrix (maximum column sum),
!&gt; normI  denotes the  infinity norm  of a matrix  (maximum row sum) and
!&gt; normF  denotes the  Frobenius norm of a matrix (square root of sum of
!&gt; squares).  Note that  max(abs(A(i,j)))  is not a consistent matrix norm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies the value to be returned in DLANGT as described
!&gt;          above.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, DLANGT is
!&gt;          set to zero.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) sub-diagonal elements of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) super-diagonal elements of A.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function slangt (character norm, integer n, real, dimension( * ) dl, real, dimension( * ) d, real, dimension( * ) du)</h3>
<p><b>SLANGT</b> returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general tridiagonal matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLANGT  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; real tridiagonal matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>SLANGT</p>
<pre>!&gt;
!&gt;    SLANGT = ( max(abs(A(i,j))), NORM = 'M' or 'm'
!&gt;             (
!&gt;             ( norm1(A),         NORM = '1', 'O' or 'o'
!&gt;             (
!&gt;             ( normI(A),         NORM = 'I' or 'i'
!&gt;             (
!&gt;             ( normF(A),         NORM = 'F', 'f', 'E' or 'e'
!&gt;
!&gt; where  norm1  denotes the  one norm of a matrix (maximum column sum),
!&gt; normI  denotes the  infinity norm  of a matrix  (maximum row sum) and
!&gt; normF  denotes the  Frobenius norm of a matrix (square root of sum of
!&gt; squares).  Note that  max(abs(A(i,j)))  is not a consistent matrix norm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies the value to be returned in SLANGT as described
!&gt;          above.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, SLANGT is
!&gt;          set to zero.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is REAL array, dimension (N-1)
!&gt;          The (n-1) sub-diagonal elements of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is REAL array, dimension (N-1)
!&gt;          The (n-1) super-diagonal elements of A.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zlangt (character norm, integer n, complex*16, dimension( * ) dl, complex*16, dimension( * ) d, complex*16, dimension( * ) du)</h3>
<p><b>ZLANGT</b> returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general tridiagonal matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLANGT  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex tridiagonal matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>ZLANGT</p>
<pre>!&gt;
!&gt;    ZLANGT = ( max(abs(A(i,j))), NORM = 'M' or 'm'
!&gt;             (
!&gt;             ( norm1(A),         NORM = '1', 'O' or 'o'
!&gt;             (
!&gt;             ( normI(A),         NORM = 'I' or 'i'
!&gt;             (
!&gt;             ( normF(A),         NORM = 'F', 'f', 'E' or 'e'
!&gt;
!&gt; where  norm1  denotes the  one norm of a matrix (maximum column sum),
!&gt; normI  denotes the  infinity norm  of a matrix  (maximum row sum) and
!&gt; normF  denotes the  Frobenius norm of a matrix (square root of sum of
!&gt; squares).  Note that  max(abs(A(i,j)))  is not a consistent matrix norm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NORM</i></p>
<pre>!&gt;          NORM is CHARACTER*1
!&gt;          Specifies the value to be returned in ZLANGT as described
!&gt;          above.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, ZLANGT is
!&gt;          set to zero.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) sub-diagonal elements of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (N)
!&gt;          The diagonal elements of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) super-diagonal elements of A.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
