---
title: "larrd(3)"
name: "larrd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larrd/"
description: "larrd – larrd: step in stemr, tridiag eig"
---

<p>larrd – larrd: step in stemr, tridiag eig</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlarrd (range, order, n, vl, vu, il, iu, gers, reltol, d, e, e2, pivmin, nsplit, isplit, m, w, werr, wl, wu, iblock, indexw, work, iwork, info) DLARRD computes the eigenvalues of a symmetric tridiagonal matrix to suitable accuracy. subroutine slarrd (range, order, n, vl, vu, il, iu, gers, reltol, d, e, e2, pivmin, nsplit, isplit, m, w, werr, wl, wu, iblock, indexw, work, iwork, info) SLARRD computes the eigenvalues of a symmetric tridiagonal matrix to suitable accuracy.</p> <h2>Function Documentation</h2> <h3>subroutine dlarrd (character range, character order, integer n, double precision vl, double precision vu, integer il, integer iu, double precision, dimension( * ) gers, double precision reltol, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) e2, double precision pivmin, integer nsplit, integer, dimension( * ) isplit, integer m, double precision, dimension( * ) w, double precision, dimension( * ) werr, double precision wl, double precision wu, integer, dimension( * ) iblock, integer, dimension( * ) indexw, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLARRD</b> computes the eigenvalues of a symmetric tridiagonal matrix to suitable accuracy.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARRD computes the eigenvalues of a symmetric tridiagonal
!&gt; matrix T to suitable accuracy. This is an auxiliary code to be
!&gt; called from DSTEMR.
!&gt; The user may ask for all eigenvalues, all eigenvalues
!&gt; in the half-open interval (VL, VU], or the IL-th through IU-th
!&gt; eigenvalues.
!&gt;
!&gt; To avoid overflow, the matrix must be scaled so that its
!&gt; largest element is no greater than overflow**(1/2) * underflow**(1/4) in absolute value, and for greatest
!&gt; accuracy, it should not be much smaller than that.
!&gt;
!&gt; See W. Kahan , Report CS41, Computer Science Dept., Stanford
!&gt; University, July 21, 1966.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>RANGE</i></p>
<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': ()   all eigenvalues will be found.
!&gt;          = 'V': () all eigenvalues in the half-open interval
!&gt;                           (VL, VU] will be found.
!&gt;          = 'I': () the IL-th through IU-th eigenvalues (of the
!&gt;                           entire matrix) will be found.
!&gt; </pre>
<p><i>ORDER</i></p>

<pre>!&gt;          ORDER is CHARACTER*1
!&gt;          = 'B': () the eigenvalues will be grouped by
!&gt;                              split-off block (see IBLOCK, ISPLIT) and
!&gt;                              ordered from smallest to largest within
!&gt;                              the block.
!&gt;          = 'E': ()
!&gt;                              the eigenvalues for the entire matrix
!&gt;                              will be ordered from smallest to
!&gt;                              largest.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the tridiagonal matrix T.  N &gt;= 0.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues.  Eigenvalues less than or equal
!&gt;          to VL, or greater than VU, will not be returned.  VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues.  Eigenvalues less than or equal
!&gt;          to VL, or greater than VU, will not be returned.  VL &lt; VU.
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
<p><i>GERS</i></p>

<pre>!&gt;          GERS is DOUBLE PRECISION array, dimension (2*N)
!&gt;          The N Gerschgorin intervals (the i-th Gerschgorin interval
!&gt;          is (GERS(2*i-1), GERS(2*i)).
!&gt; </pre>
<p><i>RELTOL</i></p>

<pre>!&gt;          RELTOL is DOUBLE PRECISION
!&gt;          The minimum relative width of an interval.  When an interval
!&gt;          is narrower than RELTOL times the larger (in
!&gt;          magnitude) endpoint, then it is considered to be
!&gt;          sufficiently small, i.e., converged.  Note: this should
!&gt;          always be at least radix*machine epsilon.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) squared off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;          The minimum pivot allowed in the Sturm sequence for T.
!&gt; </pre>
<p><i>NSPLIT</i></p>

