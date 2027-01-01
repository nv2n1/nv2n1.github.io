---
title: "stevr(3)"
name: "stevr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stevr/"
description: "stevr – stevr: eig, MRRR"
---

<p>stevr – stevr: eig, MRRR</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dstevr (jobz, range, n, d, e, vl, vu, il, iu, abstol, m, w, z, ldz, isuppz, work, lwork, iwork, liwork, info) DSTEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine sstevr (jobz, range, n, d, e, vl, vu, il, iu, abstol, m, w, z, ldz, isuppz, work, lwork, iwork, liwork, info) SSTEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine dstevr (character jobz, character range, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b> DSTEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSTEVR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix T.  Eigenvalues and
!&gt; eigenvectors can be selected by specifying either a range of values
!&gt; or a range of indices for the desired eigenvalues.
!&gt;
!&gt; Whenever possible, DSTEVR calls DSTEMR to compute the
!&gt; eigenspectrum using Relatively Robust Representations.  DSTEMR
!&gt; computes eigenvalues by the dqds algorithm, while orthogonal
!&gt; eigenvectors are computed from various  L D L^T representations
!&gt; (also known as Relatively Robust Representations). Gram-Schmidt
!&gt; orthogonalization is avoided as far as possible. More specifically,
!&gt; the various steps of the algorithm are as follows. For the i-th
!&gt; unreduced block of T,
!&gt;    (a) Compute T - sigma_i = L_i D_i L_i^T, such that L_i D_i L_i^T
!&gt;         is a relatively robust representation,
!&gt;    (b) Compute the eigenvalues, lambda_j, of L_i D_i L_i^T to high
!&gt;        relative accuracy by the dqds algorithm,
!&gt;    (c) If there is a cluster of close eigenvalues,  sigma_i
!&gt;        close to the cluster, and go to step (a),
!&gt;    (d) Given the approximate eigenvalue lambda_j of L_i D_i L_i^T,
!&gt;        compute the corresponding eigenvector by forming a
!&gt;        rank-revealing twisted factorization.
!&gt; The desired accuracy of the output can be specified by the input
!&gt; parameter ABSTOL.
!&gt;
!&gt; For more details, see , by Inderjit Dhillon,
!&gt; Computer Science Division Technical Report No. UCB//CSD-97-971,
!&gt; UC Berkeley, May 1997.
!&gt;
!&gt;
!&gt; Note 1 : DSTEVR calls DSTEMR when the full spectrum is requested
!&gt; on machines which conform to the ieee-754 floating point standard.
!&gt; DSTEVR calls DSTEBZ and DSTEIN on non-ieee machines and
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
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found.
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th eigenvalues will be found.
!&gt;          For RANGE = 'V' or 'I' and IU - IL &lt; N - 1, DSTEBZ and
!&gt;          DSTEIN are called
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix
!&gt;          A.
!&gt;          On exit, D may be multiplied by a constant factor chosen
!&gt;          to avoid over/underflow in computing the eigenvalues.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (max(1,N-1))
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix A in elements 1 to N-1 of E.
!&gt;          On exit, E may be multiplied by a constant factor chosen
!&gt;          to avoid over/underflow in computing the eigenvalues.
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

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, max(1,M) )
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of M
!&gt;          is not known in advance and an upper bound must be used.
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
!&gt;          ISUPPZ( 2*i ).
!&gt;          Implemented only for RANGE = 'A' or 'I' and IU - IL = N - 1
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal (and
!&gt;          minimal) LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,20*N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK and IWORK
!&gt;          arrays, returns these values as the first entries of the WORK
!&gt;          and IWORK arrays, and no error message related to LWORK or
!&gt;          LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal (and
!&gt;          minimal) LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.  LIWORK &gt;= max(1,10*N).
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
</p> <h3>subroutine sstevr (character jobz, character range, integer n, real, dimension( * ) d, real, dimension( * ) e, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b> SSTEVR computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSTEVR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix T.  Eigenvalues and
!&gt; eigenvectors can be selected by specifying either a range of values
!&gt; or a range of indices for the desired eigenvalues.
!&gt;
!&gt; Whenever possible, SSTEVR calls SSTEMR to compute the
!&gt; eigenspectrum using Relatively Robust Representations.  SSTEMR
!&gt; computes eigenvalues by the dqds algorithm, while orthogonal
!&gt; eigenvectors are computed from various  L D L^T representations
!&gt; (also known as Relatively Robust Representations). Gram-Schmidt
!&gt; orthogonalization is avoided as far as possible. More specifically,
!&gt; the various steps of the algorithm are as follows. For the i-th
!&gt; unreduced block of T,
!&gt;    (a) Compute T - sigma_i = L_i D_i L_i^T, such that L_i D_i L_i^T
!&gt;         is a relatively robust representation,
!&gt;    (b) Compute the eigenvalues, lambda_j, of L_i D_i L_i^T to high
!&gt;        relative accuracy by the dqds algorithm,
!&gt;    (c) If there is a cluster of close eigenvalues,  sigma_i
!&gt;        close to the cluster, and go to step (a),
!&gt;    (d) Given the approximate eigenvalue lambda_j of L_i D_i L_i^T,
!&gt;        compute the corresponding eigenvector by forming a
!&gt;        rank-revealing twisted factorization.
!&gt; The desired accuracy of the output can be specified by the input
!&gt; parameter ABSTOL.
!&gt;
!&gt; For more details, see , by Inderjit Dhillon,
!&gt; Computer Science Division Technical Report No. UCB//CSD-97-971,
!&gt; UC Berkeley, May 1997.
!&gt;
!&gt;
!&gt; Note 1 : SSTEVR calls SSTEMR when the full spectrum is requested
!&gt; on machines which conform to the ieee-754 floating point standard.
!&gt; SSTEVR calls SSTEBZ and SSTEIN on non-ieee machines and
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
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all eigenvalues will be found.
!&gt;          = 'V': all eigenvalues in the half-open interval (VL,VU]
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th eigenvalues will be found.
!&gt;          For RANGE = 'V' or 'I' and IU - IL &lt; N - 1, SSTEBZ and
!&gt;          SSTEIN are called
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix
!&gt;          A.
!&gt;          On exit, D may be multiplied by a constant factor chosen
!&gt;          to avoid over/underflow in computing the eigenvalues.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (max(1,N-1))
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix A in elements 1 to N-1 of E.
!&gt;          On exit, E may be multiplied by a constant factor chosen
!&gt;          to avoid over/underflow in computing the eigenvalues.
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

<pre>!&gt;          Z is REAL array, dimension (LDZ, max(1,M) )
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of M
!&gt;          is not known in advance and an upper bound must be used.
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
!&gt;          ISUPPZ( 2*i ).
!&gt;          Implemented only for RANGE = 'A' or 'I' and IU - IL = N - 1
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal (and
!&gt;          minimal) LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= 20*N.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK and IWORK
!&gt;          arrays, returns these values as the first entries of the WORK
!&gt;          and IWORK arrays, and no error message related to LWORK or
!&gt;          LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal (and
!&gt;          minimal) LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.  LIWORK &gt;= 10*N.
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
</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
