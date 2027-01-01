---
title: "hetrf_aa(3)"
name: "hetrf_aa"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetrf_aa/"
description: "hetrf_aa – {he,sy}trf_aa: triangular factor"
---

<p>hetrf_aa – {he,sy}trf_aa: triangular factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetrf_aa (uplo, n, a, lda, ipiv, work, lwork, info) CHETRF_AA subroutine csytrf_aa (uplo, n, a, lda, ipiv, work, lwork, info) CSYTRF_AA subroutine dsytrf_aa (uplo, n, a, lda, ipiv, work, lwork, info) DSYTRF_AA subroutine ssytrf_aa (uplo, n, a, lda, ipiv, work, lwork, info) SSYTRF_AA subroutine zhetrf_aa (uplo, n, a, lda, ipiv, work, lwork, info) ZHETRF_AA subroutine zsytrf_aa (uplo, n, a, lda, ipiv, work, lwork, info) ZSYTRF_AA</p> <h2>Function Documentation</h2> <h3>subroutine chetrf_aa (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHETRF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRF_AA computes the factorization of a complex hermitian matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**H*T*U  or  A = L*T*L**H
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a hermitian tridiagonal matrix.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the tridiagonal matrix is stored in the diagonals
!&gt;          and the subdiagonals of A just below (or above) the diagonals,
!&gt;          and L is stored below (or above) the subdiagonals, when UPLO
!&gt;          is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.
!&gt;          LWORK &gt;= 1, if N &lt;= 1, and LWORK &gt;= 2*N, otherwise.
!&gt;          For optimum performance LWORK &gt;= N*(1+NB), where NB is
!&gt;          the optimal blocksize, returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine csytrf_aa (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CSYTRF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYTRF_AA computes the factorization of a complex symmetric matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**T*T*U  or  A = L*T*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a complex symmetric tridiagonal matrix.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the tridiagonal matrix is stored in the diagonals
!&gt;          and the subdiagonals of A just below (or above) the diagonals,
!&gt;          and L is stored below (or above) the subdiagonals, when UPLO
!&gt;          is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK. LWORK &gt;= MAX(1,2*N). For optimum performance
!&gt;          LWORK &gt;= N*(1+NB), where NB is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsytrf_aa (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYTRF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRF_AA computes the factorization of a real symmetric matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**T*T*U  or  A = L*T*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a symmetric tridiagonal matrix.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the tridiagonal matrix is stored in the diagonals
!&gt;          and the subdiagonals of A just below (or above) the diagonals,
!&gt;          and L is stored below (or above) the subdiagonals, when UPLO
!&gt;          is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.
!&gt;          LWORK &gt;= 1, if N &lt;= 1, and LWORK &gt;= 2*N, otherwise.
!&gt;          For optimum performance LWORK &gt;= N*(1+NB), where NB is
!&gt;          the optimal blocksize, returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssytrf_aa (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYTRF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRF_AA computes the factorization of a real symmetric matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**T*T*U  or  A = L*T*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a symmetric tridiagonal matrix.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the tridiagonal matrix is stored in the diagonals
!&gt;          and the subdiagonals of A just below (or above) the diagonals,
!&gt;          and L is stored below (or above) the subdiagonals, when UPLO
!&gt;          is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.
!&gt;          LWORK &gt;= 1, if N &lt;= 1, and LWORK &gt;= 2*N, otherwise.
!&gt;          For optimum performance LWORK &gt;= N*(1+NB), where NB is
!&gt;          the optimal blocksize, returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhetrf_aa (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHETRF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRF_AA computes the factorization of a complex hermitian matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**H*T*U  or  A = L*T*L**H
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a hermitian tridiagonal matrix.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the tridiagonal matrix is stored in the diagonals
!&gt;          and the subdiagonals of A just below (or above) the diagonals,
!&gt;          and L is stored below (or above) the subdiagonals, when UPLO
!&gt;          is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.
!&gt;          LWORK &gt;= 1, if N &gt;= 1, and LWORK &gt;= 2*N, otherwise.
!&gt;          For optimum performance LWORK &gt;= N*(1+NB), where NB is
!&gt;          the optimal blocksize, returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsytrf_aa (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZSYTRF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYTRF_AA computes the factorization of a complex symmetric matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**T*T*U  or  A = L*T*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a complex symmetric tridiagonal matrix.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the tridiagonal matrix is stored in the diagonals
!&gt;          and the subdiagonals of A just below (or above) the diagonals,
!&gt;          and L is stored below (or above) the subdiagonals, when UPLO
!&gt;          is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK. LWORK &gt;=MAX(1,2*N). For optimum performance
!&gt;          LWORK &gt;= N*(1+NB), where NB is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
