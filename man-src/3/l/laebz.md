---
title: "laebz(3)"
name: "laebz"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laebz/"
description: "laebz – laebz: counts eigvals <= value"
---

<p>laebz – laebz: counts eigvals &lt;= value</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaebz (ijob, nitmax, n, mmax, minp, nbmin, abstol, reltol, pivmin, d, e, e2, nval, ab, c, mout, nab, work, iwork, info) DLAEBZ computes the number of eigenvalues of a real symmetric tridiagonal matrix which are less than or equal to a given value, and performs other tasks required by the routine sstebz. subroutine slaebz (ijob, nitmax, n, mmax, minp, nbmin, abstol, reltol, pivmin, d, e, e2, nval, ab, c, mout, nab, work, iwork, info) SLAEBZ computes the number of eigenvalues of a real symmetric tridiagonal matrix which are less than or equal to a given value, and performs other tasks required by the routine sstebz.</p> <h2>Function Documentation</h2> <h3>subroutine dlaebz (integer ijob, integer nitmax, integer n, integer mmax, integer minp, integer nbmin, double precision abstol, double precision reltol, double precision pivmin, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) e2, integer, dimension( * ) nval, double precision, dimension( mmax, * ) ab, double precision, dimension( * ) c, integer mout, integer, dimension( mmax, * ) nab, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLAEBZ</b> computes the number of eigenvalues of a real symmetric tridiagonal matrix which are less than or equal to a given value, and performs other tasks required by the routine sstebz.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAEBZ contains the iteration loops which compute and use the
!&gt; function N(w), which is the count of eigenvalues of a symmetric
!&gt; tridiagonal matrix T less than or equal to its argument  w.  It
!&gt; performs a choice of two types of loops:
!&gt;
!&gt; IJOB=1, followed by
!&gt; IJOB=2: It takes as input a list of intervals and returns a list of
!&gt;         sufficiently small intervals whose union contains the same
!&gt;         eigenvalues as the union of the original intervals.
!&gt;         The input intervals are (AB(j,1),AB(j,2)], j=1,...,MINP.
!&gt;         The output interval (AB(j,1),AB(j,2)] will contain
!&gt;         eigenvalues NAB(j,1)+1,...,NAB(j,2), where 1 &lt;= j &lt;= MOUT.
!&gt;
!&gt; IJOB=3: It performs a binary search in each input interval
!&gt;         (AB(j,1),AB(j,2)] for a point  w(j)  such that
!&gt;         N(w(j))=NVAL(j), and uses  C(j)  as the starting point of
!&gt;         the search.  If such a w(j) is found, then on output
!&gt;         AB(j,1)=AB(j,2)=w.  If no such w(j) is found, then on output
!&gt;         (AB(j,1),AB(j,2)] will be a small interval containing the
!&gt;         point where N(w) jumps through NVAL(j), unless that point
!&gt;         lies outside the initial interval.
!&gt;
!&gt; Note that the intervals are in all cases half-open intervals,
!&gt; i.e., of the form  (a,b] , which includes  b  but not  a .
!&gt;
!&gt; To avoid underflow, the matrix should be scaled so that its largest
!&gt; element is no greater than  overflow**(1/2) * underflow**(1/4)
!&gt; in absolute value.  To assure the most accurate computation
!&gt; of small eigenvalues, the matrix should be scaled to be
!&gt; not much smaller than that, either.
!&gt;
!&gt; See W. Kahan , Report CS41, Computer Science Dept., Stanford
!&gt; University, July 21, 1966
!&gt;
!&gt; Note: the arguments are, in general, *not* checked for unreasonable
!&gt; values.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IJOB</i></p>
<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies what is to be done:
!&gt;          = 1:  Compute NAB for the initial intervals.
!&gt;          = 2:  Perform bisection iteration to find eigenvalues of T.
!&gt;          = 3:  Perform bisection iteration to invert N(w), i.e.,
!&gt;                to find a point which has a specified number of
!&gt;                eigenvalues of T to its left.
!&gt;          Other values will cause DLAEBZ to return with INFO=-1.
!&gt; </pre>
<p><i>NITMAX</i></p>

