---
title: "hbevx_2stage(3)"
name: "hbevx_2stage"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hbevx_2stage/"
description: "hbevx_2stage – {hb,sb}evx_2stage: eig, bisection"
---

<p>hbevx_2stage – {hb,sb}evx_2stage: eig, bisection</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chbevx_2stage (jobz, range, uplo, n, kd, ab, ldab, q, ldq, vl, vu, il, iu, abstol, m, w, z, ldz, work, lwork, rwork, iwork, ifail, info) CHBEVX_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine dsbevx_2stage (jobz, range, uplo, n, kd, ab, ldab, q, ldq, vl, vu, il, iu, abstol, m, w, z, ldz, work, lwork, iwork, ifail, info) DSBEVX_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine ssbevx_2stage (jobz, range, uplo, n, kd, ab, ldab, q, ldq, vl, vu, il, iu, abstol, m, w, z, ldz, work, lwork, iwork, ifail, info) SSBEVX_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine zhbevx_2stage (jobz, range, uplo, n, kd, ab, ldab, q, ldq, vl, vu, il, iu, abstol, m, w, z, ldz, work, lwork, rwork, iwork, ifail, info) ZHBEVX_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine chbevx_2stage (character jobz, character range, character uplo, integer n, integer kd, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldq, * ) q, integer ldq, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b> CHBEVX_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHBEVX_2STAGE computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a complex Hermitian band matrix A using the 2stage technique for
!&gt; the reduction to tridiagonal.  Eigenvalues and eigenvectors
!&gt; can be selected by specifying either a range of values or a range of
!&gt; indices for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;                  Not available in this release.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found;
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found;
!&gt;          = 'I': the IL-th through IU-th eigenvalues will be found.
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
!&gt;          reduction to tridiagonal form.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD + 1.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ, N)
!&gt;          If JOBZ = 'V', the N-by-N unitary matrix used in the
!&gt;                          reduction to tridiagonal form.
!&gt;          If JOBZ = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  If JOBZ = 'V', then
!&gt;          LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is REAL
!&gt;          The absolute error tolerance for the eigenvalues.
!&gt;          An approximate eigenvalue is accepted as converged
!&gt;          when it is determined to lie in an interval [a,b]
!&gt;          of width less than or equal to
!&gt;
!&gt;                  ABSTOL + EPS *   max( |a|,|b| ) ,
!&gt;
!&gt;          where EPS is the machine precision.  If ABSTOL is less than
!&gt;          or equal to zero, then  EPS*|T|  will be used in its place,
!&gt;          where |T| is the 1-norm of the tridiagonal matrix obtained
!&gt;          by reducing AB to tridiagonal form.
!&gt;
!&gt;          Eigenvalues will be computed most accurately when ABSTOL is
!&gt;          set to twice the underflow threshold 2*SLAMCH('S'), not zero.
!&gt;          If this routine returns with INFO&gt;0, indicating that some
!&gt;          eigenvectors did not converge, try setting ABSTOL to
!&gt;          2*SLAMCH('S').
!&gt;
!&gt;          See  by Demmel and
!&gt;          Kahan, LAPACK Working Note #3.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The total number of eigenvalues found.  0 &lt;= M &lt;= N.
!&gt;          If RANGE = 'A', M = N, and if RANGE = 'I', M = IU-IL+1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          The first M elements contain the selected eigenvalues in
!&gt;          ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, max(1,M))
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          If an eigenvector fails to converge, then that column of Z
!&gt;          contains the latest approximation to the eigenvector, and the
!&gt;          index of the eigenvector is returned in IFAIL.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of M
!&gt;          is not known in advance and an upper bound must be used.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (LWORK)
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

