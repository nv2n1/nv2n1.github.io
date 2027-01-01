---
title: "lantp(3)"
name: "lantp"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lantp/"
description: "lantp – lantp: triangular matrix, packed"
---

<p>lantp – lantp: triangular matrix, packed</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function clantp (norm, uplo, diag, n, ap, work) CLANTP returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a triangular matrix supplied in packed form. double precision function dlantp (norm, uplo, diag, n, ap, work) DLANTP returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a triangular matrix supplied in packed form. real function slantp (norm, uplo, diag, n, ap, work) SLANTP returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a triangular matrix supplied in packed form. double precision function zlantp (norm, uplo, diag, n, ap, work) ZLANTP returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a triangular matrix supplied in packed form.</p> <h2>Function Documentation</h2> <h3>real function clantp (character norm, character uplo, character diag, integer n, complex, dimension( * ) ap, real, dimension( * ) work)</h3>
<p><b>CLANTP</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a triangular matrix supplied in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLANTP  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; triangular matrix A, supplied in packed form.
!&gt; </pre> <p><b>Returns</b></p>
<p>CLANTP</p>
<pre>!&gt;
!&gt;    CLANTP = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in CLANTP as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, CLANTP is
!&gt;          set to zero.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          Note that when DIAG = 'U', the elements of the array AP
!&gt;          corresponding to the diagonal elements of the matrix A are
!&gt;          not referenced, but are assumed to be one.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I'; otherwise, WORK is not
!&gt;          referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function dlantp (character norm, character uplo, character diag, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) work)</h3>
<p><b>DLANTP</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a triangular matrix supplied in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLANTP  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; triangular matrix A, supplied in packed form.
!&gt; </pre> <p><b>Returns</b></p>
<p>DLANTP</p>
<pre>!&gt;
!&gt;    DLANTP = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in DLANTP as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, DLANTP is
!&gt;          set to zero.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          Note that when DIAG = 'U', the elements of the array AP
!&gt;          corresponding to the diagonal elements of the matrix A are
!&gt;          not referenced, but are assumed to be one.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I'; otherwise, WORK is not
!&gt;          referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function slantp (character norm, character uplo, character diag, integer n, real, dimension( * ) ap, real, dimension( * ) work)</h3>
<p><b>SLANTP</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a triangular matrix supplied in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLANTP  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; triangular matrix A, supplied in packed form.
!&gt; </pre> <p><b>Returns</b></p>
<p>SLANTP</p>
<pre>!&gt;
!&gt;    SLANTP = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in SLANTP as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, SLANTP is
!&gt;          set to zero.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          Note that when DIAG = 'U', the elements of the array AP
!&gt;          corresponding to the diagonal elements of the matrix A are
!&gt;          not referenced, but are assumed to be one.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I'; otherwise, WORK is not
!&gt;          referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zlantp (character norm, character uplo, character diag, integer n, complex*16, dimension( * ) ap, double precision, dimension( * ) work)</h3>
<p><b>ZLANTP</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a triangular matrix supplied in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLANTP  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; triangular matrix A, supplied in packed form.
!&gt; </pre> <p><b>Returns</b></p>
<p>ZLANTP</p>
<pre>!&gt;
!&gt;    ZLANTP = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in ZLANTP as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, ZLANTP is
!&gt;          set to zero.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          Note that when DIAG = 'U', the elements of the array AP
!&gt;          corresponding to the diagonal elements of the matrix A are
!&gt;          not referenced, but are assumed to be one.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I'; otherwise, WORK is not
!&gt;          referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
