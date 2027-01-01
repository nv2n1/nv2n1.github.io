---
title: "hbgvx(3)"
name: "hbgvx"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hbgvx/"
description: "hbgvx – {hb,sb}gvx: eig, bisection"
---

<p>hbgvx – {hb,sb}gvx: eig, bisection</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chbgvx (jobz, range, uplo, n, ka, kb, ab, ldab, bb, ldbb, q, ldq, vl, vu, il, iu, abstol, m, w, z, ldz, work, rwork, iwork, ifail, info) CHBGVX subroutine dsbgvx (jobz, range, uplo, n, ka, kb, ab, ldab, bb, ldbb, q, ldq, vl, vu, il, iu, abstol, m, w, z, ldz, work, iwork, ifail, info) DSBGVX subroutine ssbgvx (jobz, range, uplo, n, ka, kb, ab, ldab, bb, ldbb, q, ldq, vl, vu, il, iu, abstol, m, w, z, ldz, work, iwork, ifail, info) SSBGVX subroutine zhbgvx (jobz, range, uplo, n, ka, kb, ab, ldab, bb, ldbb, q, ldq, vl, vu, il, iu, abstol, m, w, z, ldz, work, rwork, iwork, ifail, info) ZHBGVX</p> <h2>Function Documentation</h2> <h3>subroutine chbgvx (character jobz, character range, character uplo, integer n, integer ka, integer kb, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldbb, * ) bb, integer ldbb, complex, dimension( ldq, * ) q, integer ldq, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>CHBGVX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHBGVX computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite banded eigenproblem, of
!&gt; the form A*x=(lambda)*B*x. Here A and B are assumed to be Hermitian
!&gt; and banded, and B is also positive definite.  Eigenvalues and
!&gt; eigenvectors can be selected by specifying either all eigenvalues,
!&gt; a range of values or a range of indices for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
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
<p><i>KA</i></p>

<pre>!&gt;          KA is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'. KA &gt;= 0.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of superdiagonals of the matrix B if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'. KB &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first ka+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(ka+1+i-j,j) = A(i,j) for max(1,j-ka)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+ka).
!&gt;
!&gt;          On exit, the contents of AB are destroyed.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KA+1.
!&gt; </pre>
<p><i>BB</i></p>

<pre>!&gt;          BB is COMPLEX array, dimension (LDBB, N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix B, stored in the first kb+1 rows of the array.  The
!&gt;          j-th column of B is stored in the j-th column of the array BB
!&gt;          as follows:
!&gt;          if UPLO = 'U', BB(kb+1+i-j,j) = B(i,j) for max(1,j-kb)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', BB(1+i-j,j)    = B(i,j) for j&lt;=i&lt;=min(n,j+kb).
!&gt;
!&gt;          On exit, the factor S from the split Cholesky factorization
!&gt;          B = S**H*S, as returned by CPBSTF.
!&gt; </pre>
<p><i>LDBB</i></p>

<pre>!&gt;          LDBB is INTEGER
!&gt;          The leading dimension of the array BB.  LDBB &gt;= KB+1.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ, N)
!&gt;          If JOBZ = 'V', the n-by-n matrix used in the reduction of
!&gt;          A*x = (lambda)*B*x to standard form, i.e. C*x = (lambda)*x,
!&gt;          and consequently C to tridiagonal form.
!&gt;          If JOBZ = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  If JOBZ = 'N',
!&gt;          LDQ &gt;= 1. If JOBZ = 'V', LDQ &gt;= max(1,N).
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
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the matrix Z of
!&gt;          eigenvectors, with the i-th column of Z holding the
!&gt;          eigenvector associated with W(i). The eigenvectors are
!&gt;          normalized so that Z**H*B*Z = I.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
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
!&gt;          &gt; 0:  if INFO = i, and i is:
!&gt;             &lt;= N:  then i eigenvectors failed to converge.  Their
!&gt;                    indices are stored in array IFAIL.
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then CPBSTF
!&gt;                    returned INFO = i: B is not positive definite.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine dsbgvx (character jobz, character range, character uplo, integer n, integer ka, integer kb, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( ldbb, * ) bb, integer ldbb, double precision, dimension( ldq, * ) q, integer ldq, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>DSBGVX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSBGVX computes selected eigenvalues, and optionally, eigenvectors
!&gt; of a real generalized symmetric-definite banded eigenproblem, of
!&gt; the form A*x=(lambda)*B*x.  Here A and B are assumed to be symmetric
!&gt; and banded, and B is also positive definite.  Eigenvalues and
!&gt; eigenvectors can be selected by specifying either all eigenvalues,
!&gt; a range of values or a range of indices for the desired eigenvalues.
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
!&gt;          = 'U':  Upper triangles of A and B are stored;
!&gt;          = 'L':  Lower triangles of A and B are stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>KA</i></p>

<pre>!&gt;          KA is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KA &gt;= 0.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of superdiagonals of the matrix B if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KB &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first ka+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(ka+1+i-j,j) = A(i,j) for max(1,j-ka)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+ka).
!&gt;
!&gt;          On exit, the contents of AB are destroyed.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KA+1.
!&gt; </pre>
<p><i>BB</i></p>

