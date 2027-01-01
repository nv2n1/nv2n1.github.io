---
title: "hetri_rook(3)"
name: "hetri_rook"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetri_rook/"
description: "hetri_rook – {he,sy}tri_rook: triangular inverse"
---

<p>hetri_rook – {he,sy}tri_rook: triangular inverse</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetri_rook (uplo, n, a, lda, ipiv, work, info) CHETRI_ROOK computes the inverse of HE matrix using the factorization obtained with the bounded Bunch-Kaufman (rook")diagonalpivotingmethod. subroutine csytri_rook (uplo, n, a, lda, ipiv, work, info) CSYTRI_ROOK subroutine dsytri_rook (uplo, n, a, lda, ipiv, work, info) DSYTRI_ROOK subroutine ssytri_rook (uplo, n, a, lda, ipiv, work, info) SSYTRI_ROOK subroutine zhetri_rook (uplo, n, a, lda, ipiv, work, info) ZHETRI_ROOK computes the inverse of HE matrix using the factorization obtained with the bounded Bunch-Kaufman (rook")diagonalpivotingmethod. subroutine zsytri_rook (uplo, n, a, lda, ipiv, work, info) ZSYTRI_ROOK</p> <h2>Function Documentation</h2> <h3>subroutine chetri_rook (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer info)</h3>
<p><b>CHETRI_ROOK</b> computes the inverse of HE matrix using the factorization obtained with the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRI_ROOK computes the inverse of a complex Hermitian indefinite matrix
!&gt; A using the factorization A = U*D*U**H or A = L*D*L**H computed by
!&gt; CHETRF_ROOK.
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
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by CHETRF_ROOK.
!&gt;
!&gt;          On exit, if INFO = 0, the (Hermitian) inverse of the original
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CHETRF_ROOK.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2013,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt; </pre> <h3>subroutine csytri_rook (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer info)</h3>
<p><b>CSYTRI_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYTRI_ROOK computes the inverse of a complex symmetric
!&gt; matrix A using the factorization A = U*D*U**T or A = L*D*L**T
!&gt; computed by CSYTRF_ROOK.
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
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by CSYTRF_ROOK.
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CSYTRF_ROOK.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   December 2016, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine dsytri_rook (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( * ) work, integer info)</h3>
<p><b>DSYTRI_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRI_ROOK computes the inverse of a real symmetric
!&gt; matrix A using the factorization A = U*D*U**T or A = L*D*L**T
!&gt; computed by DSYTRF_ROOK.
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
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by DSYTRF_ROOK.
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by DSYTRF_ROOK.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   April 2012, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine ssytri_rook (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( * ) work, integer info)</h3>
<p><b>SSYTRI_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRI_ROOK computes the inverse of a real symmetric
!&gt; matrix A using the factorization A = U*D*U**T or A = L*D*L**T
!&gt; computed by SSYTRF_ROOK.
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
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by SSYTRF_ROOK.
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by SSYTRF_ROOK.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   April 2012, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zhetri_rook (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZHETRI_ROOK</b> computes the inverse of HE matrix using the factorization obtained with the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRI_ROOK computes the inverse of a complex Hermitian indefinite matrix
!&gt; A using the factorization A = U*D*U**H or A = L*D*L**H computed by
!&gt; ZHETRF_ROOK.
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
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by ZHETRF_ROOK.
!&gt;
!&gt;          On exit, if INFO = 0, the (Hermitian) inverse of the original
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZHETRF_ROOK.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2013,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt; </pre> <h3>subroutine zsytri_rook (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZSYTRI_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYTRI_ROOK computes the inverse of a complex symmetric
!&gt; matrix A using the factorization A = U*D*U**T or A = L*D*L**T
!&gt; computed by ZSYTRF_ROOK.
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
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by ZSYTRF_ROOK.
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZSYTRF_ROOK.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   December 2016, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