<pre>!&gt;          NITMAX is INTEGER
!&gt;          The maximum number of  of bisection to be
!&gt;          performed, i.e., an interval of width W will not be made
!&gt;          smaller than 2^(-NITMAX) * W.  If not all intervals
!&gt;          have converged after NITMAX iterations, then INFO is set
!&gt;          to the number of non-converged intervals.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The dimension n of the tridiagonal matrix T.  It must be at
!&gt;          least 1.
!&gt; </pre>
<p><i>MMAX</i></p>

<pre>!&gt;          MMAX is INTEGER
!&gt;          The maximum number of intervals.  If more than MMAX intervals
!&gt;          are generated, then DLAEBZ will quit with INFO=MMAX+1.
!&gt; </pre>
<p><i>MINP</i></p>

<pre>!&gt;          MINP is INTEGER
!&gt;          The initial number of intervals.  It may not be greater than
!&gt;          MMAX.
!&gt; </pre>
<p><i>NBMIN</i></p>

<pre>!&gt;          NBMIN is INTEGER
!&gt;          The smallest number of intervals that should be processed
!&gt;          using a vector loop.  If zero, then only the scalar loop
!&gt;          will be used.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is DOUBLE PRECISION
!&gt;          The minimum (absolute) width of an interval.  When an
!&gt;          interval is narrower than ABSTOL, or than RELTOL times the
!&gt;          larger (in magnitude) endpoint, then it is considered to be
!&gt;          sufficiently small, i.e., converged.  This must be at least
!&gt;          zero.
!&gt; </pre>
<p><i>RELTOL</i></p>

<pre>!&gt;          RELTOL is DOUBLE PRECISION
!&gt;          The minimum relative width of an interval.  When an interval
!&gt;          is narrower than ABSTOL, or than RELTOL times the larger (in
!&gt;          magnitude) endpoint, then it is considered to be
!&gt;          sufficiently small, i.e., converged.  Note: this should
!&gt;          always be at least radix*machine epsilon.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;          The minimum absolute value of a  in the Sturm
!&gt;          sequence loop.
!&gt;          This must be at least  max |e(j)**2|*safe_min  and at
!&gt;          least safe_min, where safe_min is at least
!&gt;          the smallest number that can divide one without overflow.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          The offdiagonal elements of the tridiagonal matrix T in
!&gt;          positions 1 through N-1.  E(N) is arbitrary.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is DOUBLE PRECISION array, dimension (N)
!&gt;          The squares of the offdiagonal elements of the tridiagonal
!&gt;          matrix T.  E2(N) is ignored.
!&gt; </pre>
<p><i>NVAL</i></p>

<pre>!&gt;          NVAL is INTEGER array, dimension (MINP)
!&gt;          If IJOB=1 or 2, not referenced.
!&gt;          If IJOB=3, the desired values of N(w).  The elements of NVAL
!&gt;          will be reordered to correspond with the intervals in AB.
!&gt;          Thus, NVAL(j) on output will not, in general be the same as
!&gt;          NVAL(j) on input, but it will correspond with the interval
!&gt;          (AB(j,1),AB(j,2)] on output.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (MMAX,2)
!&gt;          The endpoints of the intervals.  AB(j,1) is  a(j), the left
!&gt;          endpoint of the j-th interval, and AB(j,2) is b(j), the
!&gt;          right endpoint of the j-th interval.  The input intervals
!&gt;          will, in general, be modified, split, and reordered by the
!&gt;          calculation.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (MMAX)
!&gt;          If IJOB=1, ignored.
!&gt;          If IJOB=2, workspace.
!&gt;          If IJOB=3, then on input C(j) should be initialized to the
!&gt;          first search point in the binary search.
!&gt; </pre>
<p><i>MOUT</i></p>

<pre>!&gt;          MOUT is INTEGER
!&gt;          If IJOB=1, the number of eigenvalues in the intervals.
!&gt;          If IJOB=2 or 3, the number of intervals output.
!&gt;          If IJOB=3, MOUT will equal MINP.
!&gt; </pre>
<p><i>NAB</i></p>

