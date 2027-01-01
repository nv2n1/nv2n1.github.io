---
title: "hetrd_hb2st(3)"
name: "hetrd_hb2st"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetrd_hb2st/"
description: "hetrd_hb2st – {he,sy}trd_hb2st: band to tridiagonal (2nd stage)"
---

<p>hetrd_hb2st – {he,sy}trd_hb2st: band to tridiagonal (2nd stage)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetrd_hb2st (stage1, vect, uplo, n, kd, ab, ldab, d, e, hous, lhous, work, lwork, info) CHETRD_HB2ST reduces a complex Hermitian band matrix A to real symmetric tridiagonal form T subroutine dsytrd_sb2st (stage1, vect, uplo, n, kd, ab, ldab, d, e, hous, lhous, work, lwork, info) DSYTRD_SB2ST reduces a real symmetric band matrix A to real symmetric tridiagonal form T subroutine ssytrd_sb2st (stage1, vect, uplo, n, kd, ab, ldab, d, e, hous, lhous, work, lwork, info) SSYTRD_SB2ST reduces a real symmetric band matrix A to real symmetric tridiagonal form T subroutine zhetrd_hb2st (stage1, vect, uplo, n, kd, ab, ldab, d, e, hous, lhous, work, lwork, info) ZHETRD_HB2ST reduces a complex Hermitian band matrix A to real symmetric tridiagonal form T</p> <h2>Function Documentation</h2> <h3>subroutine chetrd_hb2st (character stage1, character vect, character uplo, integer n, integer kd, complex, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( * ) hous, integer lhous, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHETRD_HB2ST</b> reduces a complex Hermitian band matrix A to real symmetric tridiagonal form T</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRD_HB2ST reduces a complex Hermitian band matrix A to real symmetric
!&gt; tridiagonal form T by a unitary similarity transformation:
!&gt; Q**H * A * Q = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>STAGE1</i></p>
<pre>!&gt;          STAGE1 is CHARACTER*1
!&gt;          = 'N':  : to mention that the stage 1 of the reduction
!&gt;                  from dense to band using the chetrd_he2hb routine
!&gt;                  was not called before this routine to reproduce AB.
!&gt;                  In other term this routine is called as standalone.
!&gt;          = 'Y':  : to mention that the stage 1 of the
!&gt;                  reduction from dense to band using the chetrd_he2hb
!&gt;                  routine has been called to produce AB (e.g., AB is
!&gt;                  the output of chetrd_he2hb.
!&gt; </pre>
<p><i>VECT</i></p>

<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  No need for the Housholder representation,
!&gt;                  and thus LHOUS is of size max(1, 4*N);
!&gt;          = 'V':  the Householder representation is needed to
!&gt;                  either generate or to apply Q later on,
!&gt;                  then LHOUS is to be queried and computed.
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
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          On exit, the diagonal elements of AB are overwritten by the
!&gt;          diagonal elements of the tridiagonal matrix T; if KD &gt; 0, the
!&gt;          elements on the first superdiagonal (if UPLO = 'U') or the
!&gt;          first subdiagonal (if UPLO = 'L') are overwritten by the
!&gt;          off-diagonal elements of T; the rest of AB is overwritten by
!&gt;          values generated during the reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = T(i,i+1) if UPLO = 'U'; E(i) = T(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>HOUS</i></p>

<pre>!&gt;          HOUS is COMPLEX array, dimension (MAX(1,LHOUS))
!&gt;          Stores the Householder representation.
!&gt; </pre>
<p><i>LHOUS</i></p>

<pre>!&gt;          LHOUS is INTEGER
!&gt;          The dimension of the array HOUS.
!&gt;          If N = 0 or KD &lt;= 1, LHOUS &gt;= 1, else LHOUS = MAX(1, dimension).
!&gt;
!&gt;          If LWORK = -1, or LHOUS = -1,
!&gt;          then a query is assumed; the routine
!&gt;          only calculates the optimal size of the HOUS array, returns
!&gt;          this value as the first entry of the HOUS array, and no error
!&gt;          message related to LHOUS is issued by XERBLA.
!&gt;          LHOUS = MAX(1, dimension) where
!&gt;          dimension = 4*N if VECT='N'
!&gt;          not available now if VECT='H'
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0 or KD &lt;= 1, LWORK &gt;= 1, else LWORK = MAX(1, dimension).
!&gt;
!&gt;          If LWORK = -1, or LHOUS = -1,
!&gt;          then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK = MAX(1, dimension) where
!&gt;          dimension   = (2KD+1)*N + KD*NTHREADS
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
!&gt; </pre> <h3>subroutine dsytrd_sb2st (character stage1, character vect, character uplo, integer n, integer kd, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) hous, integer lhous, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYTRD_SB2ST</b> reduces a real symmetric band matrix A to real symmetric tridiagonal form T</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRD_SB2ST reduces a real symmetric band matrix A to real symmetric
!&gt; tridiagonal form T by a orthogonal similarity transformation:
!&gt; Q**T * A * Q = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>STAGE1</i></p>
<pre>!&gt;          STAGE1 is CHARACTER*1
!&gt;          = 'N':  : to mention that the stage 1 of the reduction
!&gt;                  from dense to band using the dsytrd_sy2sb routine
!&gt;                  was not called before this routine to reproduce AB.
!&gt;                  In other term this routine is called as standalone.
!&gt;          = 'Y':  : to mention that the stage 1 of the
!&gt;                  reduction from dense to band using the dsytrd_sy2sb
!&gt;                  routine has been called to produce AB (e.g., AB is
!&gt;                  the output of dsytrd_sy2sb.
!&gt; </pre>
<p><i>VECT</i></p>

<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  No need for the Housholder representation,
!&gt;                  and thus LHOUS is of size max(1, 4*N);
!&gt;          = 'V':  the Householder representation is needed to
!&gt;                  either generate or to apply Q later on,
!&gt;                  then LHOUS is to be queried and computed.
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
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          On exit, the diagonal elements of AB are overwritten by the
!&gt;          diagonal elements of the tridiagonal matrix T; if KD &gt; 0, the
!&gt;          elements on the first superdiagonal (if UPLO = 'U') or the
!&gt;          first subdiagonal (if UPLO = 'L') are overwritten by the
!&gt;          off-diagonal elements of T; the rest of AB is overwritten by
!&gt;          values generated during the reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = T(i,i+1) if UPLO = 'U'; E(i) = T(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>HOUS</i></p>

<pre>!&gt;          HOUS is DOUBLE PRECISION array, dimension (MAX(1,LHOUS))
!&gt;          Stores the Householder representation.
!&gt; </pre>
<p><i>LHOUS</i></p>

<pre>!&gt;          LHOUS is INTEGER
!&gt;          The dimension of the array HOUS.
!&gt;          If N = 0 or KD &lt;= 1, LHOUS &gt;= 1, else LHOUS = MAX(1, dimension).
!&gt;
!&gt;          If LWORK = -1, or LHOUS = -1,
!&gt;          then a query is assumed; the routine
!&gt;          only calculates the optimal size of the HOUS array, returns
!&gt;          this value as the first entry of the HOUS array, and no error
!&gt;          message related to LHOUS is issued by XERBLA.
!&gt;          LHOUS = MAX(1, dimension) where
!&gt;          dimension = 4*N if VECT='N'
!&gt;          not available now if VECT='H'
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0 or KD &lt;= 1, LWORK &gt;= 1, else LWORK = MAX(1, dimension).
!&gt;
!&gt;          If LWORK = -1, or LHOUS = -1,
!&gt;          then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK = MAX(1, dimension) where
!&gt;          dimension   = (2KD+1)*N + KD*NTHREADS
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
!&gt; </pre> <h3>subroutine ssytrd_sb2st (character stage1, character vect, character uplo, integer n, integer kd, real, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) hous, integer lhous, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYTRD_SB2ST</b> reduces a real symmetric band matrix A to real symmetric tridiagonal form T</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRD_SB2ST reduces a real symmetric band matrix A to real symmetric
!&gt; tridiagonal form T by a orthogonal similarity transformation:
!&gt; Q**T * A * Q = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>STAGE1</i></p>
<pre>!&gt;          STAGE1 is CHARACTER*1
!&gt;          = 'N':  : to mention that the stage 1 of the reduction
!&gt;                  from dense to band using the ssytrd_sy2sb routine
!&gt;                  was not called before this routine to reproduce AB.
!&gt;                  In other term this routine is called as standalone.
!&gt;          = 'Y':  : to mention that the stage 1 of the
!&gt;                  reduction from dense to band using the ssytrd_sy2sb
!&gt;                  routine has been called to produce AB (e.g., AB is
!&gt;                  the output of ssytrd_sy2sb.
!&gt; </pre>
<p><i>VECT</i></p>

<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  No need for the Housholder representation,
!&gt;                  and thus LHOUS is of size max(1, 4*N);
!&gt;          = 'V':  the Householder representation is needed to
!&gt;                  either generate or to apply Q later on,
!&gt;                  then LHOUS is to be queried and computed.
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
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          On exit, the diagonal elements of AB are overwritten by the
!&gt;          diagonal elements of the tridiagonal matrix T; if KD &gt; 0, the
!&gt;          elements on the first superdiagonal (if UPLO = 'U') or the
!&gt;          first subdiagonal (if UPLO = 'L') are overwritten by the
!&gt;          off-diagonal elements of T; the rest of AB is overwritten by
!&gt;          values generated during the reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = T(i,i+1) if UPLO = 'U'; E(i) = T(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>HOUS</i></p>

<pre>!&gt;          HOUS is REAL array, dimension (MAX(1,LHOUS))
!&gt;          Stores the Householder representation.
!&gt; </pre>
<p><i>LHOUS</i></p>

<pre>!&gt;          LHOUS is INTEGER
!&gt;          The dimension of the array HOUS.
!&gt;          If N = 0 or KD &lt;= 1, LHOUS &gt;= 1, else LHOUS = MAX(1, dimension)
!&gt;
!&gt;          If LWORK = -1, or LHOUS = -1,
!&gt;          then a query is assumed; the routine
!&gt;          only calculates the optimal size of the HOUS array, returns
!&gt;          this value as the first entry of the HOUS array, and no error
!&gt;          message related to LHOUS is issued by XERBLA.
!&gt;          LHOUS = MAX(1, dimension) where
!&gt;          dimension = 4*N if VECT='N'
!&gt;          not available now if VECT='H'
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          IF N = 0 or KD &lt;= 1, LWORK &gt;= 1, else LWORK = MAX(1, dimension)
!&gt;
!&gt;          If LWORK = -1, or LHOUS = -1,
!&gt;          then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK = MAX(1, dimension) where
!&gt;          dimension   = (2KD+1)*N + KD*NTHREADS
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
!&gt; </pre> <h3>subroutine zhetrd_hb2st (character stage1, character vect, character uplo, integer n, integer kd, complex*16, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( * ) hous, integer lhous, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHETRD_HB2ST</b> reduces a complex Hermitian band matrix A to real symmetric tridiagonal form T</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRD_HB2ST reduces a complex Hermitian band matrix A to real symmetric
!&gt; tridiagonal form T by a unitary similarity transformation:
!&gt; Q**H * A * Q = T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>STAGE1</i></p>
<pre>!&gt;          STAGE1 is CHARACTER*1
!&gt;          = 'N':  : to mention that the stage 1 of the reduction
!&gt;                  from dense to band using the zhetrd_he2hb routine
!&gt;                  was not called before this routine to reproduce AB.
!&gt;                  In other term this routine is called as standalone.
!&gt;          = 'Y':  : to mention that the stage 1 of the
!&gt;                  reduction from dense to band using the zhetrd_he2hb
!&gt;                  routine has been called to produce AB (e.g., AB is
!&gt;                  the output of zhetrd_he2hb.
!&gt; </pre>
<p><i>VECT</i></p>

<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  No need for the Housholder representation,
!&gt;                  and thus LHOUS is of size max(1, 4*N);
!&gt;          = 'V':  the Householder representation is needed to
!&gt;                  either generate or to apply Q later on,
!&gt;                  then LHOUS is to be queried and computed.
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
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;          On exit, the diagonal elements of AB are overwritten by the
!&gt;          diagonal elements of the tridiagonal matrix T; if KD &gt; 0, the
!&gt;          elements on the first superdiagonal (if UPLO = 'U') or the
!&gt;          first subdiagonal (if UPLO = 'L') are overwritten by the
!&gt;          off-diagonal elements of T; the rest of AB is overwritten by
!&gt;          values generated during the reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The off-diagonal elements of the tridiagonal matrix T:
!&gt;          E(i) = T(i,i+1) if UPLO = 'U'; E(i) = T(i+1,i) if UPLO = 'L'.
!&gt; </pre>
<p><i>HOUS</i></p>

<pre>!&gt;          HOUS is COMPLEX*16 array, dimension (MAX(1,LHOUS))
!&gt;          Stores the Householder representation.
!&gt; </pre>
<p><i>LHOUS</i></p>

<pre>!&gt;          LHOUS is INTEGER
!&gt;          The dimension of the array HOUS.
!&gt;          If N = 0 or KD &lt;= 1, LHOUS &gt;= 1, else LHOUS = MAX(1, dimension).
!&gt;
!&gt;          If LWORK = -1, or LHOUS = -1,
!&gt;          then a query is assumed; the routine
!&gt;          only calculates the optimal size of the HOUS array, returns
!&gt;          this value as the first entry of the HOUS array, and no error
!&gt;          message related to LHOUS is issued by XERBLA.
!&gt;          LHOUS = MAX(1, dimension) where
!&gt;          dimension = 4*N if VECT='N'
!&gt;          not available now if VECT='H'
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0 or KD &lt;= 1, LWORK &gt;= 1, else LWORK = MAX(1, dimension).
!&gt;
!&gt;          If LWORK = -1, or LHOUS = -1,
!&gt;          then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK = MAX(1, dimension) where
!&gt;          dimension   = (2KD+1)*N + KD*NTHREADS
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