<pre>!&gt;          NSPLIT is INTEGER
!&gt;          The number of diagonal blocks in the matrix T.
!&gt;          1 &lt;= NSPLIT &lt;= N.
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into submatrices.
!&gt;          The first submatrix consists of rows/columns 1 to ISPLIT(1),
!&gt;          the second of rows/columns ISPLIT(1)+1 through ISPLIT(2),
!&gt;          etc., and the NSPLIT-th consists of rows/columns
!&gt;          ISPLIT(NSPLIT-1)+1 through ISPLIT(NSPLIT)=N.
!&gt;          (Only the first NSPLIT elements will actually be used, but
!&gt;          since the user cannot know a priori what value NSPLIT will
!&gt;          have, N words must be reserved for ISPLIT.)
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The actual number of eigenvalues found. 0 &lt;= M &lt;= N.
!&gt;          (See also the description of INFO=2,3.)
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          On exit, the first M elements of W will contain the
!&gt;          eigenvalue approximations. DLARRD computes an interval
!&gt;          I_j = (a_j, b_j] that includes eigenvalue j. The eigenvalue
!&gt;          approximation is given as the interval midpoint
!&gt;          W(j)= ( a_j + b_j)/2. The corresponding error is bounded by
!&gt;          WERR(j) = abs( a_j - b_j)/2
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is DOUBLE PRECISION array, dimension (N)
!&gt;          The error bound on the corresponding eigenvalue approximation
!&gt;          in W.
!&gt; </pre>
<p><i>WL</i></p>

<pre>!&gt;          WL is DOUBLE PRECISION
!&gt; </pre>
<p><i>WU</i></p>

<pre>!&gt;          WU is DOUBLE PRECISION
!&gt;          The interval (WL, WU] contains all the wanted eigenvalues.
!&gt;          If RANGE='V', then WL=VL and WU=VU.
!&gt;          If RANGE='A', then WL and WU are the global Gerschgorin bounds
!&gt;                        on the spectrum.
!&gt;          If RANGE='I', then WL and WU are computed by DLAEBZ from the
!&gt;                        index range specified.
!&gt; </pre>
<p><i>IBLOCK</i></p>

<pre>!&gt;          IBLOCK is INTEGER array, dimension (N)
!&gt;          At each row/column j where E(j) is zero or small, the
!&gt;          matrix T is considered to split into a block diagonal
!&gt;          matrix.  On exit, if INFO = 0, IBLOCK(i) specifies to which
!&gt;          block (from 1 to the number of blocks) the eigenvalue W(i)
!&gt;          belongs.  (DLARRD may use the remaining N-M elements as
!&gt;          workspace.)
!&gt; </pre>
<p><i>INDEXW</i></p>