<pre>!&gt;          NAB is INTEGER array, dimension (MMAX,2)
!&gt;          If IJOB=1, then on output NAB(i,j) will be set to N(AB(i,j)).
!&gt;          If IJOB=2, then on input, NAB(i,j) should be set.  It must
!&gt;             satisfy the condition:
!&gt;             N(AB(i,1)) &lt;= NAB(i,1) &lt;= NAB(i,2) &lt;= N(AB(i,2)),
!&gt;             which means that in interval i only eigenvalues
!&gt;             NAB(i,1)+1,...,NAB(i,2) will be considered.  Usually,
!&gt;             NAB(i,j)=N(AB(i,j)), from a previous call to DLAEBZ with
!&gt;             IJOB=1.
!&gt;             On output, NAB(i,j) will contain
!&gt;             max(na(k),min(nb(k),N(AB(i,j)))), where k is the index of
!&gt;             the input interval that the output interval
!&gt;             (AB(j,1),AB(j,2)] came from, and na(k) and nb(k) are the
!&gt;             the input values of NAB(k,1) and NAB(k,2).
!&gt;          If IJOB=3, then on output, NAB(i,j) contains N(AB(i,j)),
!&gt;             unless N(w) &gt; NVAL(i) for all search points  w , in which
!&gt;             case NAB(i,1) will not be modified, i.e., the output
!&gt;             value will be the same as the input value (modulo
!&gt;             reorderings -- see NVAL and AB), or unless N(w) &lt; NVAL(i)
!&gt;             for all search points  w , in which case NAB(i,2) will
!&gt;             not be modified.  Normally, NAB should be set to some
!&gt;             distinctive value(s) before DLAEBZ is called.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MMAX)
!&gt;          Workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MMAX)
!&gt;          Workspace.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:       All intervals converged.
!&gt;          = 1--MMAX: The last INFO intervals did not converge.
!&gt;          = MMAX+1:  More than MMAX intervals were generated.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;      This routine is intended to be called only by other LAPACK
!&gt;  routines, thus the interface is less user-friendly.  It is intended
!&gt;  for two purposes:
!&gt;
!&gt;  (a) finding eigenvalues.  In this case, DLAEBZ should have one or
!&gt;      more initial intervals set up in AB, and DLAEBZ should be called
!&gt;      with IJOB=1.  This sets up NAB, and also counts the eigenvalues.
!&gt;      Intervals with no eigenvalues would usually be thrown out at
!&gt;      this point.  Also, if not all the eigenvalues in an interval i
!&gt;      are desired, NAB(i,1) can be increased or NAB(i,2) decreased.
!&gt;      For example, set NAB(i,1)=NAB(i,2)-1 to get the largest
!&gt;      eigenvalue.  DLAEBZ is then called with IJOB=2 and MMAX
!&gt;      no smaller than the value of MOUT returned by the call with
!&gt;      IJOB=1.  After this (IJOB=2) call, eigenvalues NAB(i,1)+1
!&gt;      through NAB(i,2) are approximately AB(i,1) (or AB(i,2)) to the
!&gt;      tolerance specified by ABSTOL and RELTOL.
!&gt;
!&gt;  (b) finding an interval (a',b'] containing eigenvalues w(f),...,w(l).
!&gt;      In this case, start with a Gershgorin interval  (a,b).  Set up
!&gt;      AB to contain 2 search intervals, both initially (a,b).  One
!&gt;      NVAL element should contain  f-1  and the other should contain  l
!&gt;      , while C should contain a and b, resp.  NAB(i,1) should be -1
!&gt;      and NAB(i,2) should be N+1, to flag an error if the desired
!&gt;      interval does not lie in (a,b).  DLAEBZ is then called with
!&gt;      IJOB=3.  On exit, if w(f-1) &lt; w(f), then one of the intervals --
!&gt;      j -- will have AB(j,1)=AB(j,2) and NAB(j,1)=NAB(j,2)=f-1, while
!&gt;      if, to the specified tolerance, w(f-k)=...=w(f+r), k &gt; 0 and r
!&gt;      &gt;= 0, then the interval will have  N(AB(j,1))=NAB(j,1)=f-k and
!&gt;      N(AB(j,2))=NAB(j,2)=f+r.  The cases w(l) &lt; w(l+1) and
!&gt;      w(l-r)=...=w(l+k) are handled similarly.
!&gt; </pre> <h3>subroutine slaebz (integer ijob, integer nitmax, integer n, integer mmax, integer minp, integer nbmin, real abstol, real reltol, real pivmin, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) e2, integer, dimension( * ) nval, real, dimension( mmax, * ) ab, real, dimension( * ) c, integer mout, integer, dimension( mmax, * ) nab, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLAEBZ</b> computes the number of eigenvalues of a real symmetric tridiagonal matrix which are less than or equal to a given value, and performs other tasks required by the routine sstebz.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAEBZ contains the iteration loops which compute and use the
!&gt; function N(w), which is the count of eigenvalues of a symmetric
!&gt; tridiagonal matrix T less than or equal to its argument  w.  It
!&gt; performs a choice of two types of loops:
!&gt;
!&gt; IJOB=1, followed by
!&gt; IJOB=2: It takes as input a list of intervals and returns a list of
!&gt;         sufficiently small intervals whose union contains the same
!&gt;         eigenvalues as the union of the original intervals.
!&gt;         The input intervals are (AB(j,1),AB(j,2)], j=1,...,MINP.
!&gt;         The output interval (AB(j,1),AB(j,2)] will contain
!&gt;         eigenvalues NAB(j,1)+1,...,NAB(j,2), where 1 &lt;= j &lt;= MOUT.
!&gt;
!&gt; IJOB=3: It performs a binary search in each input interval
!&gt;         (AB(j,1),AB(j,2)] for a point  w(j)  such that
!&gt;         N(w(j))=NVAL(j), and uses  C(j)  as the starting point of
!&gt;         the search.  If such a w(j) is found, then on output
!&gt;         AB(j,1)=AB(j,2)=w.  If no such w(j) is found, then on output
!&gt;         (AB(j,1),AB(j,2)] will be a small interval containing the
!&gt;         point where N(w) jumps through NVAL(j), unless that point
!&gt;         lies outside the initial interval.
!&gt;
!&gt; Note that the intervals are in all cases half-open intervals,
!&gt; i.e., of the form  (a,b] , which includes  b  but not  a .
!&gt;
!&gt; To avoid underflow, the matrix should be scaled so that its largest
!&gt; element is no greater than  overflow**(1/2) * underflow**(1/4)
!&gt; in absolute value.  To assure the most accurate computation
!&gt; of small eigenvalues, the matrix should be scaled to be
!&gt; not much smaller than that, either.
!&gt;
!&gt; See W. Kahan , Report CS41, Computer Science Dept., Stanford
!&gt; University, July 21, 1966
!&gt;
!&gt; Note: the arguments are, in general, *not* checked for unreasonable
!&gt; values.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IJOB</i></p>
<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies what is to be done:
!&gt;          = 1:  Compute NAB for the initial intervals.
!&gt;          = 2:  Perform bisection iteration to find eigenvalues of T.
!&gt;          = 3:  Perform bisection iteration to invert N(w), i.e.,
!&gt;                to find a point which has a specified number of
!&gt;                eigenvalues of T to its left.
!&gt;          Other values will cause SLAEBZ to return with INFO=-1.
!&gt; </pre>
<p><i>NITMAX</i></p>

