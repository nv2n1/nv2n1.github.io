---
title: "hetri2(3)"
name: "hetri2"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetri2/"
description: "hetri2 – {he,sy}tri2: inverse"
---

<p>hetri2 – {he,sy}tri2: inverse</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetri2 (uplo, n, a, lda, ipiv, work, lwork, info) CHETRI2 subroutine csytri2 (uplo, n, a, lda, ipiv, work, lwork, info) CSYTRI2 subroutine dsytri2 (uplo, n, a, lda, ipiv, work, lwork, info) DSYTRI2 subroutine ssytri2 (uplo, n, a, lda, ipiv, work, lwork, info) SSYTRI2 subroutine zhetri2 (uplo, n, a, lda, ipiv, work, lwork, info) ZHETRI2 subroutine zsytri2 (uplo, n, a, lda, ipiv, work, lwork, info) ZSYTRI2</p> <h2>Function Documentation</h2> <h3>subroutine chetri2 (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHETRI2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRI2 computes the inverse of a COMPLEX hermitian indefinite matrix
!&gt; A using the factorization A = U*D*U**T or A = L*D*L**T computed by
!&gt; CHETRF. CHETRI2 set the LEADING DIMENSION of the workspace
!&gt; before calling CHETRI2X that actually computes the inverse.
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CHETRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK &gt;= (N+NB+1)*(NB+3).
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          calculates:
!&gt;              - the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array,
!&gt;              - and no error message related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <h3>subroutine csytri2 (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CSYTRI2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYTRI2 computes the inverse of a COMPLEX symmetric indefinite matrix
!&gt; A using the factorization A = U*D*U**T or A = L*D*L**T computed by
!&gt; CSYTRF. CSYTRI2 sets the LEADING DIMENSION of the workspace
!&gt; before calling CSYTRI2X that actually computes the inverse.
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N+NB+1)*(NB+3)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          WORK is size &gt;= (N+NB+1)*(NB+3)
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;           calculates:
!&gt;              - the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array,
!&gt;              - and no error message related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <h3>subroutine dsytri2 (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYTRI2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRI2 computes the inverse of a DOUBLE PRECISION symmetric indefinite matrix
!&gt; A using the factorization A = U*D*U**T or A = L*D*L**T computed by
!&gt; DSYTRF. DSYTRI2 sets the LEADING DIMENSION of the workspace
!&gt; before calling DSYTRI2X that actually computes the inverse.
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by DSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK &gt;= (N+NB+1)*(NB+3).
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          calculates:
!&gt;              - the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array,
!&gt;              - and no error message related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <h3>subroutine ssytri2 (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYTRI2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRI2 computes the inverse of a REAL symmetric indefinite matrix
!&gt; A using the factorization A = U*D*U**T or A = L*D*L**T computed by
!&gt; SSYTRF. SSYTRI2 sets the LEADING DIMENSION of the workspace
!&gt; before calling SSYTRI2X that actually computes the inverse.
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by SSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK &gt;= (N+NB+1)*(NB+3).
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          calculates:
!&gt;              - the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array,
!&gt;              - and no error message related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <h3>subroutine zhetri2 (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHETRI2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRI2 computes the inverse of a COMPLEX*16 hermitian indefinite matrix
!&gt; A using the factorization A = U*D*U**T or A = L*D*L**T computed by
!&gt; ZHETRF. ZHETRI2 set the LEADING DIMENSION of the workspace
!&gt; before calling ZHETRI2X that actually computes the inverse.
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZHETRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK)).
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK &gt;= (N+NB+1)*(NB+3).
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          calculates:
!&gt;              - the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array,
!&gt;              - and no error message related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <h3>subroutine zsytri2 (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZSYTRI2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYTRI2 computes the inverse of a COMPLEX*16 symmetric indefinite matrix
!&gt; A using the factorization A = U*D*U**T or A = L*D*L**T computed by
!&gt; ZSYTRF. ZSYTRI2 sets the LEADING DIMENSION of the workspace
!&gt; before calling ZSYTRI2X that actually computes the inverse.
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
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N+NB+1)*(NB+3)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          WORK is size &gt;= (N+NB+1)*(NB+3)
!&gt;          If LDWORK = -1, then a workspace query is assumed; the routine
!&gt;           calculates:
!&gt;              - the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array,
!&gt;              - and no error message related to LDWORK is issued by XERBLA.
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