<pre>!&gt;          BB is DOUBLE PRECISION array, dimension (LDBB, N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix B, stored in the first kb+1 rows of the array.  The
!&gt;          j-th column of B is stored in the j-th column of the array BB
!&gt;          as follows:
!&gt;          if UPLO = 'U', BB(ka+1+i-j,j) = B(i,j) for max(1,j-kb)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', BB(1+i-j,j)    = B(i,j) for j&lt;=i&lt;=min(n,j+kb).
!&gt;
!&gt;          On exit, the factor S from the split Cholesky factorization
!&gt;          B = S**T*S, as returned by DPBSTF.
!&gt; </pre>
<p><i>LDBB</i></p>

<pre>!&gt;          LDBB is INTEGER
!&gt;          The leading dimension of the array BB.  LDBB &gt;= KB+1.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ, N)
!&gt;          If JOBZ = 'V', the n-by-n matrix used in the reduction of
!&gt;          A*x = (lambda)*B*x to standard form, i.e. C*x = (lambda)*x,
!&gt;          and consequently C to tridiagonal form.
!&gt;          If JOBZ = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  If JOBZ = 'N',
!&gt;          LDQ &gt;= 1. If JOBZ = 'V', LDQ &gt;= max(1,N).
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
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the matrix Z of
!&gt;          eigenvectors, with the i-th column of Z holding the
!&gt;          eigenvector associated with W(i).  The eigenvectors are
!&gt;          normalized so Z**T*B*Z = I.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (7*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (5*N)
!&gt; </pre>
<p><i>IFAIL</i></p>

<pre>!&gt;          IFAIL is INTEGER array, dimension (M)
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M elements of
!&gt;          IFAIL are zero.  If INFO &gt; 0, then IFAIL contains the
!&gt;          indices of the eigenvalues that failed to converge.
!&gt;          If JOBZ = 'N', then IFAIL is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &lt;= N: if INFO = i, then i eigenvectors failed to converge.
!&gt;                  Their indices are stored in IFAIL.
!&gt;          &gt; N:  DPBSTF returned an error code; i.e.,
!&gt;                if INFO = N + i, for 1 &lt;= i &lt;= N, then the leading
!&gt;                principal minor of order i of B is not positive.
!&gt;                The factorization of B could not be completed and
!&gt;                no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine ssbgvx (character jobz, character range, character uplo, integer n, integer ka, integer kb, real, dimension( ldab, * ) ab, integer ldab, real, dimension( ldbb, * ) bb, integer ldbb, real, dimension( ldq, * ) q, integer ldq, real vl, real vu, integer il, integer iu, real abstol, integer m, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>SSBGVX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSBGVX computes selected eigenvalues, and optionally, eigenvectors
!&gt; of a real generalized symmetric-definite banded eigenproblem, of
!&gt; the form A*x=(lambda)*B*x.  Here A and B are assumed to be symmetric
!&gt; and banded, and B is also positive definite.  Eigenvalues and
!&gt; eigenvectors can be selected by specifying either all eigenvalues,
!&gt; a range of values or a range of indices for the desired eigenvalues.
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
!&gt;          = 'U':  Upper triangles of A and B are stored;
!&gt;          = 'L':  Lower triangles of A and B are stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>KA</i></p>

<pre>!&gt;          KA is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KA &gt;= 0.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of superdiagonals of the matrix B if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KB &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first ka+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(ka+1+i-j,j) = A(i,j) for max(1,j-ka)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+ka).
!&gt;
!&gt;          On exit, the contents of AB are destroyed.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KA+1.
!&gt; </pre>
<p><i>BB</i></p>

<pre>!&gt;          BB is REAL array, dimension (LDBB, N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix B, stored in the first kb+1 rows of the array.  The
!&gt;          j-th column of B is stored in the j-th column of the array BB
!&gt;          as follows:
!&gt;          if UPLO = 'U', BB(ka+1+i-j,j) = B(i,j) for max(1,j-kb)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', BB(1+i-j,j)    = B(i,j) for j&lt;=i&lt;=min(n,j+kb).
!&gt;
!&gt;          On exit, the factor S from the split Cholesky factorization
!&gt;          B = S**T*S, as returned by SPBSTF.
!&gt; </pre>
<p><i>LDBB</i></p>

<pre>!&gt;          LDBB is INTEGER
!&gt;          The leading dimension of the array BB.  LDBB &gt;= KB+1.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ, N)
!&gt;          If JOBZ = 'V', the n-by-n matrix used in the reduction of
!&gt;          A*x = (lambda)*B*x to standard form, i.e. C*x = (lambda)*x,
!&gt;          and consequently C to tridiagonal form.
!&gt;          If JOBZ = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  If JOBZ = 'N',
!&gt;          LDQ &gt;= 1. If JOBZ = 'V', LDQ &gt;= max(1,N).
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
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the matrix Z of
!&gt;          eigenvectors, with the i-th column of Z holding the
!&gt;          eigenvector associated with W(i).  The eigenvectors are
!&gt;          normalized so Z**T*B*Z = I.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (7*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (5*N)
!&gt; </pre>
<p><i>IFAIL</i></p>

<pre>!&gt;          IFAIL is INTEGER array, dimension (M)
!&gt;          If JOBZ = 'V', then if INFO = 0, the first M elements of
!&gt;          IFAIL are zero.  If INFO &gt; 0, then IFAIL contains the
!&gt;          indices of the eigenvalues that failed to converge.
!&gt;          If JOBZ = 'N', then IFAIL is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &lt;= N: if INFO = i, then i eigenvectors failed to converge.
!&gt;                  Their indices are stored in IFAIL.
!&gt;          &gt; N:  SPBSTF returned an error code; i.e.,
!&gt;                if INFO = N + i, for 1 &lt;= i &lt;= N, then the leading
!&gt;                principal minor of order i of B is not positive.
!&gt;                The factorization of B could not be completed and
!&gt;                no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine zhbgvx (character jobz, character range, character uplo, integer n, integer ka, integer kb, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldbb, * ) bb, integer ldbb, complex*16, dimension( ldq, * ) q, integer ldq, double precision vl, double precision vu, integer il, integer iu, double precision abstol, integer m, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>ZHBGVX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHBGVX computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite banded eigenproblem, of
!&gt; the form A*x=(lambda)*B*x. Here A and B are assumed to be Hermitian
!&gt; and banded, and B is also positive definite.  Eigenvalues and
!&gt; eigenvectors can be selected by specifying either all eigenvalues,
!&gt; a range of values or a range of indices for the desired eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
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
<p><i>KA</i></p>

<pre>!&gt;          KA is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'. KA &gt;= 0.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of superdiagonals of the matrix B if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'. KB &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first ka+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(ka+1+i-j,j) = A(i,j) for max(1,j-ka)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+ka).
!&gt;
!&gt;          On exit, the contents of AB are destroyed.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KA+1.
!&gt; </pre>
<p><i>BB</i></p>

<pre>!&gt;          BB is COMPLEX*16 array, dimension (LDBB, N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix B, stored in the first kb+1 rows of the array.  The
!&gt;          j-th column of B is stored in the j-th column of the array BB
!&gt;          as follows:
!&gt;          if UPLO = 'U', BB(kb+1+i-j,j) = B(i,j) for max(1,j-kb)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', BB(1+i-j,j)    = B(i,j) for j&lt;=i&lt;=min(n,j+kb).
!&gt;
!&gt;          On exit, the factor S from the split Cholesky factorization
!&gt;          B = S**H*S, as returned by ZPBSTF.
!&gt; </pre>
<p><i>LDBB</i></p>

<pre>!&gt;          LDBB is INTEGER
!&gt;          The leading dimension of the array BB.  LDBB &gt;= KB+1.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ, N)
!&gt;          If JOBZ = 'V', the n-by-n matrix used in the reduction of
!&gt;          A*x = (lambda)*B*x to standard form, i.e. C*x = (lambda)*x,
!&gt;          and consequently C to tridiagonal form.
!&gt;          If JOBZ = 'N', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  If JOBZ = 'N',
!&gt;          LDQ &gt;= 1. If JOBZ = 'V', LDQ &gt;= max(1,N).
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
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the matrix Z of
!&gt;          eigenvectors, with the i-th column of Z holding the
!&gt;          eigenvector associated with W(i). The eigenvectors are
!&gt;          normalized so that Z**H*B*Z = I.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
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
!&gt;          &gt; 0:  if INFO = i, and i is:
!&gt;             &lt;= N:  then i eigenvectors failed to converge.  Their
!&gt;                    indices are stored in array IFAIL.
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then ZPBSTF
!&gt;                    returned INFO = i: B is not positive definite.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
