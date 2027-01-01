---
title: "stemr(3)"
name: "stemr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stemr/"
description: "stemr – stemr: eig, relatively robust representation (RRR)"
---

<p>stemr – stemr: eig, relatively robust representation (RRR)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cstemr (jobz, range, n, d, e, vl, vu, il, iu, m, w, z, ldz, nzc, isuppz, tryrac, work, lwork, iwork, liwork, info) CSTEMR subroutine dstemr (jobz, range, n, d, e, vl, vu, il, iu, m, w, z, ldz, nzc, isuppz, tryrac, work, lwork, iwork, liwork, info) DSTEMR subroutine sstemr (jobz, range, n, d, e, vl, vu, il, iu, m, w, z, ldz, nzc, isuppz, tryrac, work, lwork, iwork, liwork, info) SSTEMR subroutine zstemr (jobz, range, n, d, e, vl, vu, il, iu, m, w, z, ldz, nzc, isuppz, tryrac, work, lwork, iwork, liwork, info) ZSTEMR</p> <h2>Function Documentation</h2> <h3>subroutine cstemr (character jobz, character range, integer n, real, dimension( * ) d, real, dimension( * ) e, real vl, real vu, integer il, integer iu, integer m, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, integer nzc, integer, dimension( * ) isuppz, logical tryrac, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>CSTEMR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSTEMR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix T. Any such unreduced matrix has
!&gt; a well defined set of pairwise different real eigenvalues, the corresponding
!&gt; real eigenvectors are pairwise orthogonal.
!&gt;
!&gt; The spectrum may be computed either completely or partially by specifying
!&gt; either an interval (VL,VU] or a range of indices IL:IU for the desired
!&gt; eigenvalues.
!&gt;
!&gt; Depending on the number of desired eigenvalues, these are computed either
!&gt; by bisection or the dqds algorithm. Numerically orthogonal eigenvectors are
!&gt; computed by the use of various suitable L D L^T factorizations near clusters
!&gt; of close eigenvalues (referred to as RRRs, Relatively Robust
!&gt; Representations). An informal sketch of the algorithm follows.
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
!&gt; For more details, see:
!&gt; - Inderjit S. Dhillon and Beresford N. Parlett: 
!&gt;   Linear Algebra and its Applications, 387(1), pp. 1-28, August 2004.
!&gt; - Inderjit Dhillon and Beresford Parlett:  SIAM Journal on Matrix Analysis and Applications, Vol. 25,
!&gt;   2004.  Also LAPACK Working Note 154.
!&gt; - Inderjit Dhillon: ,
!&gt;   Computer Science Division Technical Report No. UCB/CSD-97-971,
!&gt;   UC Berkeley, May 1997.
!&gt;
!&gt; Further Details
!&gt; 1.CSTEMR works only on machines which follow IEEE-754
!&gt; floating-point standard in their handling of infinities and NaNs.
!&gt; This permits the use of efficient inner loops avoiding a check for
!&gt; zero divisors.
!&gt;
!&gt; 2. LAPACK routines can be used to reduce a complex Hermitean matrix to
!&gt; real symmetric tridiagonal form.
!&gt;
!&gt; (Any complex Hermitean tridiagonal matrix has real values on its diagonal
!&gt; and potentially complex numbers on its off-diagonals. By applying a
!&gt; similarity transform with an appropriate diagonal matrix
!&gt; diag(1,e^{i \phy_1}, ... , e^{i \phy_{n-1}}), the complex Hermitean
!&gt; matrix can be transformed into a real symmetric matrix and complex
!&gt; arithmetic can be entirely avoided.)
!&gt;
!&gt; While the eigenvectors of the real symmetric tridiagonal matrix are real,
!&gt; the eigenvectors of original complex Hermitean matrix have complex entries
!&gt; in general.
!&gt; Since LAPACK drivers overwrite the matrix data with the eigenvectors,
!&gt; CSTEMR accepts complex workspace to facilitate interoperability
!&gt; with CUNMTR or CUPMTR.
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
!&gt;          is not known in advance and can be computed with a workspace
!&gt;          query by setting NZC = -1, see below.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>NZC</i></p>

<pre>!&gt;          NZC is INTEGER
!&gt;          The number of eigenvectors to be held in the array Z.
!&gt;          If RANGE = 'A', then NZC &gt;= max(1,N).
!&gt;          If RANGE = 'V', then NZC &gt;= the number of eigenvalues in (VL,VU].
!&gt;          If RANGE = 'I', then NZC &gt;= IU-IL+1.
!&gt;          If NZC = -1, then a workspace query is assumed; the
!&gt;          routine calculates the number of columns of the array Z that
!&gt;          are needed to hold the eigenvectors.
!&gt;          This value is returned as the first entry of the Z array, and
!&gt;          no error message related to NZC is issued by XERBLA.
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th computed eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is relevant in the case when the matrix
!&gt;          is split. ISUPPZ is only accessed when JOBZ is 'V' and N &gt; 0.
!&gt; </pre>
<p><i>TRYRAC</i></p>

<pre>!&gt;          TRYRAC is LOGICAL
!&gt;          If TRYRAC = .TRUE., indicates that the code should check whether
!&gt;          the tridiagonal matrix defines its eigenvalues to high relative
!&gt;          accuracy.  If so, the code uses relative-accuracy preserving
!&gt;          algorithms that might be (a bit) slower depending on the matrix.
!&gt;          If the matrix does not define its eigenvalues to high relative
!&gt;          accuracy, the code can uses possibly faster algorithms.
!&gt;          If TRYRAC = .FALSE., the code is not required to guarantee
!&gt;          relatively accurate eigenvalues and can use the fastest possible
!&gt;          techniques.
!&gt;          On exit, a .TRUE. TRYRAC will be set to .FALSE. if the matrix
!&gt;          does not define its eigenvalues to high relative accuracy.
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
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA
<br/>
Aravindh Krishnamoorthy, FAU, Erlangen, Germany
</p> <h3>subroutine dstemr (character jobz, character range, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision vl, double precision vu, integer il, integer iu, integer m, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, integer nzc, integer, dimension( * ) isuppz, logical tryrac, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>DSTEMR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSTEMR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix T. Any such unreduced matrix has
!&gt; a well defined set of pairwise different real eigenvalues, the corresponding
!&gt; real eigenvectors are pairwise orthogonal.
!&gt;
!&gt; The spectrum may be computed either completely or partially by specifying
!&gt; either an interval (VL,VU] or a range of indices IL:IU for the desired
!&gt; eigenvalues.
!&gt;
!&gt; Depending on the number of desired eigenvalues, these are computed either
!&gt; by bisection or the dqds algorithm. Numerically orthogonal eigenvectors are
!&gt; computed by the use of various suitable L D L^T factorizations near clusters
!&gt; of close eigenvalues (referred to as RRRs, Relatively Robust
!&gt; Representations). An informal sketch of the algorithm follows.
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
!&gt; For more details, see:
!&gt; - Inderjit S. Dhillon and Beresford N. Parlett: 
!&gt;   Linear Algebra and its Applications, 387(1), pp. 1-28, August 2004.
!&gt; - Inderjit Dhillon and Beresford Parlett:  SIAM Journal on Matrix Analysis and Applications, Vol. 25,
!&gt;   2004.  Also LAPACK Working Note 154.
!&gt; - Inderjit Dhillon: ,
!&gt;   Computer Science Division Technical Report No. UCB/CSD-97-971,
!&gt;   UC Berkeley, May 1997.
!&gt;
!&gt; Further Details
!&gt; 1.DSTEMR works only on machines which follow IEEE-754
!&gt; floating-point standard in their handling of infinities and NaNs.
!&gt; This permits the use of efficient inner loops avoiding a check for
!&gt; zero divisors.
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
!&gt;          is not known in advance and can be computed with a workspace
!&gt;          query by setting NZC = -1, see below.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>NZC</i></p>

<pre>!&gt;          NZC is INTEGER
!&gt;          The number of eigenvectors to be held in the array Z.
!&gt;          If RANGE = 'A', then NZC &gt;= max(1,N).
!&gt;          If RANGE = 'V', then NZC &gt;= the number of eigenvalues in (VL,VU].
!&gt;          If RANGE = 'I', then NZC &gt;= IU-IL+1.
!&gt;          If NZC = -1, then a workspace query is assumed; the
!&gt;          routine calculates the number of columns of the array Z that
!&gt;          are needed to hold the eigenvectors.
!&gt;          This value is returned as the first entry of the Z array, and
!&gt;          no error message related to NZC is issued by XERBLA.
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th computed eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is relevant in the case when the matrix
!&gt;          is split. ISUPPZ is only accessed when JOBZ is 'V' and N &gt; 0.
!&gt; </pre>
<p><i>TRYRAC</i></p>

<pre>!&gt;          TRYRAC is LOGICAL
!&gt;          If TRYRAC = .TRUE., indicates that the code should check whether
!&gt;          the tridiagonal matrix defines its eigenvalues to high relative
!&gt;          accuracy.  If so, the code uses relative-accuracy preserving
!&gt;          algorithms that might be (a bit) slower depending on the matrix.
!&gt;          If the matrix does not define its eigenvalues to high relative
!&gt;          accuracy, the code can uses possibly faster algorithms.
!&gt;          If TRYRAC = .FALSE., the code is not required to guarantee
!&gt;          relatively accurate eigenvalues and can use the fastest possible
!&gt;          techniques.
!&gt;          On exit, a .TRUE. TRYRAC will be set to .FALSE. if the matrix
!&gt;          does not define its eigenvalues to high relative accuracy.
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
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA
<br/>
Aravindh Krishnamoorthy, FAU, Erlangen, Germany
</p> <h3>subroutine sstemr (character jobz, character range, integer n, real, dimension( * ) d, real, dimension( * ) e, real vl, real vu, integer il, integer iu, integer m, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, integer nzc, integer, dimension( * ) isuppz, logical tryrac, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>SSTEMR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSTEMR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix T. Any such unreduced matrix has
!&gt; a well defined set of pairwise different real eigenvalues, the corresponding
!&gt; real eigenvectors are pairwise orthogonal.
!&gt;
!&gt; The spectrum may be computed either completely or partially by specifying
!&gt; either an interval (VL,VU] or a range of indices IL:IU for the desired
!&gt; eigenvalues.
!&gt;
!&gt; Depending on the number of desired eigenvalues, these are computed either
!&gt; by bisection or the dqds algorithm. Numerically orthogonal eigenvectors are
!&gt; computed by the use of various suitable L D L^T factorizations near clusters
!&gt; of close eigenvalues (referred to as RRRs, Relatively Robust
!&gt; Representations). An informal sketch of the algorithm follows.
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
!&gt; For more details, see:
!&gt; - Inderjit S. Dhillon and Beresford N. Parlett: 
!&gt;   Linear Algebra and its Applications, 387(1), pp. 1-28, August 2004.
!&gt; - Inderjit Dhillon and Beresford Parlett:  SIAM Journal on Matrix Analysis and Applications, Vol. 25,
!&gt;   2004.  Also LAPACK Working Note 154.
!&gt; - Inderjit Dhillon: ,
!&gt;   Computer Science Division Technical Report No. UCB/CSD-97-971,
!&gt;   UC Berkeley, May 1997.
!&gt;
!&gt; Further Details
!&gt; 1.SSTEMR works only on machines which follow IEEE-754
!&gt; floating-point standard in their handling of infinities and NaNs.
!&gt; This permits the use of efficient inner loops avoiding a check for
!&gt; zero divisors.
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
!&gt;          is not known in advance and can be computed with a workspace
!&gt;          query by setting NZC = -1, see below.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>NZC</i></p>

<pre>!&gt;          NZC is INTEGER
!&gt;          The number of eigenvectors to be held in the array Z.
!&gt;          If RANGE = 'A', then NZC &gt;= max(1,N).
!&gt;          If RANGE = 'V', then NZC &gt;= the number of eigenvalues in (VL,VU].
!&gt;          If RANGE = 'I', then NZC &gt;= IU-IL+1.
!&gt;          If NZC = -1, then a workspace query is assumed; the
!&gt;          routine calculates the number of columns of the array Z that
!&gt;          are needed to hold the eigenvectors.
!&gt;          This value is returned as the first entry of the Z array, and
!&gt;          no error message related to NZC is issued by XERBLA.
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th computed eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is relevant in the case when the matrix
!&gt;          is split. ISUPPZ is only accessed when JOBZ is 'V' and N &gt; 0.
!&gt; </pre>
<p><i>TRYRAC</i></p>

<pre>!&gt;          TRYRAC is LOGICAL
!&gt;          If TRYRAC = .TRUE., indicates that the code should check whether
!&gt;          the tridiagonal matrix defines its eigenvalues to high relative
!&gt;          accuracy.  If so, the code uses relative-accuracy preserving
!&gt;          algorithms that might be (a bit) slower depending on the matrix.
!&gt;          If the matrix does not define its eigenvalues to high relative
!&gt;          accuracy, the code can uses possibly faster algorithms.
!&gt;          If TRYRAC = .FALSE., the code is not required to guarantee
!&gt;          relatively accurate eigenvalues and can use the fastest possible
!&gt;          techniques.
!&gt;          On exit, a .TRUE. TRYRAC will be set to .FALSE. if the matrix
!&gt;          does not define its eigenvalues to high relative accuracy.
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
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA
<br/>
Aravindh Krishnamoorthy, FAU, Erlangen, Germany
</p> <h3>subroutine zstemr (character jobz, character range, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision vl, double precision vu, integer il, integer iu, integer m, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, integer nzc, integer, dimension( * ) isuppz, logical tryrac, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>ZSTEMR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSTEMR computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix T. Any such unreduced matrix has
!&gt; a well defined set of pairwise different real eigenvalues, the corresponding
!&gt; real eigenvectors are pairwise orthogonal.
!&gt;
!&gt; The spectrum may be computed either completely or partially by specifying
!&gt; either an interval (VL,VU] or a range of indices IL:IU for the desired
!&gt; eigenvalues.
!&gt;
!&gt; Depending on the number of desired eigenvalues, these are computed either
!&gt; by bisection or the dqds algorithm. Numerically orthogonal eigenvectors are
!&gt; computed by the use of various suitable L D L^T factorizations near clusters
!&gt; of close eigenvalues (referred to as RRRs, Relatively Robust
!&gt; Representations). An informal sketch of the algorithm follows.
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
!&gt; For more details, see:
!&gt; - Inderjit S. Dhillon and Beresford N. Parlett: 
!&gt;   Linear Algebra and its Applications, 387(1), pp. 1-28, August 2004.
!&gt; - Inderjit Dhillon and Beresford Parlett:  SIAM Journal on Matrix Analysis and Applications, Vol. 25,
!&gt;   2004.  Also LAPACK Working Note 154.
!&gt; - Inderjit Dhillon: ,
!&gt;   Computer Science Division Technical Report No. UCB/CSD-97-971,
!&gt;   UC Berkeley, May 1997.
!&gt;
!&gt; Further Details
!&gt; 1.ZSTEMR works only on machines which follow IEEE-754
!&gt; floating-point standard in their handling of infinities and NaNs.
!&gt; This permits the use of efficient inner loops avoiding a check for
!&gt; zero divisors.
!&gt;
!&gt; 2. LAPACK routines can be used to reduce a complex Hermitean matrix to
!&gt; real symmetric tridiagonal form.
!&gt;
!&gt; (Any complex Hermitean tridiagonal matrix has real values on its diagonal
!&gt; and potentially complex numbers on its off-diagonals. By applying a
!&gt; similarity transform with an appropriate diagonal matrix
!&gt; diag(1,e^{i \phy_1}, ... , e^{i \phy_{n-1}}), the complex Hermitean
!&gt; matrix can be transformed into a real symmetric matrix and complex
!&gt; arithmetic can be entirely avoided.)
!&gt;
!&gt; While the eigenvectors of the real symmetric tridiagonal matrix are real,
!&gt; the eigenvectors of original complex Hermitean matrix have complex entries
!&gt; in general.
!&gt; Since LAPACK drivers overwrite the matrix data with the eigenvectors,
!&gt; ZSTEMR accepts complex workspace to facilitate interoperability
!&gt; with ZUNMTR or ZUPMTR.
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
!&gt;          is not known in advance and can be computed with a workspace
!&gt;          query by setting NZC = -1, see below.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>NZC</i></p>

<pre>!&gt;          NZC is INTEGER
!&gt;          The number of eigenvectors to be held in the array Z.
!&gt;          If RANGE = 'A', then NZC &gt;= max(1,N).
!&gt;          If RANGE = 'V', then NZC &gt;= the number of eigenvalues in (VL,VU].
!&gt;          If RANGE = 'I', then NZC &gt;= IU-IL+1.
!&gt;          If NZC = -1, then a workspace query is assumed; the
!&gt;          routine calculates the number of columns of the array Z that
!&gt;          are needed to hold the eigenvectors.
!&gt;          This value is returned as the first entry of the Z array, and
!&gt;          no error message related to NZC is issued by XERBLA.
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The i-th computed eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*i-1 ) through
!&gt;          ISUPPZ( 2*i ). This is relevant in the case when the matrix
!&gt;          is split. ISUPPZ is only accessed when JOBZ is 'V' and N &gt; 0.
!&gt; </pre>
<p><i>TRYRAC</i></p>

<pre>!&gt;          TRYRAC is LOGICAL
!&gt;          If TRYRAC = .TRUE., indicates that the code should check whether
!&gt;          the tridiagonal matrix defines its eigenvalues to high relative
!&gt;          accuracy.  If so, the code uses relative-accuracy preserving
!&gt;          algorithms that might be (a bit) slower depending on the matrix.
!&gt;          If the matrix does not define its eigenvalues to high relative
!&gt;          accuracy, the code can uses possibly faster algorithms.
!&gt;          If TRYRAC = .FALSE., the code is not required to guarantee
!&gt;          relatively accurate eigenvalues and can use the fastest possible
!&gt;          techniques.
!&gt;          On exit, a .TRUE. TRYRAC will be set to .FALSE. if the matrix
!&gt;          does not define its eigenvalues to high relative accuracy.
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
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA
<br/>
Aravindh Krishnamoorthy, FAU, Erlangen, Germany
</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
