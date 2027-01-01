---
title: "hetri2x(3)"
name: "hetri2x"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetri2x/"
description: "hetri2x – {he,sy}tri2x: inverse"
---

<p>hetri2x – {he,sy}tri2x: inverse</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetri2x (uplo, n, a, lda, ipiv, work, nb, info) CHETRI2X subroutine csytri2x (uplo, n, a, lda, ipiv, work, nb, info) CSYTRI2X subroutine dsytri2x (uplo, n, a, lda, ipiv, work, nb, info) DSYTRI2X subroutine ssytri2x (uplo, n, a, lda, ipiv, work, nb, info) SSYTRI2X subroutine zhetri2x (uplo, n, a, lda, ipiv, work, nb, info) ZHETRI2X subroutine zsytri2x (uplo, n, a, lda, ipiv, work, nb, info) ZSYTRI2X</p> <h2>Function Documentation</h2> <h3>subroutine chetri2x (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( n+nb+1,* ) work, integer nb, integer info)</h3>
<p><b>CHETRI2X</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRI2X computes the inverse of a complex Hermitian indefinite matrix
!&gt; A using the factorization A = U*D*U**H or A = L*D*L**H computed by
!&gt; CHETRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**H;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**H.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the NNB diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by CHETRF.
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
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the NNB structure of D
!&gt;          as determined by CHETRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N+NB+1,NB+3)
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          Block size
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine csytri2x (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( n+nb+1,* ) work, integer nb, integer info)</h3>
<p><b>CSYTRI2X</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYTRI2X computes the inverse of a real symmetric indefinite matrix
!&gt; A using the factorization A = U*D*U**T or A = L*D*L**T computed by
!&gt; CSYTRF.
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
!&gt;          On entry, the NNB diagonal matrix D and the multipliers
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
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the NNB structure of D
!&gt;          as determined by CSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N+NB+1,NB+3)
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          Block size
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsytri2x (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( n+nb+1,* ) work, integer nb, integer info)</h3>
<p><b>DSYTRI2X</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRI2X computes the inverse of a real symmetric indefinite matrix
!&gt; A using the factorization A = U*D*U**T or A = L*D*L**T computed by
!&gt; DSYTRF.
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

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the NNB diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by DSYTRF.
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
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the NNB structure of D
!&gt;          as determined by DSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N+NB+1,NB+3)
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          Block size
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssytri2x (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( n+nb+1,* ) work, integer nb, integer info)</h3>
<p><b>SSYTRI2X</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRI2X computes the inverse of a real symmetric indefinite matrix
!&gt; A using the factorization A = U*D*U**T or A = L*D*L**T computed by
!&gt; SSYTRF.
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

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the NNB diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by SSYTRF.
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
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the NNB structure of D
!&gt;          as determined by SSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N+NB+1,NB+3)
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          Block size
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhetri2x (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( n+nb+1,* ) work, integer nb, integer info)</h3>
<p><b>ZHETRI2X</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRI2X computes the inverse of a COMPLEX*16 Hermitian indefinite matrix
!&gt; A using the factorization A = U*D*U**H or A = L*D*L**H computed by
!&gt; ZHETRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**H;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**H.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the NNB diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by ZHETRF.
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
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the NNB structure of D
!&gt;          as determined by ZHETRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N+NB+1,NB+3)
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          Block size
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsytri2x (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( n+nb+1,* ) work, integer nb, integer info)</h3>
<p><b>ZSYTRI2X</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYTRI2X computes the inverse of a complex symmetric indefinite matrix
!&gt; A using the factorization A = U*D*U**T or A = L*D*L**T computed by
!&gt; ZSYTRF.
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
!&gt;          On entry, the NNB diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by ZSYTRF.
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
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the NNB structure of D
!&gt;          as determined by ZSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N+NB+1,NB+3)
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          Block size
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