<pre>!&gt;          NITMAX is INTEGER
!&gt;          The maximum number of  of bisection to be
!&gt;          performed, i.e., an interval of width W will not be made
!&gt;          smaller than 2^(-NITMAX) * W.  If not all intervals
!&gt;          have converged after NITMAX iterations, then INFO is set
!&gt;          to the number of non-converged intervals.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The dimension n of the tridiagonal matrix T.  It must be at
!&gt;          least 1.
!&gt; </pre>
<p><i>MMAX</i></p>

<pre>!&gt;          MMAX is INTEGER
!&gt;          The maximum number of intervals.  If more than MMAX intervals
!&gt;          are generated, then SLAEBZ will quit with INFO=MMAX+1.
!&gt; </pre>
<p><i>MINP</i></p>

<pre>!&gt;          MINP is INTEGER
!&gt;          The initial number of intervals.  It may not be greater than
!&gt;          MMAX.
!&gt; </pre>
<p><i>NBMIN</i></p>

<pre>!&gt;          NBMIN is INTEGER
!&gt;          The smallest number of intervals that should be processed
!&gt;          using a vector loop.  If zero, then only the scalar loop
!&gt;          will be used.
!&gt; </pre>
<p><i>ABSTOL</i></p>

<pre>!&gt;          ABSTOL is REAL
!&gt;          The minimum (absolute) width of an interval.  When an
!&gt;          interval is narrower than ABSTOL, or than RELTOL times the
!&gt;          larger (in magnitude) endpoint, then it is considered to be
!&gt;          sufficiently small, i.e., converged.  This must be at least
!&gt;          zero.
!&gt; </pre>
<p><i>RELTOL</i></p>

