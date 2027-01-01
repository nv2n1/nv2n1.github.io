---
title: "hpgvx(3)"
name: "hpgvx"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hpgvx/"
description: "hpgvx – {hp,sp}gvx: eig, bisection"
---

<p>hpgvx – {hp,sp}gvx: eig, bisection</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chpgvx (itype, jobz, range, uplo, n, ap, bp, vl, vu, il, iu, abstol, m, w, z, ldz, work, rwork, iwork, ifail, info) CHPGVX subroutine dspgvx (itype, jobz, range, uplo, n, ap, bp, vl, vu, il, iu, abstol, m, w, z, ldz, work, iwork, ifail, info) DSPGVX subroutine sspgvx (itype, jobz, range, uplo, n, ap, bp, vl, vu, il, iu, abstol, m, w, z, ldz, work, iwork, ifail, info) SSPGVX subroutine zhpgvx (itype, jobz, range, uplo, n, ap, bp, vl, vu, il, iu, abstol, m, w, z, ldz, work, rwork, iwork, ifail, info) ZHPGVX</p> <h2>Function Documentation</h2> <h3>subroutine chpgvx (integer itype, character jobz, character range, character uplo, integer n, complex, dimension( * ) ap, complex, dimension( * ) bp, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>CHPGVX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPGVX computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a complex generalized Hermitian-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A and
!&gt; B are assumed to be Hermitian, stored in packed format, and B is also
!&gt; positive definite.  Eigenvalues and eigenvectors can be selected by
!&gt; specifying either a range of values or a range of indices for the
!&gt; desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          Specifies the problem type to be solved:
!&gt;          = 1:  A*x = (lambda)*B*x
!&gt;          = 2:  A*B*x = (lambda)*x
!&gt;          = 3:  B*A*x = (lambda)*x
!&gt; </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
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
!&gt;          = 'U':  Upper triangles of A and B are stored;
!&gt;          = 'L':  Lower triangles of A and B are stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the contents of AP are destroyed.
!&gt; </pre>
<p><i>BP</i></p>

<pre>!&gt;          BP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          B, packed columnwise in a linear array.  The j-th column of B
!&gt;          is stored in the array BP as follows:
!&gt;          if UPLO = 'U', BP(i + (j-1)*j/2) = B(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', BP(i + (j-1)*(2*n-j)/2) = B(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the triangular factor U or L from the Cholesky
!&gt;          factorization B = U**H*U or B = L*L**H, in the same storage
!&gt;          format as B.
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
!&gt;          by reducing AP to tridiagonal form.
!&gt;
!&gt;          Eigenvalues will be computed most accurately when ABSTOL is
!&gt;          set to twice the underflow threshold 2*SLAMCH('S'), not zero.
!&gt;          If this routine returns with INFO&gt;0, indicating that some
!&gt;          eigenvectors did not converge, try setting ABSTOL to
!&gt;          2*SLAMCH('S').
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

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          The eigenvectors are normalized as follows:
!&gt;          if ITYPE = 1 or 2, Z**H*B*Z = I;
!&gt;          if ITYPE = 3, Z**H*inv(B)*Z = I.
!&gt;
!&gt;          If an eigenvector fails to converge, then that column of Z
!&gt;          contains the latest approximation to the eigenvector, and the
!&gt;          index of the eigenvector is returned in IFAIL.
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

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N)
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
!&gt;          &gt; 0:  CPPTRF or CHPEVX returned an error code:
!&gt;             &lt;= N:  if INFO = i, CHPEVX failed to converge;
!&gt;                    i eigenvectors failed to converge.  Their indices
!&gt;                    are stored in array IFAIL.
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= n, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine dspgvx (integer itype, character jobz, character range, character uplo, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) bp, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>DSPGVX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPGVX computes selected eigenvalues, and optionally, eigenvectors
!&gt; of a real generalized symmetric-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A
!&gt; and B are assumed to be symmetric, stored in packed storage, and B
!&gt; is also positive definite.  Eigenvalues and eigenvectors can be
!&gt; selected by specifying either a range of values or a range of indices
!&gt; for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          Specifies the problem type to be solved:
!&gt;          = 1:  A*x = (lambda)*B*x
!&gt;          = 2:  A*B*x = (lambda)*x
!&gt;          = 3:  B*A*x = (lambda)*x
!&gt; </pre>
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
!&gt;          = 'U':  Upper triangle of A and B are stored;
!&gt;          = 'L':  Lower triangle of A and B are stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix pencil (A,B).  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the contents of AP are destroyed.
!&gt; </pre>
<p><i>BP</i></p>

<pre>!&gt;          BP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          B, packed columnwise in a linear array.  The j-th column of B
!&gt;          is stored in the array BP as follows:
!&gt;          if UPLO = 'U', BP(i + (j-1)*j/2) = B(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', BP(i + (j-1)*(2*n-j)/2) = B(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the triangular factor U or L from the Cholesky
!&gt;          factorization B = U**T*U or B = L*L**T, in the same storage
!&gt;          format as B.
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
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          The eigenvectors are normalized as follows:
!&gt;          if ITYPE = 1 or 2, Z**T*B*Z = I;
!&gt;          if ITYPE = 3, Z**T*inv(B)*Z = I.
!&gt;
!&gt;          If an eigenvector fails to converge, then that column of Z
!&gt;          contains the latest approximation to the eigenvector, and the
!&gt;          index of the eigenvector is returned in IFAIL.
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (8*N)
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
!&gt;          &gt; 0:  DPPTRF or DSPEVX returned an error code:
!&gt;             &lt;= N:  if INFO = i, DSPEVX failed to converge;
!&gt;                    i eigenvectors failed to converge.  Their indices
!&gt;                    are stored in array IFAIL.
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine sspgvx (integer itype, character jobz, character range, character uplo, integer n, real, dimension( * ) ap, real, dimension( * ) bp, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>SSPGVX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPGVX computes selected eigenvalues, and optionally, eigenvectors
!&gt; of a real generalized symmetric-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A
!&gt; and B are assumed to be symmetric, stored in packed storage, and B
!&gt; is also positive definite.  Eigenvalues and eigenvectors can be
!&gt; selected by specifying either a range of values or a range of indices
!&gt; for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          Specifies the problem type to be solved:
!&gt;          = 1:  A*x = (lambda)*B*x
!&gt;          = 2:  A*B*x = (lambda)*x
!&gt;          = 3:  B*A*x = (lambda)*x
!&gt; </pre>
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
!&gt;          = 'U':  Upper triangle of A and B are stored;
!&gt;          = 'L':  Lower triangle of A and B are stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix pencil (A,B).  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the contents of AP are destroyed.
!&gt; </pre>
<p><i>BP</i></p>

<pre>!&gt;          BP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          B, packed columnwise in a linear array.  The j-th column of B
!&gt;          is stored in the array BP as follows:
!&gt;          if UPLO = 'U', BP(i + (j-1)*j/2) = B(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', BP(i + (j-1)*(2*n-j)/2) = B(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the triangular factor U or L from the Cholesky
!&gt;          factorization B = U**T*U or B = L*L**T, in the same storage
!&gt;          format as B.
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
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          The eigenvectors are normalized as follows:
!&gt;          if ITYPE = 1 or 2, Z**T*B*Z = I;
!&gt;          if ITYPE = 3, Z**T*inv(B)*Z = I.
!&gt;
!&gt;          If an eigenvector fails to converge, then that column of Z
!&gt;          contains the latest approximation to the eigenvector, and the
!&gt;          index of the eigenvector is returned in IFAIL.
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

<pre>!&gt;          WORK is REAL array, dimension (8*N)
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
!&gt;          &gt; 0:  SPPTRF or SSPEVX returned an error code:
!&gt;             &lt;= N:  if INFO = i, SSPEVX failed to converge;
!&gt;                    i eigenvectors failed to converge.  Their indices
!&gt;                    are stored in array IFAIL.
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine zhpgvx (integer itype, character jobz, character range, character uplo, integer n, complex*16, dimension( * ) ap, complex*16, dimension( * ) bp, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>ZHPGVX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPGVX computes selected eigenvalues and, optionally, eigenvectors
!&gt; of a complex generalized Hermitian-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A and
!&gt; B are assumed to be Hermitian, stored in packed format, and B is also
!&gt; positive definite.  Eigenvalues and eigenvectors can be selected by
!&gt; specifying either a range of values or a range of indices for the
!&gt; desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          Specifies the problem type to be solved:
!&gt;          = 1:  A*x = (lambda)*B*x
!&gt;          = 2:  A*B*x = (lambda)*x
!&gt;          = 3:  B*A*x = (lambda)*x
!&gt; </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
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
!&gt;          = 'U':  Upper triangles of A and B are stored;
!&gt;          = 'L':  Lower triangles of A and B are stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the contents of AP are destroyed.
!&gt; </pre>
<p><i>BP</i></p>

<pre>!&gt;          BP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          B, packed columnwise in a linear array.  The j-th column of B
!&gt;          is stored in the array BP as follows:
!&gt;          if UPLO = 'U', BP(i + (j-1)*j/2) = B(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', BP(i + (j-1)*(2*n-j)/2) = B(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the triangular factor U or L from the Cholesky
!&gt;          factorization B = U**H*U or B = L*L**H, in the same storage
!&gt;          format as B.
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
!&gt;          by reducing AP to tridiagonal form.
!&gt;
!&gt;          Eigenvalues will be computed most accurately when ABSTOL is
!&gt;          set to twice the underflow threshold 2*DLAMCH('S'), not zero.
!&gt;          If this routine returns with INFO&gt;0, indicating that some
!&gt;          eigenvectors did not converge, try setting ABSTOL to
!&gt;          2*DLAMCH('S').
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

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M columns of Z
!&gt;          contain the orthonormal eigenvectors of the matrix A
!&gt;          corresponding to the selected eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          The eigenvectors are normalized as follows:
!&gt;          if ITYPE = 1 or 2, Z**H*B*Z = I;
!&gt;          if ITYPE = 3, Z**H*inv(B)*Z = I.
!&gt;
!&gt;          If an eigenvector fails to converge, then that column of Z
!&gt;          contains the latest approximation to the eigenvector, and the
!&gt;          index of the eigenvector is returned in IFAIL.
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N)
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
!&gt;          &gt; 0:  ZPPTRF or ZHPEVX returned an error code:
!&gt;             &lt;= N:  if INFO = i, ZHPEVX failed to converge;
!&gt;                    i eigenvectors failed to converge.  Their indices
!&gt;                    are stored in array IFAIL.
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= n, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