<pre>!&gt;          RWORK is REAL array, dimension (7*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (5*N)
!&gt; </pre>
<p><i>IFAIL</i></p>

<pre>!&gt;          IFAIL is INTEGER array, dimension (N)
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M elements of
!&gt;          IFAIL are zero.  If INFO &gt; 0, then IFAIL contains the
!&gt;          indices of the eigenvectors that failed to converge.
!&gt;          If JOBZ = 'N', then IFAIL is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, then i eigenvectors failed to converge.
!&gt;                Their indices are stored in array IFAIL.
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
!&gt; </pre> <h3>subroutine dsbevx_2stage (character jobz, character range, character uplo, integer n, integer kd, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( ldq, * ) q, integer ldq, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b> DSBEVX_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSBEVX_2STAGE computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric band matrix A using the 2stage technique for
!&gt; the reduction to tridiagonal. Eigenvalues and eigenvectors can
!&gt; be selected by specifying either a range of values or a range of
!&gt; indices for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;                  Not available in this release.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found;
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found;
!&gt;          = 'I': the IL-th through IU-th eigenvalues will be found.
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
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ, N)
!&gt;          If JOBZ = 'V', the N-by-N orthogonal matrix used in the
!&gt;                         reduction to tridiagonal form.
!&gt;          If JOBZ = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  If JOBZ = 'V', then
!&gt;          LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is DOUBLE PRECISION
!&gt;          The absolute error tolerance for the eigenvalues.
!&gt;          An approximate eigenvalue is accepted as converged
!&gt;          when it is determined to lie in an interval [a,b]
!&gt;          of width less than or equal to
!&gt;
!&gt;                  ABSTOL + EPS *   max( |a|,|b| ) ,
!&gt;
!&gt;          where EPS is the machine precision.  If ABSTOL is less than
!&gt;          or equal to zero, then  EPS*|T|  will be used in its place,
!&gt;          where |T| is the 1-norm of the tridiagonal matrix obtained
!&gt;          by reducing AB to tridiagonal form.
!&gt;
!&gt;          Eigenvalues will be computed most accurately when ABSTOL is
!&gt;          set to twice the underflow threshold 2*DLAMCH('S'), not zero.
!&gt;          If this routine returns with INFO&gt;0, indicating that some
!&gt;          eigenvectors did not converge, try setting ABSTOL to
!&gt;          2*DLAMCH('S').
!&gt;
!&gt;          See  by Demmel and
!&gt;          Kahan, LAPACK Working Note #3.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The total number of eigenvalues found.  0 &lt;= M &lt;= N.
!&gt;          If RANGE = 'A', M = N, and if RANGE = 'I', M = IU-IL+1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          The first M elements contain the selected eigenvalues in
!&gt;          ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, max(1,M))
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          If an eigenvector fails to converge, then that column of Z
!&gt;          contains the latest approximation to the eigenvector, and the
!&gt;          index of the eigenvector is returned in IFAIL.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of M
!&gt;          is not known in advance and an upper bound must be used.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK. LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be queried.
!&gt;                                   LWORK = MAX(1, 7*N, dimension) where
!&gt;                                   dimension = (2KD+1)*N + KD*NTHREADS + 2*N
!&gt;                                   where KD is the size of the band.
!&gt;                                   NTHREADS is the number of threads used when
!&gt;                                   openMP compilation is enabled, otherwise =1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be queried. Not yet available
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (5*N)
!&gt; </pre>
<p><i>IFAIL</i></p>

<pre>!&gt;          IFAIL is INTEGER array, dimension (N)
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M elements of
!&gt;          IFAIL are zero.  If INFO &gt; 0, then IFAIL contains the
!&gt;          indices of the eigenvectors that failed to converge.
!&gt;          If JOBZ = 'N', then IFAIL is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, then i eigenvectors failed to converge.
!&gt;                Their indices are stored in array IFAIL.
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
!&gt; </pre> <h3>subroutine ssbevx_2stage (character jobz, character range, character uplo, integer n, integer kd, real, dimension( ldab, * ) ab, integer ldab, real, dimension( ldq, * ) q, integer ldq, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b> SSBEVX_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSBEVX_2STAGE computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric band matrix A using the 2stage technique for
!&gt; the reduction to tridiagonal. Eigenvalues and eigenvectors can
!&gt; be selected by specifying either a range of values or a range of
!&gt; indices for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;                  Not available in this release.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found;
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found;
!&gt;          = 'I': the IL-th through IU-th eigenvalues will be found.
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
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ, N)
!&gt;          If JOBZ = 'V', the N-by-N orthogonal matrix used in the
!&gt;                         reduction to tridiagonal form.
!&gt;          If JOBZ = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  If JOBZ = 'V', then
!&gt;          LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is REAL
!&gt;          The absolute error tolerance for the eigenvalues.
!&gt;          An approximate eigenvalue is accepted as converged
!&gt;          when it is determined to lie in an interval [a,b]
!&gt;          of width less than or equal to
!&gt;
!&gt;                  ABSTOL + EPS *   max( |a|,|b| ) ,
!&gt;
!&gt;          where EPS is the machine precision.  If ABSTOL is less than
!&gt;          or equal to zero, then  EPS*|T|  will be used in its place,
!&gt;          where |T| is the 1-norm of the tridiagonal matrix obtained
!&gt;          by reducing AB to tridiagonal form.
!&gt;
!&gt;          Eigenvalues will be computed most accurately when ABSTOL is
!&gt;          set to twice the underflow threshold 2*SLAMCH('S'), not zero.
!&gt;          If this routine returns with INFO&gt;0, indicating that some
!&gt;          eigenvectors did not converge, try setting ABSTOL to
!&gt;          2*SLAMCH('S').
!&gt;
!&gt;          See  by Demmel and
!&gt;          Kahan, LAPACK Working Note #3.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The total number of eigenvalues found.  0 &lt;= M &lt;= N.
!&gt;          If RANGE = 'A', M = N, and if RANGE = 'I', M = IU-IL+1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          The first M elements contain the selected eigenvalues in
!&gt;          ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, max(1,M))
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          If an eigenvector fails to converge, then that column of Z
!&gt;          contains the latest approximation to the eigenvector, and the
!&gt;          index of the eigenvector is returned in IFAIL.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of M
!&gt;          is not known in advance and an upper bound must be used.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK. LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be queried.
!&gt;                                   LWORK = MAX(1, 7*N, dimension) where
!&gt;                                   dimension = (2KD+1)*N + KD*NTHREADS + 2*N
!&gt;                                   where KD is the size of the band.
!&gt;                                   NTHREADS is the number of threads used when
!&gt;                                   openMP compilation is enabled, otherwise =1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be queried. Not yet available
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (5*N)
!&gt; </pre>
<p><i>IFAIL</i></p>

