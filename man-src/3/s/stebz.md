---
title: "stebz(3)"
name: "stebz"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stebz/"
description: "stebz – stebz: eig, Kahan"
---

<p>stebz – stebz: eig, Kahan</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dstebz (range, order, n, vl, vu, il, iu, abstol, d, e, m, nsplit, w, iblock, isplit, work, iwork, info) DSTEBZ subroutine sstebz (range, order, n, vl, vu, il, iu, abstol, d, e, m, nsplit, w, iblock, isplit, work, iwork, info) SSTEBZ</p> <h2>Function Documentation</h2> <h3>subroutine dstebz (character range, character order, integer n, double precision vl, double precision vu, integer il, integer iu, double precision abstol, double precision, dimension( * ) d, double precision, dimension( * ) e, integer m, integer nsplit, double precision, dimension( * ) w, integer, dimension( * ) iblock, integer, dimension( * ) isplit, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DSTEBZ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSTEBZ computes the eigenvalues of a symmetric tridiagonal
!&gt; matrix T.  The user may ask for all eigenvalues, all eigenvalues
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
!&gt;
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues.  Eigenvalues less than or equal
!&gt;          to VL, or greater than VU, will not be returned.  VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
!&gt;
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues.  Eigenvalues less than or equal
!&gt;          to VL, or greater than VU, will not be returned.  VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is DOUBLE PRECISION
!&gt;          The absolute tolerance for the eigenvalues.  An eigenvalue
!&gt;          (or cluster) is considered to be located if it has been
!&gt;          determined to lie in an interval whose width is ABSTOL or
!&gt;          less.  If ABSTOL is less than or equal to zero, then ULP*|T|
!&gt;          will be used, where |T| means the 1-norm of T.
!&gt;
!&gt;          Eigenvalues will be computed most accurately when ABSTOL is
!&gt;          set to twice the underflow threshold 2*DLAMCH('S'), not zero.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The actual number of eigenvalues found. 0 &lt;= M &lt;= N.
!&gt;          (See also the description of INFO=2,3.)
!&gt; </pre>
<p><i>NSPLIT</i></p>

<pre>!&gt;          NSPLIT is INTEGER
!&gt;          The number of diagonal blocks in the matrix T.
!&gt;          1 &lt;= NSPLIT &lt;= N.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          On exit, the first M elements of W will contain the
!&gt;          eigenvalues.  (DSTEBZ may use the remaining N-M elements as
!&gt;          workspace.)
!&gt; </pre>
<p><i>IBLOCK</i></p>

<pre>!&gt;          IBLOCK is INTEGER array, dimension (N)
!&gt;          At each row/column j where E(j) is zero or small, the
!&gt;          matrix T is considered to split into a block diagonal
!&gt;          matrix.  On exit, if INFO = 0, IBLOCK(i) specifies to which
!&gt;          block (from 1 to the number of blocks) the eigenvalue W(i)
!&gt;          belongs.  (DSTEBZ may use the remaining N-M elements as
!&gt;          workspace.)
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

<pre>!&gt;  RELFAC  DOUBLE PRECISION, default = 2.0e0
!&gt;          The relative tolerance.  An interval (a,b] lies within
!&gt;           if  b-a &lt; RELFAC*ulp*max(|a|,|b|),
!&gt;          where  is the machine precision (distance from 1 to
!&gt;          the next larger floating point number.)
!&gt;
!&gt;  FUDGE   DOUBLE PRECISION, default = 2
!&gt;          A  to widen the Gershgorin intervals.  Ideally,
!&gt;          a value of 1 should work, but on machines with sloppy
!&gt;          arithmetic, this needs to be larger.  The default for
!&gt;          publicly released versions should be large enough to handle
!&gt;          the worst machine around.  Note that this has no effect
!&gt;          on accuracy of the solution.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sstebz (character range, character order, integer n, real vl, real vu, integer il, integer iu, real abstol, real, dimension( * ) d, real, dimension( * ) e, integer m, integer nsplit, real, dimension( * ) w, integer, dimension( * ) iblock, integer, dimension( * ) isplit, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SSTEBZ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSTEBZ computes the eigenvalues of a symmetric tridiagonal
!&gt; matrix T.  The user may ask for all eigenvalues, all eigenvalues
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
!&gt;
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for eigenvalues.  Eigenvalues less than or equal
!&gt;          to VL, or greater than VU, will not be returned.  VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
!&gt;
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for eigenvalues.  Eigenvalues less than or equal
!&gt;          to VL, or greater than VU, will not be returned.  VL &lt; VU.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N, if N &gt; 0; IL = 1 and IU = 0 if N = 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is REAL
!&gt;          The absolute tolerance for the eigenvalues.  An eigenvalue
!&gt;          (or cluster) is considered to be located if it has been
!&gt;          determined to lie in an interval whose width is ABSTOL or
!&gt;          less.  If ABSTOL is less than or equal to zero, then ULP*|T|
!&gt;          will be used, where |T| means the 1-norm of T.
!&gt;
!&gt;          Eigenvalues will be computed most accurately when ABSTOL is
!&gt;          set to twice the underflow threshold 2*SLAMCH('S'), not zero.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The actual number of eigenvalues found. 0 &lt;= M &lt;= N.
!&gt;          (See also the description of INFO=2,3.)
!&gt; </pre>
<p><i>NSPLIT</i></p>

<pre>!&gt;          NSPLIT is INTEGER
!&gt;          The number of diagonal blocks in the matrix T.
!&gt;          1 &lt;= NSPLIT &lt;= N.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          On exit, the first M elements of W will contain the
!&gt;          eigenvalues.  (SSTEBZ may use the remaining N-M elements as
!&gt;          workspace.)
!&gt; </pre>
<p><i>IBLOCK</i></p>

<pre>!&gt;          IBLOCK is INTEGER array, dimension (N)
!&gt;          At each row/column j where E(j) is zero or small, the
!&gt;          matrix T is considered to split into a block diagonal
!&gt;          matrix.  On exit, if INFO = 0, IBLOCK(i) specifies to which
!&gt;          block (from 1 to the number of blocks) the eigenvalue W(i)
!&gt;          belongs.  (SSTEBZ may use the remaining N-M elements as
!&gt;          workspace.)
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

<pre>!&gt;  RELFAC  REAL, default = 2.0e0
!&gt;          The relative tolerance.  An interval (a,b] lies within
!&gt;           if  b-a &lt; RELFAC*ulp*max(|a|,|b|),
!&gt;          where  is the machine precision (distance from 1 to
!&gt;          the next larger floating point number.)
!&gt;
!&gt;  FUDGE   REAL, default = 2
!&gt;          A  to widen the Gershgorin intervals.  Ideally,
!&gt;          a value of 1 should work, but on machines with sloppy
!&gt;          arithmetic, this needs to be larger.  The default for
!&gt;          publicly released versions should be large enough to handle
!&gt;          the worst machine around.  Note that this has no effect
!&gt;          on accuracy of the solution.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
