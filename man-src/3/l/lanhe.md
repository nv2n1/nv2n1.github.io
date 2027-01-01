---
title: "lanhe(3)"
name: "lanhe"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lanhe/"
description: "lanhe – lan{he,sy}: Hermitian/symmetric matrix"
---

<p>lanhe – lan{he,sy}: Hermitian/symmetric matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function clanhe (norm, uplo, n, a, lda, work) CLANHE returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex Hermitian matrix. real function clansy (norm, uplo, n, a, lda, work) CLANSY returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex symmetric matrix. double precision function dlansy (norm, uplo, n, a, lda, work) DLANSY returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a real symmetric matrix. real function slansy (norm, uplo, n, a, lda, work) SLANSY returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a real symmetric matrix. double precision function zlanhe (norm, uplo, n, a, lda, work) ZLANHE returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex Hermitian matrix. double precision function zlansy (norm, uplo, n, a, lda, work) ZLANSY returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex symmetric matrix.</p> <h2>Function Documentation</h2> <h3>real function clanhe (character norm, character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) work)</h3>
<p><b>CLANHE</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex Hermitian matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLANHE  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex hermitian matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>CLANHE</p>
<pre>!&gt;
!&gt;    CLANHE = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in CLANHE as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          hermitian matrix A is to be referenced.
!&gt;          = 'U':  Upper triangular part of A is referenced
!&gt;          = 'L':  Lower triangular part of A is referenced
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, CLANHE is
!&gt;          set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The hermitian matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced. Note that the imaginary parts of the diagonal
!&gt;          elements need not be set and are assumed to be zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function clansy (character norm, character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) work)</h3>
<p><b>CLANSY</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLANSY  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex symmetric matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>CLANSY</p>
<pre>!&gt;
!&gt;    CLANSY = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in CLANSY as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is to be referenced.
!&gt;          = 'U':  Upper triangular part of A is referenced
!&gt;          = 'L':  Lower triangular part of A is referenced
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, CLANSY is
!&gt;          set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The symmetric matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function dlansy (character norm, character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) work)</h3>
<p><b>DLANSY</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a real symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLANSY  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; real symmetric matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>DLANSY</p>
<pre>!&gt;
!&gt;    DLANSY = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in DLANSY as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is to be referenced.
!&gt;          = 'U':  Upper triangular part of A is referenced
!&gt;          = 'L':  Lower triangular part of A is referenced
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, DLANSY is
!&gt;          set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The symmetric matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function slansy (character norm, character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) work)</h3>
<p><b>SLANSY</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a real symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLANSY  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; real symmetric matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>SLANSY</p>
<pre>!&gt;
!&gt;    SLANSY = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in SLANSY as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is to be referenced.
!&gt;          = 'U':  Upper triangular part of A is referenced
!&gt;          = 'L':  Lower triangular part of A is referenced
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, SLANSY is
!&gt;          set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The symmetric matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zlanhe (character norm, character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) work)</h3>
<p><b>ZLANHE</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex Hermitian matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLANHE  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex hermitian matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>ZLANHE</p>
<pre>!&gt;
!&gt;    ZLANHE = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in ZLANHE as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          hermitian matrix A is to be referenced.
!&gt;          = 'U':  Upper triangular part of A is referenced
!&gt;          = 'L':  Lower triangular part of A is referenced
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, ZLANHE is
!&gt;          set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The hermitian matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced. Note that the imaginary parts of the diagonal
!&gt;          elements need not be set and are assumed to be zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)),
!&gt;          where LWORK &gt;= N when NORM = 'I' or '1' or 'O'; otherwise,
!&gt;          WORK is not referenced.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zlansy (character norm, character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) work)</h3>
<p><b>ZLANSY</b> returns the value of the 1-norm, or the Frobenius norm, or the infinity norm, or the element of largest absolute value of a complex symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLANSY  returns the value of the one norm,  or the Frobenius norm, or
!&gt; the  infinity norm,  or the  element of  largest absolute value  of a
!&gt; complex symmetric matrix A.
!&gt; </pre> <p><b>Returns</b></p>
<p>ZLANSY</p>
<pre>!&gt;
!&gt;    ZLANSY = ( max(abs(A(i,j))), NORM = 'M' or 'm'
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
!&gt;          Specifies the value to be returned in ZLANSY as described
!&gt;          above.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is to be referenced.
!&gt;          = 'U':  Upper triangular part of A is referenced
!&gt;          = 'L':  Lower triangular part of A is referenced
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.  When N = 0, ZLANSY is
!&gt;          set to zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The symmetric matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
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
