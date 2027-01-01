---
title: "heevx(3)"
name: "heevx"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heevx/"
description: "heevx – {he,sy}evx: eig, bisection"
---

<p>heevx – {he,sy}evx: eig, bisection</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cheevx (jobz, range, uplo, n, a, lda, vl, vu, il, iu, abstol, m, w, z, ldz, work, lwork, rwork, iwork, ifail, info) CHEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices subroutine dsyevx (jobz, range, uplo, n, a, lda, vl, vu, il, iu, abstol, m, w, z, ldz, work, lwork, iwork, ifail, info) DSYEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices subroutine ssyevx (jobz, range, uplo, n, a, lda, vl, vu, il, iu, abstol, m, w, z, ldz, work, lwork, iwork, ifail, info) SSYEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices subroutine zheevx (jobz, range, uplo, n, a, lda, vl, vu, il, iu, abstol, m, w, z, ldz, work, lwork, rwork, iwork, ifail, info) ZHEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cheevx (character jobz, character range, character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b> CHEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHEEVX computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a complex Hermitian matrix A.  Eigenvalues and eigenvectors can
!&gt; be selected by specifying either a range of values or a range of
!&gt; indices for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found.
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;          On exit, the lower triangle (if UPLO='L') or the upper
!&gt;          triangle (if UPLO='U') of A, including the diagonal, is
!&gt;          destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
!&gt;          by reducing A to tridiagonal form.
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
!&gt;          On normal exit, the first M elements contain the selected
!&gt;          eigenvalues in ascending order.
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

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise 2*N.
!&gt;          For optimal efficiency, LWORK &gt;= (NB+1)*N,
!&gt;          where NB is the max of the blocksize for CHETRD and for
!&gt;          CUNMTR as returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <h3>subroutine dsyevx (character jobz, character range, character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b> DSYEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYEVX computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric matrix A.  Eigenvalues and eigenvectors can be
!&gt; selected by specifying either a range of values or a range of indices
!&gt; for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found.
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found.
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;          On exit, the lower triangle (if UPLO='L') or the upper
!&gt;          triangle (if UPLO='U') of A, including the diagonal, is
!&gt;          destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
!&gt;          by reducing A to tridiagonal form.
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
!&gt;          On normal exit, the first M elements contain the selected
!&gt;          eigenvalues in ascending order.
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise 8*N.
!&gt;          For optimal efficiency, LWORK &gt;= (NB+3)*N,
!&gt;          where NB is the max of the blocksize for DSYTRD and DORMTR
!&gt;          returned by ILAENV.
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
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, then i eigenvectors failed to converge.
!&gt;                Their indices are stored in array IFAIL.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssyevx (character jobz, character range, character uplo, integer n, real, dimension( lda, * ) a, integer lda, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b> SSYEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYEVX computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric matrix A.  Eigenvalues and eigenvectors can be
!&gt; selected by specifying either a range of values or a range of indices
!&gt; for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found.
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found.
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;          On exit, the lower triangle (if UPLO='L') or the upper
!&gt;          triangle (if UPLO='U') of A, including the diagonal, is
!&gt;          destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
!&gt;          by reducing A to tridiagonal form.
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
!&gt;          On normal exit, the first M elements contain the selected
!&gt;          eigenvalues in ascending order.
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

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise 8*N.
!&gt;          For optimal efficiency, LWORK &gt;= (NB+3)*N,
!&gt;          where NB is the max of the blocksize for SSYTRD and SORMTR
!&gt;          returned by ILAENV.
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
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, then i eigenvectors failed to converge.
!&gt;                Their indices are stored in array IFAIL.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zheevx (character jobz, character range, character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b> ZHEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHEEVX computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a complex Hermitian matrix A.  Eigenvalues and eigenvectors can
!&gt; be selected by specifying either a range of values or a range of
!&gt; indices for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found.
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;          On exit, the lower triangle (if UPLO='L') or the upper
!&gt;          triangle (if UPLO='U') of A, including the diagonal, is
!&gt;          destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
!&gt;          by reducing A to tridiagonal form.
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
!&gt;          On normal exit, the first M elements contain the selected
!&gt;          eigenvalues in ascending order.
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise 2*N.
!&gt;          For optimal efficiency, LWORK &gt;= (NB+1)*N,
!&gt;          where NB is the max of the blocksize for ZHETRD and for
!&gt;          ZUNMTR as returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