<pre>!&gt;          INDEXW is INTEGER array, dimension (N)
!&gt;          The indices of the eigenvalues within each block (submatrix);
!&gt;          for example, INDEXW(i)= j and IBLOCK(i)=k imply that the
!&gt;          i-th eigenvalue W(i) is the j-th eigenvalue in block k.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (4*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (3*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  some or all of the eigenvalues failed to converge or
!&gt;                were not computed:
!&gt;                =1 or 3: Bisection failed to converge for some
!&gt;                        eigenvalues; these eigenvalues are flagged by a
!&gt;                        negative block number.  The effect is that the
!&gt;                        eigenvalues may not be as accurate as the
!&gt;                        absolute and relative tolerances.  This is
!&gt;                        generally caused by unexpectedly inaccurate
!&gt;                        arithmetic.
!&gt;                =2 or 3: RANGE='I' only: Not all of the eigenvalues
!&gt;                        IL:IU were found.
!&gt;                        Effect: M &lt; IU+1-IL
!&gt;                        Cause:  non-monotonic arithmetic, causing the
!&gt;                                Sturm sequence to be non-monotonic.
!&gt;                        Cure:   recalculate, using RANGE='A', and pick
!&gt;                                out eigenvalues IL:IU.  In some cases,
!&gt;                                increasing the PARAMETER  may
!&gt;                                make things work.
!&gt;                = 4:    RANGE='I', and the Gershgorin interval
!&gt;                        initially used was too small.  No eigenvalues
!&gt;                        were computed.
!&gt;                        Probable cause: your machine has sloppy
!&gt;                                        floating-point arithmetic.
!&gt;                        Cure: Increase the PARAMETER ,
!&gt;                              recompile, and try again.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  FUDGE   DOUBLE PRECISION, default = 2
!&gt;          A  to widen the Gershgorin intervals.  Ideally,
!&gt;          a value of 1 should work, but on machines with sloppy
!&gt;          arithmetic, this needs to be larger.  The default for
!&gt;          publicly released versions should be large enough to handle
!&gt;          the worst machine around.  Note that this has no effect
!&gt;          on accuracy of the solution.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>W. Kahan, University of California, Berkeley, USA
<br/>
Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA
</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slarrd (character range, character order, integer n, real vl, real vu, integer il, integer iu, real, dimension( * ) gers, real reltol, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) e2, real pivmin, integer nsplit, integer, dimension( * ) isplit, integer m, real, dimension( * ) w, real, dimension( * ) werr, real wl, real wu, integer, dimension( * ) iblock, integer, dimension( * ) indexw, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLARRD</b> computes the eigenvalues of a symmetric tridiagonal matrix to suitable accuracy.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARRD computes the eigenvalues of a symmetric tridiagonal
!&gt; matrix T to suitable accuracy. This is an auxiliary code to be
!&gt; called from SSTEMR.
!&gt; The user may ask for all eigenvalues, all eigenvalues
!&gt; in the half-open interval (VL, VU], or the IL-th through IU-th
!&gt; eigenvalues.
!&gt;
!&gt; To avoid overflow, the matrix must be scaled so that its
!&gt; largest element is no greater than overflow**(1/2) * underflow**(1/4) in absolute value, and for greatest
!&gt; accuracy, it should not be much smaller than that.
!&gt;
!&gt; See W. Kahan , Report CS41, Computer Science Dept., Stanford
!&gt; University, July 21, 1966.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>RANGE</i></p>
<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': ()   all eigenvalues will be found.
!&gt;          = 'V': () all eigenvalues in the half-open interval
!&gt;                           (VL, VU] will be found.
!&gt;          = 'I': () the IL-th through IU-th eigenvalues (of the
!&gt;                           entire matrix) will be found.
!&gt; </pre>
<p><i>ORDER</i></p>

<pre>!&gt;          ORDER is CHARACTER*1
!&gt;          = 'B': () the eigenvalues will be grouped by
!&gt;                              split-off block (see IBLOCK, ISPLIT) and
!&gt;                              ordered from smallest to largest within
!&gt;                              the block.
!&gt;          = 'E': ()
!&gt;                              the eigenvalues for the entire matrix
!&gt;                              will be ordered from smallest to
!&gt;                              largest.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the tridiagonal matrix T.  N &gt;= 0.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues.  Eigenvalues less than or equal
!&gt;          to VL, or greater than VU, will not be returned.  VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues.  Eigenvalues less than or equal
!&gt;          to VL, or greater than VU, will not be returned.  VL &lt; VU.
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
<p><i>GERS</i></p>

<pre>!&gt;          GERS is REAL array, dimension (2*N)
!&gt;          The N Gerschgorin intervals (the i-th Gerschgorin interval
!&gt;          is (GERS(2*i-1), GERS(2*i)).
!&gt; </pre>
<p><i>RELTOL</i></p>

<pre>!&gt;          RELTOL is REAL
!&gt;          The minimum relative width of an interval.  When an interval
!&gt;          is narrower than RELTOL times the larger (in
!&gt;          magnitude) endpoint, then it is considered to be
!&gt;          sufficiently small, i.e., converged.  Note: this should
!&gt;          always be at least radix*machine epsilon.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is REAL array, dimension (N-1)
!&gt;          The (n-1) squared off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;          The minimum pivot allowed in the Sturm sequence for T.
!&gt; </pre>
<p><i>NSPLIT</i></p>

<pre>!&gt;          NSPLIT is INTEGER
!&gt;          The number of diagonal blocks in the matrix T.
!&gt;          1 &lt;= NSPLIT &lt;= N.
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into submatrices.
!&gt;          The first submatrix consists of rows/columns 1 to ISPLIT(1),
!&gt;          the second of rows/columns ISPLIT(1)+1 through ISPLIT(2),
!&gt;          etc., and the NSPLIT-th consists of rows/columns
!&gt;          ISPLIT(NSPLIT-1)+1 through ISPLIT(NSPLIT)=N.
!&gt;          (Only the first NSPLIT elements will actually be used, but
!&gt;          since the user cannot know a priori what value NSPLIT will
!&gt;          have, N words must be reserved for ISPLIT.)
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The actual number of eigenvalues found. 0 &lt;= M &lt;= N.
!&gt;          (See also the description of INFO=2,3.)
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          On exit, the first M elements of W will contain the
!&gt;          eigenvalue approximations. SLARRD computes an interval
!&gt;          I_j = (a_j, b_j] that includes eigenvalue j. The eigenvalue
!&gt;          approximation is given as the interval midpoint
!&gt;          W(j)= ( a_j + b_j)/2. The corresponding error is bounded by
!&gt;          WERR(j) = abs( a_j - b_j)/2
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is REAL array, dimension (N)
!&gt;          The error bound on the corresponding eigenvalue approximation
!&gt;          in W.
!&gt; </pre>
<p><i>WL</i></p>

<pre>!&gt;          WL is REAL
!&gt; </pre>
<p><i>WU</i></p>

<pre>!&gt;          WU is REAL
!&gt;          The interval (WL, WU] contains all the wanted eigenvalues.
!&gt;          If RANGE='V', then WL=VL and WU=VU.
!&gt;          If RANGE='A', then WL and WU are the global Gerschgorin bounds
!&gt;                        on the spectrum.
!&gt;          If RANGE='I', then WL and WU are computed by SLAEBZ from the
!&gt;                        index range specified.
!&gt; </pre>
<p><i>IBLOCK</i></p>

<pre>!&gt;          IBLOCK is INTEGER array, dimension (N)
!&gt;          At each row/column j where E(j) is zero or small, the
!&gt;          matrix T is considered to split into a block diagonal
!&gt;          matrix.  On exit, if INFO = 0, IBLOCK(i) specifies to which
!&gt;          block (from 1 to the number of blocks) the eigenvalue W(i)
!&gt;          belongs.  (SLARRD may use the remaining N-M elements as
!&gt;          workspace.)
!&gt; </pre>
<p><i>INDEXW</i></p>

<pre>!&gt;          INDEXW is INTEGER array, dimension (N)
!&gt;          The indices of the eigenvalues within each block (submatrix);
!&gt;          for example, INDEXW(i)= j and IBLOCK(i)=k imply that the
!&gt;          i-th eigenvalue W(i) is the j-th eigenvalue in block k.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (4*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (3*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  some or all of the eigenvalues failed to converge or
!&gt;                were not computed:
!&gt;                =1 or 3: Bisection failed to converge for some
!&gt;                        eigenvalues; these eigenvalues are flagged by a
!&gt;                        negative block number.  The effect is that the
!&gt;                        eigenvalues may not be as accurate as the
!&gt;                        absolute and relative tolerances.  This is
!&gt;                        generally caused by unexpectedly inaccurate
!&gt;                        arithmetic.
!&gt;                =2 or 3: RANGE='I' only: Not all of the eigenvalues
!&gt;                        IL:IU were found.
!&gt;                        Effect: M &lt; IU+1-IL
!&gt;                        Cause:  non-monotonic arithmetic, causing the
!&gt;                                Sturm sequence to be non-monotonic.
!&gt;                        Cure:   recalculate, using RANGE='A', and pick
!&gt;                                out eigenvalues IL:IU.  In some cases,
!&gt;                                increasing the PARAMETER  may
!&gt;                                make things work.
!&gt;                = 4:    RANGE='I', and the Gershgorin interval
!&gt;                        initially used was too small.  No eigenvalues
!&gt;                        were computed.
!&gt;                        Probable cause: your machine has sloppy
!&gt;                                        floating-point arithmetic.
!&gt;                        Cure: Increase the PARAMETER ,
!&gt;                              recompile, and try again.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  FUDGE   REAL, default = 2
!&gt;          A  to widen the Gershgorin intervals.  Ideally,
!&gt;          a value of 1 should work, but on machines with sloppy
!&gt;          arithmetic, this needs to be larger.  The default for
!&gt;          publicly released versions should be large enough to handle
!&gt;          the worst machine around.  Note that this has no effect
!&gt;          on accuracy of the solution.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>W. Kahan, University of California, Berkeley, USA
<br/>
Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA
</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
