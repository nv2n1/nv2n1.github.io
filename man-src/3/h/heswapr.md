---
title: "heswapr(3)"
name: "heswapr"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heswapr/"
description: "heswapr – {he,sy}swapr: apply 2-sided permutation"
---

<p>heswapr – {he,sy}swapr: apply 2-sided permutation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cheswapr (uplo, n, a, lda, i1, i2) CHESWAPR applies an elementary permutation on the rows and columns of a Hermitian matrix. subroutine csyswapr (uplo, n, a, lda, i1, i2) CSYSWAPR subroutine dsyswapr (uplo, n, a, lda, i1, i2) DSYSWAPR applies an elementary permutation on the rows and columns of a symmetric matrix. subroutine ssyswapr (uplo, n, a, lda, i1, i2) SSYSWAPR applies an elementary permutation on the rows and columns of a symmetric matrix. subroutine zheswapr (uplo, n, a, lda, i1, i2) ZHESWAPR applies an elementary permutation on the rows and columns of a Hermitian matrix. subroutine zsyswapr (uplo, n, a, lda, i1, i2) ZSYSWAPR</p> <h2>Function Documentation</h2> <h3>subroutine cheswapr (character uplo, integer n, complex, dimension( lda, n ) a, integer lda, integer i1, integer i2)</h3>
<p><b>CHESWAPR</b> applies an elementary permutation on the rows and columns of a Hermitian matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHESWAPR applies an elementary permutation on the rows and the columns of
!&gt; a hermitian matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the NB diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by CSYTRF.
!&gt;
!&gt;          On exit, if INFO = 0, the (symmetric) inverse of the original
!&gt;          matrix.  If UPLO = 'U', the upper triangular part of the
!&gt;          inverse is formed and the part of A below the diagonal is not
!&gt;          referenced; if UPLO = 'L' the lower triangular part of the
!&gt;          inverse is formed and the part of A above the diagonal is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>I1</i></p>

<pre>!&gt;          I1 is INTEGER
!&gt;          Index of the first row to swap
!&gt; </pre>
<p><i>I2</i></p>

<pre>!&gt;          I2 is INTEGER
!&gt;          Index of the second row to swap
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine csyswapr (character uplo, integer n, complex, dimension( lda, n ) a, integer lda, integer i1, integer i2)</h3>
<p><b>CSYSWAPR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYSWAPR applies an elementary permutation on the rows and the columns of
!&gt; a symmetric matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A. On exit, the permuted matrix
!&gt;          where the rows I1 and I2 and columns I1 and I2 are interchanged.
!&gt;          If UPLO = 'U', the interchanges are applied to the upper
!&gt;          triangular part and the strictly lower triangular part of A is
!&gt;          not referenced; if UPLO = 'L', the interchanges are applied to
!&gt;          the lower triangular part and the part of A above the diagonal
!&gt;          is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>I1</i></p>

<pre>!&gt;          I1 is INTEGER
!&gt;          Index of the first row to swap
!&gt; </pre>
<p><i>I2</i></p>

<pre>!&gt;          I2 is INTEGER
!&gt;          Index of the second row to swap
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsyswapr (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer i1, integer i2)</h3>
<p><b>DSYSWAPR</b> applies an elementary permutation on the rows and columns of a symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYSWAPR applies an elementary permutation on the rows and the columns of
!&gt; a symmetric matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,*)
!&gt;          On entry, the N-by-N matrix A. On exit, the permuted matrix
!&gt;          where the rows I1 and I2 and columns I1 and I2 are interchanged.
!&gt;          If UPLO = 'U', the interchanges are applied to the upper
!&gt;          triangular part and the strictly lower triangular part of A is
!&gt;          not referenced; if UPLO = 'L', the interchanges are applied to
!&gt;          the lower triangular part and the part of A above the diagonal
!&gt;          is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>I1</i></p>

<pre>!&gt;          I1 is INTEGER
!&gt;          Index of the first row to swap
!&gt; </pre>
<p><i>I2</i></p>

<pre>!&gt;          I2 is INTEGER
!&gt;          Index of the second row to swap
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssyswapr (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer i1, integer i2)</h3>
<p><b>SSYSWAPR</b> applies an elementary permutation on the rows and columns of a symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYSWAPR applies an elementary permutation on the rows and the columns of
!&gt; a symmetric matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,*)
!&gt;          On entry, the N-by-N matrix A. On exit, the permuted matrix
!&gt;          where the rows I1 and I2 and columns I1 and I2 are interchanged.
!&gt;          If UPLO = 'U', the interchanges are applied to the upper
!&gt;          triangular part and the strictly lower triangular part of A is
!&gt;          not referenced; if UPLO = 'L', the interchanges are applied to
!&gt;          the lower triangular part and the part of A above the diagonal
!&gt;          is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>I1</i></p>

<pre>!&gt;          I1 is INTEGER
!&gt;          Index of the first row to swap
!&gt; </pre>
<p><i>I2</i></p>

<pre>!&gt;          I2 is INTEGER
!&gt;          Index of the second row to swap
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zheswapr (character uplo, integer n, complex*16, dimension( lda, n ) a, integer lda, integer i1, integer i2)</h3>
<p><b>ZHESWAPR</b> applies an elementary permutation on the rows and columns of a Hermitian matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHESWAPR applies an elementary permutation on the rows and the columns of
!&gt; a hermitian matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the NB diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by CSYTRF.
!&gt;
!&gt;          On exit, if INFO = 0, the (symmetric) inverse of the original
!&gt;          matrix.  If UPLO = 'U', the upper triangular part of the
!&gt;          inverse is formed and the part of A below the diagonal is not
!&gt;          referenced; if UPLO = 'L' the lower triangular part of the
!&gt;          inverse is formed and the part of A above the diagonal is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>I1</i></p>

<pre>!&gt;          I1 is INTEGER
!&gt;          Index of the first row to swap
!&gt; </pre>
<p><i>I2</i></p>

<pre>!&gt;          I2 is INTEGER
!&gt;          Index of the second row to swap
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsyswapr (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer i1, integer i2)</h3>
<p><b>ZSYSWAPR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYSWAPR applies an elementary permutation on the rows and the columns of
!&gt; a symmetric matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,*)
!&gt;          On entry, the N-by-N matrix A. On exit, the permuted matrix
!&gt;          where the rows I1 and I2 and columns I1 and I2 are interchanged.
!&gt;          If UPLO = 'U', the interchanges are applied to the upper
!&gt;          triangular part and the strictly lower triangular part of A is
!&gt;          not referenced; if UPLO = 'L', the interchanges are applied to
!&gt;          the lower triangular part and the part of A above the diagonal
!&gt;          is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>I1</i></p>

<pre>!&gt;          I1 is INTEGER
!&gt;          Index of the first row to swap
!&gt; </pre>
<p><i>I2</i></p>

<pre>!&gt;          I2 is INTEGER
!&gt;          Index of the second row to swap
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
