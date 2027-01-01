---
title: "lange(3)"
name: "lange"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lange/"
description: "lange – lange: general matrix"
---

<p>lange – lange: general matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function clange (norm, m, n, a, lda, work) CLANGE returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general rectangular matrix. double precision function dlange (norm, m, n, a, lda, work) DLANGE returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general rectangular matrix. real function slange (norm, m, n, a, lda, work) SLANGE returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general rectangular matrix. double precision function zlange (norm, m, n, a, lda, work) ZLANGE returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general rectangular matrix.</p> <h2>Function Documentation</h2> <h3>real function clange (character norm, integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) work)</h3>
<p><b>CLANGE</b> returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLANGE  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>CLANGE</p>
<pre>!&gt;
!&gt;    CLANGE = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in CLANGE as described
!&gt;          above.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.  When M = 0,
!&gt;          CLANGE is set to zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.  When N = 0,
!&gt;          CLANGE is set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The m by n matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(M,1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= M when NORM = 'I'; otherwise, WORK is not
!&gt;          referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function dlange (character norm, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) work)</h3>
<p><b>DLANGE</b> returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLANGE  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; real matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>DLANGE</p>
<pre>!&gt;
!&gt;    DLANGE = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in DLANGE as described
!&gt;          above.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.  When M = 0,
!&gt;          DLANGE is set to zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.  When N = 0,
!&gt;          DLANGE is set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The m by n matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(M,1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= M when NORM = 'I'; otherwise, WORK is not
!&gt;          referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function slange (character norm, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) work)</h3>
<p><b>SLANGE</b> returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLANGE  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; real matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>SLANGE</p>
<pre>!&gt;
!&gt;    SLANGE = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in SLANGE as described
!&gt;          above.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.  When M = 0,
!&gt;          SLANGE is set to zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.  When N = 0,
!&gt;          SLANGE is set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The m by n matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(M,1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= M when NORM = 'I'; otherwise, WORK is not
!&gt;          referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zlange (character norm, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) work)</h3>
<p><b>ZLANGE</b> returns the value of the 1-norm, Frobenius norm, infinity-norm, or the largest absolute value of any element of a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLANGE  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>ZLANGE</p>
<pre>!&gt;
!&gt;    ZLANGE = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in ZLANGE as described
!&gt;          above.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.  When M = 0,
!&gt;          ZLANGE is set to zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.  When N = 0,
!&gt;          ZLANGE is set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The m by n matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(M,1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= M when NORM = 'I'; otherwise, WORK is not
!&gt;          referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
