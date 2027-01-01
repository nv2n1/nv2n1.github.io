---
title: "lanhp(3)"
name: "lanhp"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lanhp/"
description: "lanhp – lan{hp,sp}: Hermitian/symmetric matrix, packed"
---

<p>lanhp – lan{hp,sp}: Hermitian/symmetric matrix, packed</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function clanhp (norm, uplo, n, ap, work) CLANHP returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex Hermitian matrix supplied in packed form. real function clansp (norm, uplo, n, ap, work) CLANSP returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a symmetric matrix supplied in packed form. double precision function dlansp (norm, uplo, n, ap, work) DLANSP returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a symmetric matrix supplied in packed form. real function slansp (norm, uplo, n, ap, work) SLANSP returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a symmetric matrix supplied in packed form. double precision function zlanhp (norm, uplo, n, ap, work) ZLANHP returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex Hermitian matrix supplied in packed form. double precision function zlansp (norm, uplo, n, ap, work) ZLANSP returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a symmetric matrix supplied in packed form.</p> <h2>Function Documentation</h2> <h3>real function clanhp (character norm, character uplo, integer n, complex, dimension( * ) ap, real, dimension( * ) work)</h3>
<p><b>CLANHP</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex Hermitian matrix supplied in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLANHP  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex hermitian matrix A,  supplied in packed form.
!&gt; </pre> <p><b>Returns</b></p>
<p>CLANHP</p>
<pre>!&gt;
!&gt;    CLANHP = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in CLANHP as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          hermitian matrix A is supplied.
!&gt;          = 'U':  Upper triangular part of A is supplied
!&gt;          = 'L':  Lower triangular part of A is supplied
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, CLANHP is
!&gt;          set to zero.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangle of the hermitian matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          Note that the  imaginary parts of the diagonal elements need
!&gt;          not be set and are assumed to be zero.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function clansp (character norm, character uplo, integer n, complex, dimension( * ) ap, real, dimension( * ) work)</h3>
<p><b>CLANSP</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a symmetric matrix supplied in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLANSP  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex symmetric matrix A,  supplied in packed form.
!&gt; </pre> <p><b>Returns</b></p>
<p>CLANSP</p>
<pre>!&gt;
!&gt;    CLANSP = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in CLANSP as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is supplied.
!&gt;          = 'U':  Upper triangular part of A is supplied
!&gt;          = 'L':  Lower triangular part of A is supplied
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, CLANSP is
!&gt;          set to zero.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangle of the symmetric matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function dlansp (character norm, character uplo, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) work)</h3>
<p><b>DLANSP</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a symmetric matrix supplied in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLANSP  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; real symmetric matrix A,  supplied in packed form.
!&gt; </pre> <p><b>Returns</b></p>
<p>DLANSP</p>
<pre>!&gt;
!&gt;    DLANSP = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in DLANSP as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is supplied.
!&gt;          = 'U':  Upper triangular part of A is supplied
!&gt;          = 'L':  Lower triangular part of A is supplied
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, DLANSP is
!&gt;          set to zero.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangle of the symmetric matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function slansp (character norm, character uplo, integer n, real, dimension( * ) ap, real, dimension( * ) work)</h3>
<p><b>SLANSP</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a symmetric matrix supplied in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLANSP  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; real symmetric matrix A,  supplied in packed form.
!&gt; </pre> <p><b>Returns</b></p>
<p>SLANSP</p>
<pre>!&gt;
!&gt;    SLANSP = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in SLANSP as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is supplied.
!&gt;          = 'U':  Upper triangular part of A is supplied
!&gt;          = 'L':  Lower triangular part of A is supplied
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, SLANSP is
!&gt;          set to zero.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangle of the symmetric matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zlanhp (character norm, character uplo, integer n, complex*16, dimension( * ) ap, double precision, dimension( * ) work)</h3>
<p><b>ZLANHP</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex Hermitian matrix supplied in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLANHP  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex hermitian matrix A,  supplied in packed form.
!&gt; </pre> <p><b>Returns</b></p>
<p>ZLANHP</p>
<pre>!&gt;
!&gt;    ZLANHP = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in ZLANHP as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          hermitian matrix A is supplied.
!&gt;          = 'U':  Upper triangular part of A is supplied
!&gt;          = 'L':  Lower triangular part of A is supplied
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, ZLANHP is
!&gt;          set to zero.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangle of the hermitian matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          Note that the  imaginary parts of the diagonal elements need
!&gt;          not be set and are assumed to be zero.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zlansp (character norm, character uplo, integer n, complex*16, dimension( * ) ap, double precision, dimension( * ) work)</h3>
<p><b>ZLANSP</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a symmetric matrix supplied in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLANSP  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex symmetric matrix A,  supplied in packed form.
!&gt; </pre> <p><b>Returns</b></p>
<p>ZLANSP</p>
<pre>!&gt;
!&gt;    ZLANSP = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in ZLANSP as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is supplied.
!&gt;          = 'U':  Upper triangular part of A is supplied
!&gt;          = 'L':  Lower triangular part of A is supplied
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, ZLANSP is
!&gt;          set to zero.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangle of the symmetric matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
