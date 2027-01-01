---
title: "heevr(3)"
name: "heevr"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heevr/"
description: "heevr – {he,sy}evr: eig, MRRR"
---

<p>heevr – {he,sy}evr: eig, MRRR</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cheevr (jobz, range, uplo, n, a, lda, vl, vu, il, iu, abstol, m, w, z, ldz, isuppz, work, lwork, rwork, lrwork, iwork, liwork, info) CHEEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices subroutine dsyevr (jobz, range, uplo, n, a, lda, vl, vu, il, iu, abstol, m, w, z, ldz, isuppz, work, lwork, iwork, liwork, info) DSYEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices subroutine ssyevr (jobz, range, uplo, n, a, lda, vl, vu, il, iu, abstol, m, w, z, ldz, isuppz, work, lwork, iwork, liwork, info) SSYEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices subroutine zheevr (jobz, range, uplo, n, a, lda, vl, vu, il, iu, abstol, m, w, z, ldz, isuppz, work, lwork, rwork, lrwork, iwork, liwork, info) ZHEEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cheevr (character jobz, character range, character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b> CHEEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHEEVR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a complex Hermitian matrix A. Eigenvalues and eigenvectors can be
!&gt; selected by specifying either a range of values or a range of indices
!&gt; for the desired eigenvalues. Invocations with different choices for
!&gt; these parameters may result in the computation of slightly different
!&gt; eigenvalues and/or eigenvectors for the same matrix. The reason for
!&gt; this behavior is that there exists a variety of algorithms (each
!&gt; performing best for a particular set of options) with CHEEVR
!&gt; attempting to select the best based on the various parameters. In all
!&gt; cases, the computed values are accurate within the limits of finite
!&gt; precision arithmetic.
!&gt;
!&gt; CHEEVR first reduces the matrix A to tridiagonal form T with a call
!&gt; to CHETRD.  Then, whenever possible, CHEEVR calls CSTEMR to compute
!&gt; the eigenspectrum using Relatively Robust Representations.  CSTEMR
!&gt; computes eigenvalues by the dqds algorithm, while orthogonal
!&gt; eigenvectors are computed from various  L D L^T representations
!&gt; (also known as Relatively Robust Representations). Gram-Schmidt
!&gt; orthogonalization is avoided as far as possible. More specifically,
!&gt; the various steps of the algorithm are as follows.
!&gt;
!&gt; For each unreduced block (submatrix) of T,
!&gt;    (a) Compute T - sigma I  = L D L^T, so that L and D
!&gt;        define all the wanted eigenvalues to high relative accuracy.
!&gt;        This means that small relative changes in the entries of D and L
!&gt;        cause only small relative changes in the eigenvalues and
!&gt;        eigenvectors. The standard (unfactored) representation of the
!&gt;        tridiagonal matrix T does not have this property in general.
!&gt;    (b) Compute the eigenvalues to suitable accuracy.
!&gt;        If the eigenvectors are desired, the algorithm attains full
!&gt;        accuracy of the computed eigenvalues only right before
!&gt;        the corresponding vectors have to be computed, see steps c) and d).
!&gt;    (c) For each cluster of close eigenvalues, select a new
!&gt;        shift close to the cluster, find a new factorization, and refine
!&gt;        the shifted eigenvalues to suitable accuracy.
!&gt;    (d) For each eigenvalue with a large enough relative separation compute
!&gt;        the corresponding eigenvector by forming a rank revealing twisted
!&gt;        factorization. Go back to (c) for any clusters that remain.
!&gt;
!&gt; The desired accuracy of the output can be specified by the input
!&gt; parameter ABSTOL.
!&gt;
!&gt; For more details, see CSTEMR's documentation and:
!&gt; - Inderjit S. Dhillon and Beresford N. Parlett: 
!&gt;   Linear Algebra and its Applications, 387(1), pp. 1-28, August 2004.
!&gt; - Inderjit Dhillon and Beresford Parlett:  SIAM Journal on Matrix Analysis and Applications, Vol. 25,
!&gt;   2004.  Also LAPACK Working Note 154.
!&gt; - Inderjit Dhillon: ,
!&gt;   Computer Science Division Technical Report No. UCB/CSD-97-971,
!&gt;   UC Berkeley, May 1997.
!&gt;
!&gt;
!&gt; Note 1 : CHEEVR calls CSTEMR when the full spectrum is requested
!&gt; on machines which conform to the ieee-754 floating point standard.
!&gt; CHEEVR calls SSTEBZ and CSTEIN on non-ieee machines and
!&gt; when partial spectrum requests are made.
!&gt;
!&gt; Normal execution of CSTEMR may create NaNs and infinities and
!&gt; hence may abort due to a floating point exception in environments
!&gt; which do not handle NaNs and infinities in the ieee standard default
!&gt; manner.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;
!&gt;          This parameter influences the choice of the algorithm and
!&gt;          may alter the computed values.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found.
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th eigenvalues will be found.
!&gt;          For RANGE = 'V' or 'I' and IU - IL &lt; N - 1, SSTEBZ and
!&gt;          CSTEIN are called
!&gt;
!&gt;          This parameter influences the choice of the algorithm and
!&gt;          may alter the computed values.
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
!&gt;          See  by Demmel and
!&gt;          Kahan, LAPACK Working Note #3.
!&gt;
!&gt;          If high relative accuracy is important, set ABSTOL to
!&gt;          SLAMCH( 'Safe minimum' ).  Doing so will guarantee that
!&gt;          eigenvalues are computed to high relative accuracy when
!&gt;          possible in future releases.  The current code does not
!&gt;          make any guarantees about high relative accuracy, but
!&gt;          future releases will. See J. Barlow and J. Demmel,
!&gt;          , LAPACK Working Note #7, for a discussion
!&gt;          of which matrices define their eigenvalues to high relative
!&gt;          accuracy.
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
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of M
!&gt;          is not known in advance and an upper bound must be used.
!&gt;          Supplying N columns is always safe.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is an output of CSTEMR (tridiagonal
!&gt;          matrix). The support of the eigenvectors of A is typically
!&gt;          1:N because of the unitary transformations applied by CUNMTR.
!&gt;          Implemented only for RANGE = 'A' or 'I' and IU - IL = N - 1
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.
!&gt;          If N &lt;= 1, LWORK &gt;= 1, else LWORK &gt;= 2*N.
!&gt;          For optimal efficiency, LWORK &gt;= (NB+1)*N,
!&gt;          where NB is the max of the blocksize for CHETRD and for
!&gt;          CUNMTR as returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (MAX(1,LRWORK))
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal
!&gt;          (and minimal) LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The length of the array RWORK.
!&gt;          If N &lt;= 1, LRWORK &gt;= 1, else LRWORK &gt;= 24*N.
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal
!&gt;          (and minimal) LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If N &lt;= 1, LIWORK &gt;= 1, else LIWORK &gt;= 10*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  Internal error
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Inderjit Dhillon, IBM Almaden, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Ken Stanley, Computer Science Division, University of California at Berkeley, USA
<br/>
Jason Riedy, Computer Science Division, University of California at Berkeley, USA
</p> <h3>subroutine dsyevr (character jobz, character range, character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b> DSYEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYEVR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric matrix A. Eigenvalues and eigenvectors can be
!&gt; selected by specifying either a range of values or a range of indices
!&gt; for the desired eigenvalues. Invocations with different choices for
!&gt; these parameters may result in the computation of slightly different
!&gt; eigenvalues and/or eigenvectors for the same matrix. The reason for
!&gt; this behavior is that there exists a variety of algorithms (each
!&gt; performing best for a particular set of options) with DSYEVR
!&gt; attempting to select the best based on the various parameters. In all
!&gt; cases, the computed values are accurate within the limits of finite
!&gt; precision arithmetic.
!&gt;
!&gt; DSYEVR first reduces the matrix A to tridiagonal form T with a call
!&gt; to DSYTRD.  Then, whenever possible, DSYEVR calls DSTEMR to compute
!&gt; the eigenspectrum using Relatively Robust Representations.  DSTEMR
!&gt; computes eigenvalues by the dqds algorithm, while orthogonal
!&gt; eigenvectors are computed from various  L D L^T representations
!&gt; (also known as Relatively Robust Representations). Gram-Schmidt
!&gt; orthogonalization is avoided as far as possible. More specifically,
!&gt; the various steps of the algorithm are as follows.
!&gt;
!&gt; For each unreduced block (submatrix) of T,
!&gt;    (a) Compute T - sigma I  = L D L^T, so that L and D
!&gt;        define all the wanted eigenvalues to high relative accuracy.
!&gt;        This means that small relative changes in the entries of D and L
!&gt;        cause only small relative changes in the eigenvalues and
!&gt;        eigenvectors. The standard (unfactored) representation of the
!&gt;        tridiagonal matrix T does not have this property in general.
!&gt;    (b) Compute the eigenvalues to suitable accuracy.
!&gt;        If the eigenvectors are desired, the algorithm attains full
!&gt;        accuracy of the computed eigenvalues only right before
!&gt;        the corresponding vectors have to be computed, see steps c) and d).
!&gt;    (c) For each cluster of close eigenvalues, select a new
!&gt;        shift close to the cluster, find a new factorization, and refine
!&gt;        the shifted eigenvalues to suitable accuracy.
!&gt;    (d) For each eigenvalue with a large enough relative separation compute
!&gt;        the corresponding eigenvector by forming a rank revealing twisted
!&gt;        factorization. Go back to (c) for any clusters that remain.
!&gt;
!&gt; The desired accuracy of the output can be specified by the input
!&gt; parameter ABSTOL.
!&gt;
!&gt; For more details, see DSTEMR's documentation and:
!&gt; - Inderjit S. Dhillon and Beresford N. Parlett: 
!&gt;   Linear Algebra and its Applications, 387(1), pp. 1-28, August 2004.
!&gt; - Inderjit Dhillon and Beresford Parlett:  SIAM Journal on Matrix Analysis and Applications, Vol. 25,
!&gt;   2004.  Also LAPACK Working Note 154.
!&gt; - Inderjit Dhillon: ,
!&gt;   Computer Science Division Technical Report No. UCB/CSD-97-971,
!&gt;   UC Berkeley, May 1997.
!&gt;
!&gt;
!&gt; Note 1 : DSYEVR calls DSTEMR when the full spectrum is requested
!&gt; on machines which conform to the ieee-754 floating point standard.
!&gt; DSYEVR calls DSTEBZ and DSTEIN on non-ieee machines and
!&gt; when partial spectrum requests are made.
!&gt;
!&gt; Normal execution of DSTEMR may create NaNs and infinities and
!&gt; hence may abort due to a floating point exception in environments
!&gt; which do not handle NaNs and infinities in the ieee standard default
!&gt; manner.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;
!&gt;          This parameter influences the choice of the algorithm and
!&gt;          may alter the computed values.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found.
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th eigenvalues will be found.
!&gt;          For RANGE = 'V' or 'I' and IU - IL &lt; N - 1, DSTEBZ and
!&gt;          DSTEIN are called
!&gt;
!&gt;          This parameter influences the choice of the algorithm and
!&gt;          may alter the computed values.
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
!&gt;          See  by Demmel and
!&gt;          Kahan, LAPACK Working Note #3.
!&gt;
!&gt;          If high relative accuracy is important, set ABSTOL to
!&gt;          DLAMCH( 'Safe minimum' ).  Doing so will guarantee that
!&gt;          eigenvalues are computed to high relative accuracy when
!&gt;          possible in future releases.  The current code does not
!&gt;          make any guarantees about high relative accuracy, but
!&gt;          future releases will. See J. Barlow and J. Demmel,
!&gt;          , LAPACK Working Note #7, for a discussion
!&gt;          of which matrices define their eigenvalues to high relative
!&gt;          accuracy.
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
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of M
!&gt;          is not known in advance and an upper bound must be used.
!&gt;          Supplying N columns is always safe.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is an output of DSTEMR (tridiagonal
!&gt;          matrix). The support of the eigenvectors of A is typically
!&gt;          1:N because of the orthogonal transformations applied by DORMTR.
!&gt;          Implemented only for RANGE = 'A' or 'I' and IU - IL = N - 1
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N &lt;= 1, LWORK &gt;= 1, else LWORK &gt;= 26*N.
!&gt;          For optimal efficiency, LWORK &gt;= (NB+6)*N,
!&gt;          where NB is the max of the blocksize for DSYTRD and DORMTR
!&gt;          returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If N &lt;= 1, LIWORK &gt;= 1, else LIWORK &gt;= 10*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  Internal error
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Inderjit Dhillon, IBM Almaden, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Ken Stanley, Computer Science Division, University of California at Berkeley, USA
<br/>
Jason Riedy, Computer Science Division, University of California at Berkeley, USA
</p> <h3>subroutine ssyevr (character jobz, character range, character uplo, integer n, real, dimension( lda, * ) a, integer lda, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b> SSYEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYEVR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric matrix A. Eigenvalues and eigenvectors can be
!&gt; selected by specifying either a range of values or a range of indices
!&gt; for the desired eigenvalues. Invocations with different choices for
!&gt; these parameters may result in the computation of slightly different
!&gt; eigenvalues and/or eigenvectors for the same matrix. The reason for
!&gt; this behavior is that there exists a variety of algorithms (each
!&gt; performing best for a particular set of options) with SSYEVR
!&gt; attempting to select the best based on the various parameters. In all
!&gt; cases, the computed values are accurate within the limits of finite
!&gt; precision arithmetic.
!&gt;
!&gt; SSYEVR first reduces the matrix A to tridiagonal form T with a call
!&gt; to SSYTRD.  Then, whenever possible, SSYEVR calls SSTEMR to compute
!&gt; the eigenspectrum using Relatively Robust Representations.  SSTEMR
!&gt; computes eigenvalues by the dqds algorithm, while orthogonal
!&gt; eigenvectors are computed from various  L D L^T representations
!&gt; (also known as Relatively Robust Representations). Gram-Schmidt
!&gt; orthogonalization is avoided as far as possible. More specifically,
!&gt; the various steps of the algorithm are as follows.
!&gt;
!&gt; For each unreduced block (submatrix) of T,
!&gt;    (a) Compute T - sigma I  = L D L^T, so that L and D
!&gt;        define all the wanted eigenvalues to high relative accuracy.
!&gt;        This means that small relative changes in the entries of D and L
!&gt;        cause only small relative changes in the eigenvalues and
!&gt;        eigenvectors. The standard (unfactored) representation of the
!&gt;        tridiagonal matrix T does not have this property in general.
!&gt;    (b) Compute the eigenvalues to suitable accuracy.
!&gt;        If the eigenvectors are desired, the algorithm attains full
!&gt;        accuracy of the computed eigenvalues only right before
!&gt;        the corresponding vectors have to be computed, see steps c) and d).
!&gt;    (c) For each cluster of close eigenvalues, select a new
!&gt;        shift close to the cluster, find a new factorization, and refine
!&gt;        the shifted eigenvalues to suitable accuracy.
!&gt;    (d) For each eigenvalue with a large enough relative separation compute
!&gt;        the corresponding eigenvector by forming a rank revealing twisted
!&gt;        factorization. Go back to (c) for any clusters that remain.
!&gt;
!&gt; The desired accuracy of the output can be specified by the input
!&gt; parameter ABSTOL.
!&gt;
!&gt; For more details, see SSTEMR's documentation and:
!&gt; - Inderjit S. Dhillon and Beresford N. Parlett: 
!&gt;   Linear Algebra and its Applications, 387(1), pp. 1-28, August 2004.
!&gt; - Inderjit Dhillon and Beresford Parlett:  SIAM Journal on Matrix Analysis and Applications, Vol. 25,
!&gt;   2004.  Also LAPACK Working Note 154.
!&gt; - Inderjit Dhillon: ,
!&gt;   Computer Science Division Technical Report No. UCB/CSD-97-971,
!&gt;   UC Berkeley, May 1997.
!&gt;
!&gt;
!&gt; Note 1 : SSYEVR calls SSTEMR when the full spectrum is requested
!&gt; on machines which conform to the ieee-754 floating point standard.
!&gt; SSYEVR calls SSTEBZ and SSTEIN on non-ieee machines and
!&gt; when partial spectrum requests are made.
!&gt;
!&gt; Normal execution of SSTEMR may create NaNs and infinities and
!&gt; hence may abort due to a floating point exception in environments
!&gt; which do not handle NaNs and infinities in the ieee standard default
!&gt; manner.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;
!&gt;          This parameter influences the choice of the algorithm and
!&gt;          may alter the computed values.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found.
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th eigenvalues will be found.
!&gt;          For RANGE = 'V' or 'I' and IU - IL &lt; N - 1, SSTEBZ and
!&gt;          SSTEIN are called
!&gt;
!&gt;          This parameter influences the choice of the algorithm and
!&gt;          may alter the computed values.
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
!&gt;          See  by Demmel and
!&gt;          Kahan, LAPACK Working Note #3.
!&gt;
!&gt;          If high relative accuracy is important, set ABSTOL to
!&gt;          SLAMCH( 'Safe minimum' ).  Doing so will guarantee that
!&gt;          eigenvalues are computed to high relative accuracy when
!&gt;          possible in future releases.  The current code does not
!&gt;          make any guarantees about high relative accuracy, but
!&gt;          future releases will. See J. Barlow and J. Demmel,
!&gt;          , LAPACK Working Note #7, for a discussion
!&gt;          of which matrices define their eigenvalues to high relative
!&gt;          accuracy.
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
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of M
!&gt;          is not known in advance and an upper bound must be used.
!&gt;          Supplying N columns is always safe.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is an output of SSTEMR (tridiagonal
!&gt;          matrix). The support of the eigenvectors of A is typically
!&gt;          1:N because of the orthogonal transformations applied by SORMTR.
!&gt;          Implemented only for RANGE = 'A' or 'I' and IU - IL = N - 1
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N &lt;= 1, LWORK &gt;= 1, else LWORK &gt;= 26*N.
!&gt;          For optimal efficiency, LWORK &gt;= (NB+6)*N,
!&gt;          where NB is the max of the blocksize for SSYTRD and SORMTR
!&gt;          returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK and IWORK
!&gt;          arrays, returns these values as the first entries of the WORK
!&gt;          and IWORK arrays, and no error message related to LWORK or
!&gt;          LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If N &lt;= 1, LIWORK &gt;= 1, else LIWORK &gt;= 10*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK and IWORK arrays, and no error message related to
!&gt;          LWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  Internal error
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Inderjit Dhillon, IBM Almaden, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Ken Stanley, Computer Science Division, University of California at Berkeley, USA
<br/>
Jason Riedy, Computer Science Division, University of California at Berkeley, USA
</p> <h3>subroutine zheevr (character jobz, character range, character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b> ZHEEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHEEVR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a complex Hermitian matrix A. Eigenvalues and eigenvectors can be
!&gt; selected by specifying either a range of values or a range of indices
!&gt; for the desired eigenvalues. Invocations with different choices for
!&gt; these parameters may result in the computation of slightly different
!&gt; eigenvalues and/or eigenvectors for the same matrix. The reason for
!&gt; this behavior is that there exists a variety of algorithms (each
!&gt; performing best for a particular set of options) with ZHEEVR
!&gt; attempting to select the best based on the various parameters. In all
!&gt; cases, the computed values are accurate within the limits of finite
!&gt; precision arithmetic.
!&gt;
!&gt; ZHEEVR first reduces the matrix A to tridiagonal form T with a call
!&gt; to ZHETRD.  Then, whenever possible, ZHEEVR calls ZSTEMR to compute
!&gt; eigenspectrum using Relatively Robust Representations.  ZSTEMR
!&gt; computes eigenvalues by the dqds algorithm, while orthogonal
!&gt; eigenvectors are computed from various  L D L^T representations
!&gt; (also known as Relatively Robust Representations). Gram-Schmidt
!&gt; orthogonalization is avoided as far as possible. More specifically,
!&gt; the various steps of the algorithm are as follows.
!&gt;
!&gt; For each unreduced block (submatrix) of T,
!&gt;    (a) Compute T - sigma I  = L D L^T, so that L and D
!&gt;        define all the wanted eigenvalues to high relative accuracy.
!&gt;        This means that small relative changes in the entries of D and L
!&gt;        cause only small relative changes in the eigenvalues and
!&gt;        eigenvectors. The standard (unfactored) representation of the
!&gt;        tridiagonal matrix T does not have this property in general.
!&gt;    (b) Compute the eigenvalues to suitable accuracy.
!&gt;        If the eigenvectors are desired, the algorithm attains full
!&gt;        accuracy of the computed eigenvalues only right before
!&gt;        the corresponding vectors have to be computed, see steps c) and d).
!&gt;    (c) For each cluster of close eigenvalues, select a new
!&gt;        shift close to the cluster, find a new factorization, and refine
!&gt;        the shifted eigenvalues to suitable accuracy.
!&gt;    (d) For each eigenvalue with a large enough relative separation compute
!&gt;        the corresponding eigenvector by forming a rank revealing twisted
!&gt;        factorization. Go back to (c) for any clusters that remain.
!&gt;
!&gt; The desired accuracy of the output can be specified by the input
!&gt; parameter ABSTOL.
!&gt;
!&gt; For more details, see ZSTEMR's documentation and:
!&gt; - Inderjit S. Dhillon and Beresford N. Parlett: 
!&gt;   Linear Algebra and its Applications, 387(1), pp. 1-28, August 2004.
!&gt; - Inderjit Dhillon and Beresford Parlett:  SIAM Journal on Matrix Analysis and Applications, Vol. 25,
!&gt;   2004.  Also LAPACK Working Note 154.
!&gt; - Inderjit Dhillon: ,
!&gt;   Computer Science Division Technical Report No. UCB/CSD-97-971,
!&gt;   UC Berkeley, May 1997.
!&gt;
!&gt;
!&gt; Note 1 : ZHEEVR calls ZSTEMR when the full spectrum is requested
!&gt; on machines which conform to the ieee-754 floating point standard.
!&gt; ZHEEVR calls DSTEBZ and ZSTEIN on non-ieee machines and
!&gt; when partial spectrum requests are made.
!&gt;
!&gt; Normal execution of ZSTEMR may create NaNs and infinities and
!&gt; hence may abort due to a floating point exception in environments
!&gt; which do not handle NaNs and infinities in the ieee standard default
!&gt; manner.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt;
!&gt;          This parameter influences the choice of the algorithm and
!&gt;          may alter the computed values.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found.
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th eigenvalues will be found.
!&gt;          For RANGE = 'V' or 'I' and IU - IL &lt; N - 1, DSTEBZ and
!&gt;          ZSTEIN are called
!&gt;
!&gt;          This parameter influences the choice of the algorithm and
!&gt;          may alter the computed values.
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
!&gt;          See  by Demmel and
!&gt;          Kahan, LAPACK Working Note #3.
!&gt;
!&gt;          If high relative accuracy is important, set ABSTOL to
!&gt;          DLAMCH( 'Safe minimum' ).  Doing so will guarantee that
!&gt;          eigenvalues are computed to high relative accuracy when
!&gt;          possible in future releases.  The current code does not
!&gt;          make any guarantees about high relative accuracy, but
!&gt;          future releases will. See J. Barlow and J. Demmel,
!&gt;          , LAPACK Working Note #7, for a discussion
!&gt;          of which matrices define their eigenvalues to high relative
!&gt;          accuracy.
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
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of M
!&gt;          is not known in advance and an upper bound must be used.
!&gt;          Supplying N columns is always safe.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is an output of ZSTEMR (tridiagonal
!&gt;          matrix). The support of the eigenvectors of A is typically
!&gt;          1:N because of the unitary transformations applied by ZUNMTR.
!&gt;          Implemented only for RANGE = 'A' or 'I' and IU - IL = N - 1
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.
!&gt;          If N &lt;= 1, LWORK &gt;= 1, else LWORK &gt;= 2*N.
!&gt;          For optimal efficiency, LWORK &gt;= (NB+1)*N,
!&gt;          where NB is the max of the blocksize for ZHETRD and for
!&gt;          ZUNMTR as returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (MAX(1,LRWORK))
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal
!&gt;          (and minimal) LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The length of the array RWORK.
!&gt;          If N &lt;= 1, LRWORK &gt;= 1, else LRWORK &gt;= 24*N.
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal
!&gt;          (and minimal) LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If N &lt;= 1, LIWORK &gt;= 1, else LIWORK &gt;= 10*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  Internal error
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Inderjit Dhillon, IBM Almaden, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Ken Stanley, Computer Science Division, University of California at Berkeley, USA
<br/>
Jason Riedy, Computer Science Division, University of California at Berkeley, USA
</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
