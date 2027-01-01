---
title: "heev(3)"
name: "heev"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heev/"
description: "heev – {he,sy}ev: eig, QR iteration"
---

<p>heev – {he,sy}ev: eig, QR iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cheev (jobz, uplo, n, a, lda, w, work, lwork, rwork, info) CHEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices subroutine dsyev (jobz, uplo, n, a, lda, w, work, lwork, info) DSYEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices subroutine ssyev (jobz, uplo, n, a, lda, w, work, lwork, info) SSYEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices subroutine zheev (jobz, uplo, n, a, lda, w, work, lwork, rwork, info) ZHEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cheev (character jobz, character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) w, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b> CHEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHEEV computes all eigenvalues and, optionally, eigenvectors of a
!&gt; complex Hermitian matrix A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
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

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;          On exit, if JOBZ = 'V', then if INFO = 0, A contains the
!&gt;          orthonormal eigenvectors of the matrix A.
!&gt;          If JOBZ = 'N', then on exit the lower triangle (if UPLO='L')
!&gt;          or the upper triangle (if UPLO='U') of A, including the
!&gt;          diagonal, is destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= max(1,2*N-1).
!&gt;          For optimal efficiency, LWORK &gt;= (NB+1)*N,
!&gt;          where NB is the blocksize for CHETRD returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (max(1, 3*N-2))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the algorithm failed to converge; i
!&gt;                off-diagonal elements of an intermediate tridiagonal
!&gt;                form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsyev (character jobz, character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) w, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DSYEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYEV computes all eigenvalues and, optionally, eigenvectors of a
!&gt; real symmetric matrix A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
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

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;          On exit, if JOBZ = 'V', then if INFO = 0, A contains the
!&gt;          orthonormal eigenvectors of the matrix A.
!&gt;          If JOBZ = 'N', then on exit the lower triangle (if UPLO='L')
!&gt;          or the upper triangle (if UPLO='U') of A, including the
!&gt;          diagonal, is destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= max(1,3*N-1).
!&gt;          For optimal efficiency, LWORK &gt;= (NB+2)*N,
!&gt;          where NB is the blocksize for DSYTRD returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the algorithm failed to converge; i
!&gt;                off-diagonal elements of an intermediate tridiagonal
!&gt;                form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssyev (character jobz, character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) w, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SSYEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYEV computes all eigenvalues and, optionally, eigenvectors of a
!&gt; real symmetric matrix A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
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

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;          On exit, if JOBZ = 'V', then if INFO = 0, A contains the
!&gt;          orthonormal eigenvectors of the matrix A.
!&gt;          If JOBZ = 'N', then on exit the lower triangle (if UPLO='L')
!&gt;          or the upper triangle (if UPLO='U') of A, including the
!&gt;          diagonal, is destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= max(1,3*N-1).
!&gt;          For optimal efficiency, LWORK &gt;= (NB+2)*N,
!&gt;          where NB is the blocksize for SSYTRD returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the algorithm failed to converge; i
!&gt;                off-diagonal elements of an intermediate tridiagonal
!&gt;                form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zheev (character jobz, character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) w, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZHEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHEEV computes all eigenvalues and, optionally, eigenvectors of a
!&gt; complex Hermitian matrix A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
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

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;          On exit, if JOBZ = 'V', then if INFO = 0, A contains the
!&gt;          orthonormal eigenvectors of the matrix A.
!&gt;          If JOBZ = 'N', then on exit the lower triangle (if UPLO='L')
!&gt;          or the upper triangle (if UPLO='U') of A, including the
!&gt;          diagonal, is destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= max(1,2*N-1).
!&gt;          For optimal efficiency, LWORK &gt;= (NB+1)*N,
!&gt;          where NB is the blocksize for ZHETRD returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (max(1, 3*N-2))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the algorithm failed to converge; i
!&gt;                off-diagonal elements of an intermediate tridiagonal
!&gt;                form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
