---
title: "hbev_2stage(3)"
name: "hbev_2stage"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hbev_2stage/"
description: "hbev_2stage – {hb,sb}ev_2stage: eig, QR iteration"
---

<p>hbev_2stage – {hb,sb}ev_2stage: eig, QR iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chbev_2stage (jobz, uplo, n, kd, ab, ldab, w, z, ldz, work, lwork, rwork, info) CHBEV_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine dsbev_2stage (jobz, uplo, n, kd, ab, ldab, w, z, ldz, work, lwork, info) DSBEV_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine ssbev_2stage (jobz, uplo, n, kd, ab, ldab, w, z, ldz, work, lwork, info) SSBEV_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine zhbev_2stage (jobz, uplo, n, kd, ab, ldab, w, z, ldz, work, lwork, rwork, info) ZHBEV_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine chbev_2stage (character jobz, character uplo, integer n, integer kd, complex, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b> CHBEV_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHBEV_2STAGE computes all the eigenvalues and, optionally, eigenvectors of
!&gt; a complex Hermitian band matrix A using the 2stage technique for
!&gt; the reduction to tridiagonal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;                  Not available in this release.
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

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, AB is overwritten by values generated during the
!&gt;          reduction to tridiagonal form.  If UPLO = 'U', the first
!&gt;          superdiagonal and the diagonal of the tridiagonal matrix T
!&gt;          are returned in rows KD and KD+1 of AB, and if UPLO = 'L',
!&gt;          the diagonal and first subdiagonal of T are returned in the
!&gt;          first two rows of AB.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD + 1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the orthonormal
!&gt;          eigenvectors of the matrix A, with the i-th column of Z
!&gt;          holding the eigenvector associated with W(i).
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension LWORK
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK. LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be queried.
!&gt;                                   LWORK = MAX(1, dimension) where
!&gt;                                   dimension = (2KD+1)*N + KD*NTHREADS
!&gt;                                   where KD is the size of the band.
!&gt;                                   NTHREADS is the number of threads used when
!&gt;                                   openMP compilation is enabled, otherwise =1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be queried. Not yet available.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (max(1,3*N-2))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the algorithm failed to converge; i
!&gt;                off-diagonal elements of an intermediate tridiagonal
!&gt;                form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  All details about the 2stage techniques are available in:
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
!&gt; </pre> <h3>subroutine dsbev_2stage (character jobz, character uplo, integer n, integer kd, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DSBEV_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSBEV_2STAGE computes all the eigenvalues and, optionally, eigenvectors of
!&gt; a real symmetric band matrix A using the 2stage technique for
!&gt; the reduction to tridiagonal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;                  Not available in this release.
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

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, AB is overwritten by values generated during the
!&gt;          reduction to tridiagonal form.  If UPLO = 'U', the first
!&gt;          superdiagonal and the diagonal of the tridiagonal matrix T
!&gt;          are returned in rows KD and KD+1 of AB, and if UPLO = 'L',
!&gt;          the diagonal and first subdiagonal of T are returned in the
!&gt;          first two rows of AB.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD + 1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the orthonormal
!&gt;          eigenvectors of the matrix A, with the i-th column of Z
!&gt;          holding the eigenvector associated with W(i).
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension LWORK
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK. LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be queried.
!&gt;                                   LWORK = MAX(1, dimension) where
!&gt;                                   dimension = (2KD+1)*N + KD*NTHREADS + N
!&gt;                                   where KD is the size of the band.
!&gt;                                   NTHREADS is the number of threads used when
!&gt;                                   openMP compilation is enabled, otherwise =1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be queried. Not yet available.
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  All details about the 2stage techniques are available in:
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
!&gt; </pre> <h3>subroutine ssbev_2stage (character jobz, character uplo, integer n, integer kd, real, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SSBEV_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSBEV_2STAGE computes all the eigenvalues and, optionally, eigenvectors of
!&gt; a real symmetric band matrix A using the 2stage technique for
!&gt; the reduction to tridiagonal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;                  Not available in this release.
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

<pre>!&gt;          AB is REAL array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, AB is overwritten by values generated during the
!&gt;          reduction to tridiagonal form.  If UPLO = 'U', the first
!&gt;          superdiagonal and the diagonal of the tridiagonal matrix T
!&gt;          are returned in rows KD and KD+1 of AB, and if UPLO = 'L',
!&gt;          the diagonal and first subdiagonal of T are returned in the
!&gt;          first two rows of AB.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD + 1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the orthonormal
!&gt;          eigenvectors of the matrix A, with the i-th column of Z
!&gt;          holding the eigenvector associated with W(i).
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension LWORK
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK. LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be queried.
!&gt;                                   LWORK = MAX(1, dimension) where
!&gt;                                   dimension = (2KD+1)*N + KD*NTHREADS + N
!&gt;                                   where KD is the size of the band.
!&gt;                                   NTHREADS is the number of threads used when
!&gt;                                   openMP compilation is enabled, otherwise =1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be queried. Not yet available.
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  All details about the 2stage techniques are available in:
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
!&gt; </pre> <h3>subroutine zhbev_2stage (character jobz, character uplo, integer n, integer kd, complex*16, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZHBEV_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHBEV_2STAGE computes all the eigenvalues and, optionally, eigenvectors of
!&gt; a complex Hermitian band matrix A using the 2stage technique for
!&gt; the reduction to tridiagonal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;                  Not available in this release.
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

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, AB is overwritten by values generated during the
!&gt;          reduction to tridiagonal form.  If UPLO = 'U', the first
!&gt;          superdiagonal and the diagonal of the tridiagonal matrix T
!&gt;          are returned in rows KD and KD+1 of AB, and if UPLO = 'L',
!&gt;          the diagonal and first subdiagonal of T are returned in the
!&gt;          first two rows of AB.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD + 1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the orthonormal
!&gt;          eigenvectors of the matrix A, with the i-th column of Z
!&gt;          holding the eigenvector associated with W(i).
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension LWORK
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK. LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be queried.
!&gt;                                   LWORK = MAX(1, dimension) where
!&gt;                                   dimension = (2KD+1)*N + KD*NTHREADS
!&gt;                                   where KD is the size of the band.
!&gt;                                   NTHREADS is the number of threads used when
!&gt;                                   openMP compilation is enabled, otherwise =1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be queried. Not yet available.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (max(1,3*N-2))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the algorithm failed to converge; i
!&gt;                off-diagonal elements of an intermediate tridiagonal
!&gt;                form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  All details about the 2stage techniques are available in:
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