<pre>!&gt;          IFAIL is INTEGER array, dimension (N)
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M elements of
!&gt;          IFAIL are zero.  If INFO &gt; 0, then IFAIL contains the
!&gt;          indices of the eigenvectors that failed to converge.
!&gt;          If JOBZ = 'N', then IFAIL is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, then i eigenvectors failed to converge.
!&gt;                Their indices are stored in array IFAIL.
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
!&gt; </pre> <h3>subroutine zhbevx_2stage (character jobz, character range, character uplo, integer n, integer kd, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldq, * ) q, integer ldq, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b> ZHBEVX_2STAGE computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHBEVX_2STAGE computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a complex Hermitian band matrix A using the 2stage technique for
!&gt; the reduction to tridiagonal.  Eigenvalues and eigenvectors
!&gt; can be selected by specifying either a range of values or a range of
!&gt; indices for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;                  Not available in this release.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found;
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found;
!&gt;          = 'I': the IL-th through IU-th eigenvalues will be found.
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
!&gt;          reduction to tridiagonal form.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD + 1.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ, N)
!&gt;          If JOBZ = 'V', the N-by-N unitary matrix used in the
!&gt;                          reduction to tridiagonal form.
!&gt;          If JOBZ = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  If JOBZ = 'V', then
!&gt;          LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is DOUBLE PRECISION
!&gt;          The absolute error tolerance for the eigenvalues.
!&gt;          An approximate eigenvalue is accepted as converged
!&gt;          when it is determined to lie in an interval [a,b]
!&gt;          of width less than or equal to
!&gt;
!&gt;                  ABSTOL + EPS *   max( |a|,|b| ) ,
!&gt;
!&gt;          where EPS is the machine precision.  If ABSTOL is less than
!&gt;          or equal to zero, then  EPS*|T|  will be used in its place,
!&gt;          where |T| is the 1-norm of the tridiagonal matrix obtained
!&gt;          by reducing AB to tridiagonal form.
!&gt;
!&gt;          Eigenvalues will be computed most accurately when ABSTOL is
!&gt;          set to twice the underflow threshold 2*DLAMCH('S'), not zero.
!&gt;          If this routine returns with INFO&gt;0, indicating that some
!&gt;          eigenvectors did not converge, try setting ABSTOL to
!&gt;          2*DLAMCH('S').
!&gt;
!&gt;          See  by Demmel and
!&gt;          Kahan, LAPACK Working Note #3.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The total number of eigenvalues found.  0 &lt;= M &lt;= N.
!&gt;          If RANGE = 'A', M = N, and if RANGE = 'I', M = IU-IL+1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          The first M elements contain the selected eigenvalues in
!&gt;          ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, max(1,M))
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          If an eigenvector fails to converge, then that column of Z
!&gt;          contains the latest approximation to the eigenvector, and the
!&gt;          index of the eigenvector is returned in IFAIL.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of M
!&gt;          is not known in advance and an upper bound must be used.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (LWORK)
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

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (7*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (5*N)
!&gt; </pre>
<p><i>IFAIL</i></p>

<pre>!&gt;          IFAIL is INTEGER array, dimension (N)
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M elements of
!&gt;          IFAIL are zero.  If INFO &gt; 0, then IFAIL contains the
!&gt;          indices of the eigenvectors that failed to converge.
!&gt;          If JOBZ = 'N', then IFAIL is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, then i eigenvectors failed to converge.
!&gt;                Their indices are stored in array IFAIL.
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
