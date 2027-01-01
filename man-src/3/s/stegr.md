---
title: "stegr(3)"
name: "stegr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stegr/"
description: "stegr – stegr: eig, bisection, see stemr"
---

<p>stegr – stegr: eig, bisection, see stemr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cstegr (jobz, range, n, d, e, vl, vu, il, iu, abstol, m, w, z, ldz, isuppz, work, lwork, iwork, liwork, info) CSTEGR subroutine dstegr (jobz, range, n, d, e, vl, vu, il, iu, abstol, m, w, z, ldz, isuppz, work, lwork, iwork, liwork, info) DSTEGR subroutine sstegr (jobz, range, n, d, e, vl, vu, il, iu, abstol, m, w, z, ldz, isuppz, work, lwork, iwork, liwork, info) SSTEGR subroutine zstegr (jobz, range, n, d, e, vl, vu, il, iu, abstol, m, w, z, ldz, isuppz, work, lwork, iwork, liwork, info) ZSTEGR</p> <h2>Function Documentation</h2> <h3>subroutine cstegr (character jobz, character range, integer n, real, dimension( * ) d, real, dimension( * ) e, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>CSTEGR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSTEGR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix T. Any such unreduced matrix has
!&gt; a well defined set of pairwise different real eigenvalues, the corresponding
!&gt; real eigenvectors are pairwise orthogonal.
!&gt;
!&gt; The spectrum may be computed either completely or partially by specifying
!&gt; either an interval (VL,VU] or a range of indices IL:IU for the desired
!&gt; eigenvalues.
!&gt;
!&gt; CSTEGR is a compatibility wrapper around the improved CSTEMR routine.
!&gt; See SSTEMR for further details.
!&gt;
!&gt; One important change is that the ABSTOL parameter no longer provides any
!&gt; benefit and hence is no longer used.
!&gt;
!&gt; Note : CSTEGR and CSTEMR work only on machines which follow
!&gt; IEEE-754 floating-point standard in their handling of infinities and
!&gt; NaNs.  Normal execution may create these exceptional values and hence
!&gt; may abort due to a floating point exception in environments which
!&gt; do not conform to the IEEE-754 standard.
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the N diagonal elements of the tridiagonal matrix
!&gt;          T. On exit, D is overwritten.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          On entry, the (N-1) subdiagonal elements of the tridiagonal
!&gt;          matrix T in elements 1 to N-1 of E. E(N) need not be set on
!&gt;          input, but is used internally as workspace.
!&gt;          On exit, E is overwritten.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
!&gt;
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is REAL
!&gt;          Unused.  Was the absolute error tolerance for the
!&gt;          eigenvalues/eigenvectors in previous versions.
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

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, max(1,M) )
!&gt;          If JOBZ = 'V', and if INFO = 0, then the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix T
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
!&gt;          JOBZ = 'V', then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th computed eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is relevant in the case when the matrix
!&gt;          is split. ISUPPZ is only accessed when JOBZ is 'V' and N &gt; 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal
!&gt;          (and minimal) LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,18*N)
!&gt;          if JOBZ = 'V', and LWORK &gt;= max(1,12*N) if JOBZ = 'N'.
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (LIWORK)
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.  LIWORK &gt;= max(1,10*N)
!&gt;          if the eigenvectors are desired, and LIWORK &gt;= max(1,8*N)
!&gt;          if only the eigenvalues are to be computed.
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, INFO
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = 1X, internal error in SLARRE,
!&gt;                if INFO = 2X, internal error in CLARRV.
!&gt;                Here, the digit X = ABS( IINFO ) &lt; 10, where IINFO is
!&gt;                the nonzero error code returned by SLARRE or
!&gt;                CLARRV, respectively.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Inderjit Dhillon, IBM Almaden, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, LBNL/NERSC, USA
</p> <h3>subroutine dstegr (character jobz, character range, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>DSTEGR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSTEGR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix T. Any such unreduced matrix has
!&gt; a well defined set of pairwise different real eigenvalues, the corresponding
!&gt; real eigenvectors are pairwise orthogonal.
!&gt;
!&gt; The spectrum may be computed either completely or partially by specifying
!&gt; either an interval (VL,VU] or a range of indices IL:IU for the desired
!&gt; eigenvalues.
!&gt;
!&gt; DSTEGR is a compatibility wrapper around the improved DSTEMR routine.
!&gt; See DSTEMR for further details.
!&gt;
!&gt; One important change is that the ABSTOL parameter no longer provides any
!&gt; benefit and hence is no longer used.
!&gt;
!&gt; Note : DSTEGR and DSTEMR work only on machines which follow
!&gt; IEEE-754 floating-point standard in their handling of infinities and
!&gt; NaNs.  Normal execution may create these exceptional values and hence
!&gt; may abort due to a floating point exception in environments which
!&gt; do not conform to the IEEE-754 standard.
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the N diagonal elements of the tridiagonal matrix
!&gt;          T. On exit, D is overwritten.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the (N-1) subdiagonal elements of the tridiagonal
!&gt;          matrix T in elements 1 to N-1 of E. E(N) need not be set on
!&gt;          input, but is used internally as workspace.
!&gt;          On exit, E is overwritten.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
!&gt;
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is DOUBLE PRECISION
!&gt;          Unused.  Was the absolute error tolerance for the
!&gt;          eigenvalues/eigenvectors in previous versions.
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
!&gt;          If JOBZ = 'V', and if INFO = 0, then the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix T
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
!&gt;          JOBZ = 'V', then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th computed eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is relevant in the case when the matrix
!&gt;          is split. ISUPPZ is only accessed when JOBZ is 'V' and N &gt; 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LWORK)
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal
!&gt;          (and minimal) LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,18*N)
!&gt;          if JOBZ = 'V', and LWORK &gt;= max(1,12*N) if JOBZ = 'N'.
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (LIWORK)
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.  LIWORK &gt;= max(1,10*N)
!&gt;          if the eigenvectors are desired, and LIWORK &gt;= max(1,8*N)
!&gt;          if only the eigenvalues are to be computed.
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, INFO
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = 1X, internal error in DLARRE,
!&gt;                if INFO = 2X, internal error in DLARRV.
!&gt;                Here, the digit X = ABS( IINFO ) &lt; 10, where IINFO is
!&gt;                the nonzero error code returned by DLARRE or
!&gt;                DLARRV, respectively.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Inderjit Dhillon, IBM Almaden, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, LBNL/NERSC, USA
</p> <h3>subroutine sstegr (character jobz, character range, integer n, real, dimension( * ) d, real, dimension( * ) e, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>SSTEGR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSTEGR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix T. Any such unreduced matrix has
!&gt; a well defined set of pairwise different real eigenvalues, the corresponding
!&gt; real eigenvectors are pairwise orthogonal.
!&gt;
!&gt; The spectrum may be computed either completely or partially by specifying
!&gt; either an interval (VL,VU] or a range of indices IL:IU for the desired
!&gt; eigenvalues.
!&gt;
!&gt; SSTEGR is a compatibility wrapper around the improved SSTEMR routine.
!&gt; See SSTEMR for further details.
!&gt;
!&gt; One important change is that the ABSTOL parameter no longer provides any
!&gt; benefit and hence is no longer used.
!&gt;
!&gt; Note : SSTEGR and SSTEMR work only on machines which follow
!&gt; IEEE-754 floating-point standard in their handling of infinities and
!&gt; NaNs.  Normal execution may create these exceptional values and hence
!&gt; may abort due to a floating point exception in environments which
!&gt; do not conform to the IEEE-754 standard.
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the N diagonal elements of the tridiagonal matrix
!&gt;          T. On exit, D is overwritten.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          On entry, the (N-1) subdiagonal elements of the tridiagonal
!&gt;          matrix T in elements 1 to N-1 of E. E(N) need not be set on
!&gt;          input, but is used internally as workspace.
!&gt;          On exit, E is overwritten.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
!&gt;
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is REAL
!&gt;          Unused.  Was the absolute error tolerance for the
!&gt;          eigenvalues/eigenvectors in previous versions.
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
!&gt;          If JOBZ = 'V', and if INFO = 0, then the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix T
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
!&gt;          JOBZ = 'V', then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th computed eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is relevant in the case when the matrix
!&gt;          is split. ISUPPZ is only accessed when JOBZ is 'V' and N &gt; 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal
!&gt;          (and minimal) LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,18*N)
!&gt;          if JOBZ = 'V', and LWORK &gt;= max(1,12*N) if JOBZ = 'N'.
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (LIWORK)
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.  LIWORK &gt;= max(1,10*N)
!&gt;          if the eigenvectors are desired, and LIWORK &gt;= max(1,8*N)
!&gt;          if only the eigenvalues are to be computed.
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, INFO
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = 1X, internal error in SLARRE,
!&gt;                if INFO = 2X, internal error in SLARRV.
!&gt;                Here, the digit X = ABS( IINFO ) &lt; 10, where IINFO is
!&gt;                the nonzero error code returned by SLARRE or
!&gt;                SLARRV, respectively.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Inderjit Dhillon, IBM Almaden, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, LBNL/NERSC, USA
</p> <h3>subroutine zstegr (character jobz, character range, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>ZSTEGR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSTEGR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix T. Any such unreduced matrix has
!&gt; a well defined set of pairwise different real eigenvalues, the corresponding
!&gt; real eigenvectors are pairwise orthogonal.
!&gt;
!&gt; The spectrum may be computed either completely or partially by specifying
!&gt; either an interval (VL,VU] or a range of indices IL:IU for the desired
!&gt; eigenvalues.
!&gt;
!&gt; ZSTEGR is a compatibility wrapper around the improved ZSTEMR routine.
!&gt; See ZSTEMR for further details.
!&gt;
!&gt; One important change is that the ABSTOL parameter no longer provides any
!&gt; benefit and hence is no longer used.
!&gt;
!&gt; Note : ZSTEGR and ZSTEMR work only on machines which follow
!&gt; IEEE-754 floating-point standard in their handling of infinities and
!&gt; NaNs.  Normal execution may create these exceptional values and hence
!&gt; may abort due to a floating point exception in environments which
!&gt; do not conform to the IEEE-754 standard.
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the N diagonal elements of the tridiagonal matrix
!&gt;          T. On exit, D is overwritten.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the (N-1) subdiagonal elements of the tridiagonal
!&gt;          matrix T in elements 1 to N-1 of E. E(N) need not be set on
!&gt;          input, but is used internally as workspace.
!&gt;          On exit, E is overwritten.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
!&gt;
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues. VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is DOUBLE PRECISION
!&gt;          Unused.  Was the absolute error tolerance for the
!&gt;          eigenvalues/eigenvectors in previous versions.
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

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, max(1,M) )
!&gt;          If JOBZ = 'V', and if INFO = 0, then the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix T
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
!&gt;          JOBZ = 'V', then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th computed eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is relevant in the case when the matrix
!&gt;          is split. ISUPPZ is only accessed when JOBZ is 'V' and N &gt; 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LWORK)
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal
!&gt;          (and minimal) LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,18*N)
!&gt;          if JOBZ = 'V', and LWORK &gt;= max(1,12*N) if JOBZ = 'N'.
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (LIWORK)
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.  LIWORK &gt;= max(1,10*N)
!&gt;          if the eigenvectors are desired, and LIWORK &gt;= max(1,8*N)
!&gt;          if only the eigenvalues are to be computed.
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, INFO
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = 1X, internal error in DLARRE,
!&gt;                if INFO = 2X, internal error in ZLARRV.
!&gt;                Here, the digit X = ABS( IINFO ) &lt; 10, where IINFO is
!&gt;                the nonzero error code returned by DLARRE or
!&gt;                ZLARRV, respectively.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Inderjit Dhillon, IBM Almaden, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, LBNL/NERSC, USA
</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
