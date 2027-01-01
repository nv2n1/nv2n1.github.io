---
title: "stevx(3)"
name: "stevx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stevx/"
description: "stevx – stevx: eig, bisection"
---

<p>stevx – stevx: eig, bisection</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dstevx (jobz, range, n, d, e, vl, vu, il, iu, abstol, m, w, z, ldz, work, iwork, ifail, info) DSTEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine sstevx (jobz, range, n, d, e, vl, vu, il, iu, abstol, m, w, z, ldz, work, iwork, ifail, info) SSTEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine dstevx (character jobz, character range, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b> DSTEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSTEVX computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix A.  Eigenvalues and
!&gt; eigenvectors can be selected by specifying either a range of values
!&gt; or a range of indices for the desired eigenvalues.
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
!&gt;          where EPS is the machine precision.  If ABSTOL is less
!&gt;          than or equal to zero, then  EPS*|T|  will be used in
!&gt;          its place, where |T| is the 1-norm of the tridiagonal
!&gt;          matrix.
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

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, max(1,M) )
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          If an eigenvector fails to converge (INFO &gt; 0), then that
!&gt;          column of Z contains the latest approximation to the
!&gt;          eigenvector, and the index of the eigenvector is returned
!&gt;          in IFAIL.  If JOBZ = 'N', then Z is not referenced.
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (5*N)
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

<p>NAG Ltd.</p> <h3>subroutine sstevx (character jobz, character range, integer n, real, dimension( * ) d, real, dimension( * ) e, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b> SSTEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSTEVX computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a real symmetric tridiagonal matrix A.  Eigenvalues and
!&gt; eigenvectors can be selected by specifying either a range of values
!&gt; or a range of indices for the desired eigenvalues.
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
!&gt;          where EPS is the machine precision.  If ABSTOL is less
!&gt;          than or equal to zero, then  EPS*|T|  will be used in
!&gt;          its place, where |T| is the 1-norm of the tridiagonal
!&gt;          matrix.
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

<pre>!&gt;          Z is REAL array, dimension (LDZ, max(1,M) )
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          If an eigenvector fails to converge (INFO &gt; 0), then that
!&gt;          column of Z contains the latest approximation to the
!&gt;          eigenvector, and the index of the eigenvector is returned
!&gt;          in IFAIL.  If JOBZ = 'N', then Z is not referenced.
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

<pre>!&gt;          WORK is REAL array, dimension (5*N)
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