<pre>!&gt;          RELTOL is REAL
!&gt;          The minimum relative width of an interval.  When an interval
!&gt;          is narrower than ABSTOL, or than RELTOL times the larger (in
!&gt;          magnitude) endpoint, then it is considered to be
!&gt;          sufficiently small, i.e., converged.  Note: this should
!&gt;          always be at least radix*machine epsilon.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;          The minimum absolute value of a  in the Sturm
!&gt;          sequence loop.
!&gt;          This must be at least  max |e(j)**2|*safe_min  and at
!&gt;          least safe_min, where safe_min is at least
!&gt;          the smallest number that can divide one without overflow.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          The offdiagonal elements of the tridiagonal matrix T in
!&gt;          positions 1 through N-1.  E(N) is arbitrary.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is REAL array, dimension (N)
!&gt;          The squares of the offdiagonal elements of the tridiagonal
!&gt;          matrix T.  E2(N) is ignored.
!&gt; </pre>
<p><i>NVAL</i></p>

<pre>!&gt;          NVAL is INTEGER array, dimension (MINP)
!&gt;          If IJOB=1 or 2, not referenced.
!&gt;          If IJOB=3, the desired values of N(w).  The elements of NVAL
!&gt;          will be reordered to correspond with the intervals in AB.
!&gt;          Thus, NVAL(j) on output will not, in general be the same as
!&gt;          NVAL(j) on input, but it will correspond with the interval
!&gt;          (AB(j,1),AB(j,2)] on output.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (MMAX,2)
!&gt;          The endpoints of the intervals.  AB(j,1) is  a(j), the left
!&gt;          endpoint of the j-th interval, and AB(j,2) is b(j), the
!&gt;          right endpoint of the j-th interval.  The input intervals
!&gt;          will, in general, be modified, split, and reordered by the
!&gt;          calculation.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (MMAX)
!&gt;          If IJOB=1, ignored.
!&gt;          If IJOB=2, workspace.
!&gt;          If IJOB=3, then on input C(j) should be initialized to the
!&gt;          first search point in the binary search.
!&gt; </pre>
<p><i>MOUT</i></p>

<pre>!&gt;          MOUT is INTEGER
!&gt;          If IJOB=1, the number of eigenvalues in the intervals.
!&gt;          If IJOB=2 or 3, the number of intervals output.
!&gt;          If IJOB=3, MOUT will equal MINP.
!&gt; </pre>
<p><i>NAB</i></p>

