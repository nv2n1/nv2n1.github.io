---
title: "hetrd_2stage(3)"
name: "hetrd_2stage"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetrd_2stage/"
description: "hetrd_2stage – {he,sy}trd_2stage: reduction to tridiagonal, 2-stage"
---

<p>hetrd_2stage – {he,sy}trd_2stage: reduction to tridiagonal, 2-stage</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetrd_2stage (vect, uplo, n, a, lda, d, e, tau, hous2, lhous2, work, lwork, info) CHETRD_2STAGE subroutine dsytrd_2stage (vect, uplo, n, a, lda, d, e, tau, hous2, lhous2, work, lwork, info) DSYTRD_2STAGE subroutine ssytrd_2stage (vect, uplo, n, a, lda, d, e, tau, hous2, lhous2, work, lwork, info) SSYTRD_2STAGE subroutine zhetrd_2stage (vect, uplo, n, a, lda, d, e, tau, hous2, lhous2, work, lwork, info) ZHETRD_2STAGE</p> <h2>Function Documentation</h2> <h3>subroutine chetrd_2stage (character vect, character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( * ) tau, complex, dimension( * ) hous2, integer lhous2, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHETRD_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRD_2STAGE reduces a complex Hermitian matrix A to real symmetric
!&gt; tridiagonal form T by a unitary similarity transformation:
!&gt; Q1**H Q2**H* A * Q2 * Q1 = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  No need for the Housholder representation,
!&gt;                  in particular for the second stage (Band to
!&gt;                  tridiagonal) and thus LHOUS2 is of size max(1, 4*N);
!&gt;          = 'V':  the Householder representation is needed to
!&gt;                  either generate Q1 Q2 or to apply Q1 Q2,
!&gt;                  then LHOUS2 is to be queried and computed.
!&gt;                  (NOT AVAILABLE IN THIS RELEASE).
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

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the band superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          internal band-diagonal matrix AB, and the elements above
!&gt;          the KD superdiagonal, with the array TAU, represent the unitary
!&gt;          matrix Q1 as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and band subdiagonal of A are over-
!&gt;          written by the corresponding elements of the internal band-diagonal
!&gt;          matrix AB, and the elements below the KD subdiagonal, with
!&gt;          the array TAU, represent the unitary matrix Q1 as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (N-KD)
!&gt;          The scalar factors of the elementary reflectors of
!&gt;          the first stage (see Further Details).
!&gt; </pre>
<p><i>HOUS2</i></p>

<pre>!&gt;          HOUS2 is COMPLEX array, dimension (MAX(1,LHOUS2))
!&gt;          Stores the Householder representation of the stage2
!&gt;          band to tridiagonal.
!&gt; </pre>
<p><i>LHOUS2</i></p>

<pre>!&gt;          LHOUS2 is INTEGER
!&gt;          The dimension of the array HOUS2.
!&gt;          LHOUS2 &gt;= 1.
!&gt;
!&gt;          If LWORK = -1, or LHOUS2=-1,
!&gt;          then a query is assumed; the routine
!&gt;          only calculates the optimal size of the HOUS2 array, returns
!&gt;          this value as the first entry of the HOUS2 array, and no error
!&gt;          message related to LHOUS2 is issued by XERBLA.
!&gt;          If VECT='N', LHOUS2 = max(1, 4*n);
!&gt;          if VECT='V', option not yet available.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK = MAX(1, dimension).
!&gt;
!&gt;          If LWORK = -1, or LHOUS2 = -1,
!&gt;          then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK = MAX(1, dimension) where
!&gt;          dimension   = max(stage1,stage2) + (KD+1)*N
!&gt;                      = N*KD + N*max(KD+1,FACTOPTNB)
!&gt;                        + max(2*KD*KD, KD*NTHREADS)
!&gt;                        + (KD+1)*N
!&gt;          where KD is the blocking size of the reduction,
!&gt;          FACTOPTNB is the blocking used by the QR or LQ
!&gt;          algorithm, usually FACTOPTNB=128 is a good choice
!&gt;          NTHREADS is the number of threads used when
!&gt;          openMP compilation is enabled, otherwise =1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h3>subroutine dsytrd_2stage (character vect, character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) tau, double precision, dimension( * ) hous2, integer lhous2, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYTRD_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRD_2STAGE reduces a real symmetric matrix A to real symmetric
!&gt; tridiagonal form T by a orthogonal similarity transformation:
!&gt; Q1**T Q2**T* A * Q2 * Q1 = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  No need for the Housholder representation,
!&gt;                  in particular for the second stage (Band to
!&gt;                  tridiagonal) and thus LHOUS2 is of size max(1, 4*N);
!&gt;          = 'V':  the Householder representation is needed to
!&gt;                  either generate Q1 Q2 or to apply Q1 Q2,
!&gt;                  then LHOUS2 is to be queried and computed.
!&gt;                  (NOT AVAILABLE IN THIS RELEASE).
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

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the band superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          internal band-diagonal matrix AB, and the elements above
!&gt;          the KD superdiagonal, with the array TAU, represent the orthogonal
!&gt;          matrix Q1 as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and band subdiagonal of A are over-
!&gt;          written by the corresponding elements of the internal band-diagonal
!&gt;          matrix AB, and the elements below the KD subdiagonal, with
!&gt;          the array TAU, represent the orthogonal matrix Q1 as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (N-KD)
!&gt;          The scalar factors of the elementary reflectors of
!&gt;          the first stage (see Further Details).
!&gt; </pre>
<p><i>HOUS2</i></p>

<pre>!&gt;          HOUS2 is DOUBLE PRECISION array, dimension (MAX(1,LHOUS2))
!&gt;          Stores the Householder representation of the stage2
!&gt;          band to tridiagonal.
!&gt; </pre>
<p><i>LHOUS2</i></p>

<pre>!&gt;          LHOUS2 is INTEGER
!&gt;          The dimension of the array HOUS2.
!&gt;          LHOUS2 &gt;= 1.
!&gt;
!&gt;          If LWORK = -1, or LHOUS2 = -1,
!&gt;          then a query is assumed; the routine
!&gt;          only calculates the optimal size of the HOUS2 array, returns
!&gt;          this value as the first entry of the HOUS2 array, and no error
!&gt;          message related to LHOUS2 is issued by XERBLA.
!&gt;          If VECT='N', LHOUS2 = max(1, 4*n);
!&gt;          if VECT='V', option not yet available.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK = MAX(1, dimension).
!&gt;
!&gt;          If LWORK = -1, or LHOUS2 = -1,
!&gt;          then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK = MAX(1, dimension) where
!&gt;          dimension   = max(stage1,stage2) + (KD+1)*N
!&gt;                      = N*KD + N*max(KD+1,FACTOPTNB)
!&gt;                        + max(2*KD*KD, KD*NTHREADS)
!&gt;                        + (KD+1)*N
!&gt;          where KD is the blocking size of the reduction,
!&gt;          FACTOPTNB is the blocking used by the QR or LQ
!&gt;          algorithm, usually FACTOPTNB=128 is a good choice
!&gt;          NTHREADS is the number of threads used when
!&gt;          openMP compilation is enabled, otherwise =1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h3>subroutine ssytrd_2stage (character vect, character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) tau, real, dimension( * ) hous2, integer lhous2, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYTRD_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRD_2STAGE reduces a real symmetric matrix A to real symmetric
!&gt; tridiagonal form T by a orthogonal similarity transformation:
!&gt; Q1**T Q2**T* A * Q2 * Q1 = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  No need for the Housholder representation,
!&gt;                  in particular for the second stage (Band to
!&gt;                  tridiagonal) and thus LHOUS2 is of size max(1, 4*N);
!&gt;          = 'V':  the Householder representation is needed to
!&gt;                  either generate Q1 Q2 or to apply Q1 Q2,
!&gt;                  then LHOUS2 is to be queried and computed.
!&gt;                  (NOT AVAILABLE IN THIS RELEASE).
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

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the band superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          internal band-diagonal matrix AB, and the elements above
!&gt;          the KD superdiagonal, with the array TAU, represent the orthogonal
!&gt;          matrix Q1 as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and band subdiagonal of A are over-
!&gt;          written by the corresponding elements of the internal band-diagonal
!&gt;          matrix AB, and the elements below the KD subdiagonal, with
!&gt;          the array TAU, represent the orthogonal matrix Q1 as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (N-KD)
!&gt;          The scalar factors of the elementary reflectors of
!&gt;          the first stage (see Further Details).
!&gt; </pre>
<p><i>HOUS2</i></p>

<pre>!&gt;          HOUS2 is REAL array, dimension (MAX(1,LHOUS2))
!&gt;          Stores the Householder representation of the stage2
!&gt;          band to tridiagonal.
!&gt; </pre>
<p><i>LHOUS2</i></p>

<pre>!&gt;          LHOUS2 is INTEGER
!&gt;          The dimension of the array HOUS2.
!&gt;          LHOUS2 &gt;= 1.
!&gt;
!&gt;          If LWORK = -1, or LHOUS2 = -1,
!&gt;          then a query is assumed; the routine
!&gt;          only calculates the optimal size of the HOUS2 array, returns
!&gt;          this value as the first entry of the HOUS2 array, and no error
!&gt;          message related to LHOUS2 is issued by XERBLA.
!&gt;          If VECT='N', LHOUS2 = max(1, 4*n);
!&gt;          if VECT='V', option not yet available.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK = MAX(1, dimension).
!&gt;
!&gt;          If LWORK = -1, or LHOUS2 = -1,
!&gt;          then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK = MAX(1, dimension) where
!&gt;          dimension   = max(stage1,stage2) + (KD+1)*N
!&gt;                      = N*KD + N*max(KD+1,FACTOPTNB)
!&gt;                        + max(2*KD*KD, KD*NTHREADS)
!&gt;                        + (KD+1)*N
!&gt;          where KD is the blocking size of the reduction,
!&gt;          FACTOPTNB is the blocking used by the QR or LQ
!&gt;          algorithm, usually FACTOPTNB=128 is a good choice
!&gt;          NTHREADS is the number of threads used when
!&gt;          openMP compilation is enabled, otherwise =1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h3>subroutine zhetrd_2stage (character vect, character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( * ) tau, complex*16, dimension( * ) hous2, integer lhous2, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHETRD_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRD_2STAGE reduces a complex Hermitian matrix A to real symmetric
!&gt; tridiagonal form T by a unitary similarity transformation:
!&gt; Q1**H Q2**H* A * Q2 * Q1 = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  No need for the Housholder representation,
!&gt;                  in particular for the second stage (Band to
!&gt;                  tridiagonal) and thus LHOUS2 is of size max(1, 4*N);
!&gt;          = 'V':  the Householder representation is needed to
!&gt;                  either generate Q1 Q2 or to apply Q1 Q2,
!&gt;                  then LHOUS2 is to be queried and computed.
!&gt;                  (NOT AVAILABLE IN THIS RELEASE).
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

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the band superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          internal band-diagonal matrix AB, and the elements above
!&gt;          the KD superdiagonal, with the array TAU, represent the unitary
!&gt;          matrix Q1 as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and band subdiagonal of A are over-
!&gt;          written by the corresponding elements of the internal band-diagonal
!&gt;          matrix AB, and the elements below the KD subdiagonal, with
!&gt;          the array TAU, represent the unitary matrix Q1 as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (N-KD)
!&gt;          The scalar factors of the elementary reflectors of
!&gt;          the first stage (see Further Details).
!&gt; </pre>
<p><i>HOUS2</i></p>

<pre>!&gt;          HOUS2 is COMPLEX*16 array, dimension (MAX(1,LHOUS2))
!&gt;          Stores the Householder representation of the stage2
!&gt;          band to tridiagonal.
!&gt; </pre>
<p><i>LHOUS2</i></p>

<pre>!&gt;          LHOUS2 is INTEGER
!&gt;          The dimension of the array HOUS2.
!&gt;          LHOUS2 &gt;= 1.
!&gt;
!&gt;          If LWORK = -1, or LHOUS2 = -1,
!&gt;          then a query is assumed; the routine
!&gt;          only calculates the optimal size of the HOUS2 array, returns
!&gt;          this value as the first entry of the HOUS2 array, and no error
!&gt;          message related to LHOUS2 is issued by XERBLA.
!&gt;          If VECT='N', LHOUS2 = max(1, 4*n);
!&gt;          if VECT='V', option not yet available.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK = MAX(1, dimension).
!&gt;
!&gt;          If LWORK = -1, or LHOUS2 = -1,
!&gt;          then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK = MAX(1, dimension) where
!&gt;          dimension   = max(stage1,stage2) + (KD+1)*N
!&gt;                      = N*KD + N*max(KD+1,FACTOPTNB)
!&gt;                        + max(2*KD*KD, KD*NTHREADS)
!&gt;                        + (KD+1)*N
!&gt;          where KD is the blocking size of the reduction,
!&gt;          FACTOPTNB is the blocking used by the QR or LQ
!&gt;          algorithm, usually FACTOPTNB=128 is a good choice
!&gt;          NTHREADS is the number of threads used when
!&gt;          openMP compilation is enabled, otherwise =1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
