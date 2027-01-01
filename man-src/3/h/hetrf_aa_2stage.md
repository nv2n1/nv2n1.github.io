---
title: "hetrf_aa_2stage(3)"
name: "hetrf_aa_2stage"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetrf_aa_2stage/"
description: "hetrf_aa_2stage – {he,sy}trf_aa_2stage: triangular factor"
---

<p>hetrf_aa_2stage – {he,sy}trf_aa_2stage: triangular factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetrf_aa_2stage (uplo, n, a, lda, tb, ltb, ipiv, ipiv2, work, lwork, info) CHETRF_AA_2STAGE subroutine csytrf_aa_2stage (uplo, n, a, lda, tb, ltb, ipiv, ipiv2, work, lwork, info) CSYTRF_AA_2STAGE subroutine dsytrf_aa_2stage (uplo, n, a, lda, tb, ltb, ipiv, ipiv2, work, lwork, info) DSYTRF_AA_2STAGE subroutine ssytrf_aa_2stage (uplo, n, a, lda, tb, ltb, ipiv, ipiv2, work, lwork, info) SSYTRF_AA_2STAGE subroutine zhetrf_aa_2stage (uplo, n, a, lda, tb, ltb, ipiv, ipiv2, work, lwork, info) ZHETRF_AA_2STAGE subroutine zsytrf_aa_2stage (uplo, n, a, lda, tb, ltb, ipiv, ipiv2, work, lwork, info) ZSYTRF_AA_2STAGE</p> <h2>Function Documentation</h2> <h3>subroutine chetrf_aa_2stage (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHETRF_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRF_AA_2STAGE computes the factorization of a real hermitian matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**T*T*U  or  A = L*T*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a hermitian band matrix with the
!&gt; bandwidth of NB (NB is internally selected and stored in TB( 1 ), and T is 
!&gt; LU factorized with partial pivoting).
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
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX array, dimension (MAX(1,LTB))
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= MAX(1,4*N), internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX workspace of size (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= MAX(1,N), internally used
!&gt;          to select NB such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine csytrf_aa_2stage (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CSYTRF_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYTRF_AA_2STAGE computes the factorization of a complex symmetric matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**T*T*U  or  A = L*T*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a complex symmetric band matrix with the
!&gt; bandwidth of NB (NB is internally selected and stored in TB( 1 ), and T is 
!&gt; LU factorized with partial pivoting).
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
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX array, dimension (LTB)
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= 4*N, internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX workspace of size LWORK
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= N, internally used to select NB
!&gt;          such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsytrf_aa_2stage (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYTRF_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRF_AA_2STAGE computes the factorization of a real symmetric matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**T*T*U  or  A = L*T*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a symmetric band matrix with the
!&gt; bandwidth of NB (NB is internally selected and stored in TB( 1 ), and T is 
!&gt; LU factorized with partial pivoting).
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
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is DOUBLE PRECISION array, dimension (MAX(1,LTB))
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= MAX(1,4*N), internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV2(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION workspace of size (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= MAX(1,N), internally used
!&gt;          to select NB such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssytrf_aa_2stage (character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYTRF_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRF_AA_2STAGE computes the factorization of a real symmetric matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**T*T*U  or  A = L*T*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a symmetric band matrix with the
!&gt; bandwidth of NB (NB is internally selected and stored in TB( 1 ), and T is 
!&gt; LU factorized with partial pivoting).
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
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is REAL array, dimension (LTB)
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= MAX(1,4*N), internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL workspace of size (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= MAX(1,N), internally used to
!&gt;          select NB such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhetrf_aa_2stage (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHETRF_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRF_AA_2STAGE computes the factorization of a double hermitian matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**H*T*U  or  A = L*T*L**H
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a hermitian band matrix with the
!&gt; bandwidth of NB (NB is internally selected and stored in TB( 1 ), and T is 
!&gt; LU factorized with partial pivoting).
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
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX*16 array, dimension (MAX(1,LTB))
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= MAX(1,4*N), internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 workspace of size (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= MAX(1,N), internally used to
!&gt;          select NB such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsytrf_aa_2stage (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tb, integer ltb, integer, dimension( * ) ipiv, integer, dimension( * ) ipiv2, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZSYTRF_AA_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYTRF_AA_2STAGE computes the factorization of a complex symmetric matrix A
!&gt; using the Aasen's algorithm.  The form of the factorization is
!&gt;
!&gt;    A = U**T*T*U  or  A = L*T*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and T is a complex symmetric band matrix with the
!&gt; bandwidth of NB (NB is internally selected and stored in TB( 1 ), and T is 
!&gt; LU factorized with partial pivoting).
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
!&gt;          On exit, L is stored below (or above) the subdiagonal blocks,
!&gt;          when UPLO  is 'L' (or 'U').
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TB</i></p>

<pre>!&gt;          TB is COMPLEX*16 array, dimension (LTB)
!&gt;          On exit, details of the LU factorization of the band matrix.
!&gt; </pre>
<p><i>LTB</i></p>

<pre>!&gt;          LTB is INTEGER
!&gt;          The size of the array TB. LTB &gt;= 4*N, internally
!&gt;          used to select NB such that LTB &gt;= (3*NB+1)*N.
!&gt;
!&gt;          If LTB = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of LTB, 
!&gt;          returns this value as the first entry of TB, and
!&gt;          no error message related to LTB is issued by XERBLA.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of A were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>IPIV2</i></p>

<pre>!&gt;          IPIV2 is INTEGER array, dimension (N)
!&gt;          On exit, it contains the details of the interchanges, i.e.,
!&gt;          the row and column k of T were interchanged with the
!&gt;          row and column IPIV(k).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 workspace of size LWORK
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The size of WORK. LWORK &gt;= N, internally used to select NB
!&gt;          such that LWORK &gt;= N*NB.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the WORK array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, band LU factorization failed on i-th column
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