<pre>!&gt;          NAB is INTEGER array, dimension (MMAX,2)
!&gt;          If IJOB=1, then on output NAB(i,j) will be set to N(AB(i,j)).
!&gt;          If IJOB=2, then on input, NAB(i,j) should be set.  It must
!&gt;             satisfy the condition:
!&gt;             N(AB(i,1)) &lt;= NAB(i,1) &lt;= NAB(i,2) &lt;= N(AB(i,2)),
!&gt;             which means that in interval i only eigenvalues
!&gt;             NAB(i,1)+1,...,NAB(i,2) will be considered.  Usually,
!&gt;             NAB(i,j)=N(AB(i,j)), from a previous call to SLAEBZ with
!&gt;             IJOB=1.
!&gt;             On output, NAB(i,j) will contain
!&gt;             max(na(k),min(nb(k),N(AB(i,j)))), where k is the index of
!&gt;             the input interval that the output interval
!&gt;             (AB(j,1),AB(j,2)] came from, and na(k) and nb(k) are the
!&gt;             the input values of NAB(k,1) and NAB(k,2).
!&gt;          If IJOB=3, then on output, NAB(i,j) contains N(AB(i,j)),
!&gt;             unless N(w) &gt; NVAL(i) for all search points  w , in which
!&gt;             case NAB(i,1) will not be modified, i.e., the output
!&gt;             value will be the same as the input value (modulo
!&gt;             reorderings -- see NVAL and AB), or unless N(w) &lt; NVAL(i)
!&gt;             for all search points  w , in which case NAB(i,2) will
!&gt;             not be modified.  Normally, NAB should be set to some
!&gt;             distinctive value(s) before SLAEBZ is called.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MMAX)
!&gt;          Workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MMAX)
!&gt;          Workspace.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:       All intervals converged.
!&gt;          = 1--MMAX: The last INFO intervals did not converge.
!&gt;          = MMAX+1:  More than MMAX intervals were generated.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;      This routine is intended to be called only by other LAPACK
!&gt;  routines, thus the interface is less user-friendly.  It is intended
!&gt;  for two purposes:
!&gt;
!&gt;  (a) finding eigenvalues.  In this case, SLAEBZ should have one or
!&gt;      more initial intervals set up in AB, and SLAEBZ should be called
!&gt;      with IJOB=1.  This sets up NAB, and also counts the eigenvalues.
!&gt;      Intervals with no eigenvalues would usually be thrown out at
!&gt;      this point.  Also, if not all the eigenvalues in an interval i
!&gt;      are desired, NAB(i,1) can be increased or NAB(i,2) decreased.
!&gt;      For example, set NAB(i,1)=NAB(i,2)-1 to get the largest
!&gt;      eigenvalue.  SLAEBZ is then called with IJOB=2 and MMAX
!&gt;      no smaller than the value of MOUT returned by the call with
!&gt;      IJOB=1.  After this (IJOB=2) call, eigenvalues NAB(i,1)+1
!&gt;      through NAB(i,2) are approximately AB(i,1) (or AB(i,2)) to the
!&gt;      tolerance specified by ABSTOL and RELTOL.
!&gt;
!&gt;  (b) finding an interval (a',b'] containing eigenvalues w(f),...,w(l).
!&gt;      In this case, start with a Gershgorin interval  (a,b).  Set up
!&gt;      AB to contain 2 search intervals, both initially (a,b).  One
!&gt;      NVAL element should contain  f-1  and the other should contain  l
!&gt;      , while C should contain a and b, resp.  NAB(i,1) should be -1
!&gt;      and NAB(i,2) should be N+1, to flag an error if the desired
!&gt;      interval does not lie in (a,b).  SLAEBZ is then called with
!&gt;      IJOB=3.  On exit, if w(f-1) &lt; w(f), then one of the intervals --
!&gt;      j -- will have AB(j,1)=AB(j,2) and NAB(j,1)=NAB(j,2)=f-1, while
!&gt;      if, to the specified tolerance, w(f-k)=...=w(f+r), k &gt; 0 and r
!&gt;      &gt;= 0, then the interval will have  N(AB(j,1))=NAB(j,1)=f-k and
!&gt;      N(AB(j,2))=NAB(j,2)=f+r.  The cases w(l) &lt; w(l+1) and
!&gt;      w(l-r)=...=w(l+k) are handled similarly.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
