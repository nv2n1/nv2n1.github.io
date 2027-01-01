---
title: "lantr(3)"
name: "lantr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lantr/"
description: "lantr – lantr: triangular matrix"
---

<p>lantr – lantr: triangular matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function clantr (norm, uplo, diag, m, n, a, lda, work) CLANTR returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a trapezoidal or triangular matrix. double precision function dlantr (norm, uplo, diag, m, n, a, lda, work) DLANTR returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a trapezoidal or triangular matrix. real function slantr (norm, uplo, diag, m, n, a, lda, work) SLANTR returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a trapezoidal or triangular matrix. double precision function zlantr (norm, uplo, diag, m, n, a, lda, work) ZLANTR returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a trapezoidal or triangular matrix.</p> <h2>Function Documentation</h2> <h3>real function clantr (character norm, character uplo, character diag, integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) work)</h3>
<p><b>CLANTR</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a trapezoidal or triangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLANTR  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; trapezoidal or triangular matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>CLANTR</p>
<pre>!&gt;
!&gt;    CLANTR = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in CLANTR as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower trapezoidal.
!&gt;          = 'U':  Upper trapezoidal
!&gt;          = 'L':  Lower trapezoidal
!&gt;          Note that A is triangular instead of trapezoidal if M = N.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A has unit diagonal.
!&gt;          = 'N':  Non-unit diagonal
!&gt;          = 'U':  Unit diagonal
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0, and if
!&gt;          UPLO = 'U', M &lt;= N.  When M = 0, CLANTR is set to zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0, and if
!&gt;          UPLO = 'L', N &lt;= M.  When N = 0, CLANTR is set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The trapezoidal matrix A (A is triangular if M = N).
!&gt;          If UPLO = 'U', the leading m by n upper trapezoidal part of
!&gt;          the array A contains the upper trapezoidal matrix, and the
!&gt;          strictly lower triangular part of A is not referenced.
!&gt;          If UPLO = 'L', the leading m by n lower trapezoidal part of
!&gt;          the array A contains the lower trapezoidal matrix, and the
!&gt;          strictly upper triangular part of A is not referenced.  Note
!&gt;          that when DIAG = 'U', the diagonal elements of A are not
!&gt;          referenced and are assumed to be one.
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

<p>NAG Ltd.</p> <h3>double precision function dlantr (character norm, character uplo, character diag, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) work)</h3>
<p><b>DLANTR</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a trapezoidal or triangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLANTR  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; trapezoidal or triangular matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>DLANTR</p>
<pre>!&gt;
!&gt;    DLANTR = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in DLANTR as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower trapezoidal.
!&gt;          = 'U':  Upper trapezoidal
!&gt;          = 'L':  Lower trapezoidal
!&gt;          Note that A is triangular instead of trapezoidal if M = N.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A has unit diagonal.
!&gt;          = 'N':  Non-unit diagonal
!&gt;          = 'U':  Unit diagonal
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0, and if
!&gt;          UPLO = 'U', M &lt;= N.  When M = 0, DLANTR is set to zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0, and if
!&gt;          UPLO = 'L', N &lt;= M.  When N = 0, DLANTR is set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The trapezoidal matrix A (A is triangular if M = N).
!&gt;          If UPLO = 'U', the leading m by n upper trapezoidal part of
!&gt;          the array A contains the upper trapezoidal matrix, and the
!&gt;          strictly lower triangular part of A is not referenced.
!&gt;          If UPLO = 'L', the leading m by n lower trapezoidal part of
!&gt;          the array A contains the lower trapezoidal matrix, and the
!&gt;          strictly upper triangular part of A is not referenced.  Note
!&gt;          that when DIAG = 'U', the diagonal elements of A are not
!&gt;          referenced and are assumed to be one.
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

<p>NAG Ltd.</p> <h3>real function slantr (character norm, character uplo, character diag, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) work)</h3>
<p><b>SLANTR</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a trapezoidal or triangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLANTR  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; trapezoidal or triangular matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>SLANTR</p>
<pre>!&gt;
!&gt;    SLANTR = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in SLANTR as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower trapezoidal.
!&gt;          = 'U':  Upper trapezoidal
!&gt;          = 'L':  Lower trapezoidal
!&gt;          Note that A is triangular instead of trapezoidal if M = N.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A has unit diagonal.
!&gt;          = 'N':  Non-unit diagonal
!&gt;          = 'U':  Unit diagonal
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0, and if
!&gt;          UPLO = 'U', M &lt;= N.  When M = 0, SLANTR is set to zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0, and if
!&gt;          UPLO = 'L', N &lt;= M.  When N = 0, SLANTR is set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The trapezoidal matrix A (A is triangular if M = N).
!&gt;          If UPLO = 'U', the leading m by n upper trapezoidal part of
!&gt;          the array A contains the upper trapezoidal matrix, and the
!&gt;          strictly lower triangular part of A is not referenced.
!&gt;          If UPLO = 'L', the leading m by n lower trapezoidal part of
!&gt;          the array A contains the lower trapezoidal matrix, and the
!&gt;          strictly upper triangular part of A is not referenced.  Note
!&gt;          that when DIAG = 'U', the diagonal elements of A are not
!&gt;          referenced and are assumed to be one.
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

<p>NAG Ltd.</p> <h3>double precision function zlantr (character norm, character uplo, character diag, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) work)</h3>
<p><b>ZLANTR</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a trapezoidal or triangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLANTR  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; trapezoidal or triangular matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>ZLANTR</p>
<pre>!&gt;
!&gt;    ZLANTR = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in ZLANTR as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower trapezoidal.
!&gt;          = 'U':  Upper trapezoidal
!&gt;          = 'L':  Lower trapezoidal
!&gt;          Note that A is triangular instead of trapezoidal if M = N.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A has unit diagonal.
!&gt;          = 'N':  Non-unit diagonal
!&gt;          = 'U':  Unit diagonal
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0, and if
!&gt;          UPLO = 'U', M &lt;= N.  When M = 0, ZLANTR is set to zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0, and if
!&gt;          UPLO = 'L', N &lt;= M.  When N = 0, ZLANTR is set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The trapezoidal matrix A (A is triangular if M = N).
!&gt;          If UPLO = 'U', the leading m by n upper trapezoidal part of
!&gt;          the array A contains the upper trapezoidal matrix, and the
!&gt;          strictly lower triangular part of A is not referenced.
!&gt;          If UPLO = 'L', the leading m by n lower trapezoidal part of
!&gt;          the array A contains the lower trapezoidal matrix, and the
!&gt;          strictly upper triangular part of A is not referenced.  Note
!&gt;          that when DIAG = 'U', the diagonal elements of A are not
!&gt;          referenced and are assumed to be one.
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
