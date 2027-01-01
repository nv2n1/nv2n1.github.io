---
title: "pteqr(3)"
name: "pteqr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pteqr/"
description: "pteqr – pteqr: eig, positive definite tridiagonal"
---

<p>pteqr – pteqr: eig, positive definite tridiagonal</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpteqr (compz, n, d, e, z, ldz, work, info) CPTEQR subroutine dpteqr (compz, n, d, e, z, ldz, work, info) DPTEQR subroutine spteqr (compz, n, d, e, z, ldz, work, info) SPTEQR subroutine zpteqr (compz, n, d, e, z, ldz, work, info) ZPTEQR</p> <h2>Function Documentation</h2> <h3>subroutine cpteqr (character compz, integer n, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer info)</h3>
<p><b>CPTEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPTEQR computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric positive definite tridiagonal matrix by first factoring the
!&gt; matrix using SPTTRF and then calling CBDSQR to compute the singular
!&gt; values of the bidiagonal factor.
!&gt;
!&gt; This routine computes the eigenvalues of the positive definite
!&gt; tridiagonal matrix to high relative accuracy.  This means that if the
!&gt; eigenvalues range over many orders of magnitude in size, then the
!&gt; small eigenvalues and corresponding eigenvectors will be computed
!&gt; more accurately than, for example, with the standard QR method.
!&gt;
!&gt; The eigenvectors of a full or band positive definite Hermitian matrix
!&gt; can also be found if CHETRD, CHPTRD, or CHBTRD has been used to
!&gt; reduce this matrix to tridiagonal form.  (The reduction to
!&gt; tridiagonal form, however, may preclude the possibility of obtaining
!&gt; high relative accuracy in the small eigenvalues of the original
!&gt; matrix, if these eigenvalues range over many orders of magnitude.)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'V':  Compute eigenvectors of original Hermitian
!&gt;                  matrix also.  Array Z contains the unitary matrix
!&gt;                  used to reduce the original matrix to tridiagonal
!&gt;                  form.
!&gt;          = 'I':  Compute eigenvectors of tridiagonal matrix also.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix.
!&gt;          On normal exit, D contains the eigenvalues, in descending
!&gt;          order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the unitary matrix used in the
!&gt;          reduction to tridiagonal form.
!&gt;          On exit, if COMPZ = 'V', the orthonormal eigenvectors of the
!&gt;          original Hermitian matrix;
!&gt;          if COMPZ = 'I', the orthonormal eigenvectors of the
!&gt;          tridiagonal matrix.
!&gt;          If INFO &gt; 0 on exit, Z contains the eigenvectors associated
!&gt;          with only the stored eigenvalues.
!&gt;          If  COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          COMPZ = 'V' or 'I', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (4*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, and i is:
!&gt;                &lt;= N  the Cholesky factorization of the matrix could
!&gt;                      not be performed because the leading principal
!&gt;                      minor of order i was not positive.
!&gt;                &gt; N   the SVD algorithm failed to converge;
!&gt;                      if INFO = N+i, i off-diagonal elements of the
!&gt;                      bidiagonal factor did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dpteqr (character compz, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer info)</h3>
<p><b>DPTEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPTEQR computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric positive definite tridiagonal matrix by first factoring the
!&gt; matrix using DPTTRF, and then calling DBDSQR to compute the singular
!&gt; values of the bidiagonal factor.
!&gt;
!&gt; This routine computes the eigenvalues of the positive definite
!&gt; tridiagonal matrix to high relative accuracy.  This means that if the
!&gt; eigenvalues range over many orders of magnitude in size, then the
!&gt; small eigenvalues and corresponding eigenvectors will be computed
!&gt; more accurately than, for example, with the standard QR method.
!&gt;
!&gt; The eigenvectors of a full or band symmetric positive definite matrix
!&gt; can also be found if DSYTRD, DSPTRD, or DSBTRD has been used to
!&gt; reduce this matrix to tridiagonal form. (The reduction to tridiagonal
!&gt; form, however, may preclude the possibility of obtaining high
!&gt; relative accuracy in the small eigenvalues of the original matrix, if
!&gt; these eigenvalues range over many orders of magnitude.)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'V':  Compute eigenvectors of original symmetric
!&gt;                  matrix also.  Array Z contains the orthogonal
!&gt;                  matrix used to reduce the original matrix to
!&gt;                  tridiagonal form.
!&gt;          = 'I':  Compute eigenvectors of tridiagonal matrix also.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On normal exit, D contains the eigenvalues, in descending
!&gt;          order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the orthogonal matrix used in the
!&gt;          reduction to tridiagonal form.
!&gt;          On exit, if COMPZ = 'V', the orthonormal eigenvectors of the
!&gt;          original symmetric matrix;
!&gt;          if COMPZ = 'I', the orthonormal eigenvectors of the
!&gt;          tridiagonal matrix.
!&gt;          If INFO &gt; 0 on exit, Z contains the eigenvectors associated
!&gt;          with only the stored eigenvalues.
!&gt;          If  COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          COMPZ = 'V' or 'I', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (4*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, and i is:
!&gt;                &lt;= N  the Cholesky factorization of the matrix could
!&gt;                      not be performed because the leading principal
!&gt;                      minor of order i was not positive.
!&gt;                &gt; N   the SVD algorithm failed to converge;
!&gt;                      if INFO = N+i, i off-diagonal elements of the
!&gt;                      bidiagonal factor did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine spteqr (character compz, integer n, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer info)</h3>
<p><b>SPTEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPTEQR computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric positive definite tridiagonal matrix by first factoring the
!&gt; matrix using SPTTRF, and then calling SBDSQR to compute the singular
!&gt; values of the bidiagonal factor.
!&gt;
!&gt; This routine computes the eigenvalues of the positive definite
!&gt; tridiagonal matrix to high relative accuracy.  This means that if the
!&gt; eigenvalues range over many orders of magnitude in size, then the
!&gt; small eigenvalues and corresponding eigenvectors will be computed
!&gt; more accurately than, for example, with the standard QR method.
!&gt;
!&gt; The eigenvectors of a full or band symmetric positive definite matrix
!&gt; can also be found if SSYTRD, SSPTRD, or SSBTRD has been used to
!&gt; reduce this matrix to tridiagonal form. (The reduction to tridiagonal
!&gt; form, however, may preclude the possibility of obtaining high
!&gt; relative accuracy in the small eigenvalues of the original matrix, if
!&gt; these eigenvalues range over many orders of magnitude.)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'V':  Compute eigenvectors of original symmetric
!&gt;                  matrix also.  Array Z contains the orthogonal
!&gt;                  matrix used to reduce the original matrix to
!&gt;                  tridiagonal form.
!&gt;          = 'I':  Compute eigenvectors of tridiagonal matrix also.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On normal exit, D contains the eigenvalues, in descending
!&gt;          order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the orthogonal matrix used in the
!&gt;          reduction to tridiagonal form.
!&gt;          On exit, if COMPZ = 'V', the orthonormal eigenvectors of the
!&gt;          original symmetric matrix;
!&gt;          if COMPZ = 'I', the orthonormal eigenvectors of the
!&gt;          tridiagonal matrix.
!&gt;          If INFO &gt; 0 on exit, Z contains the eigenvectors associated
!&gt;          with only the stored eigenvalues.
!&gt;          If  COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          COMPZ = 'V' or 'I', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (4*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, and i is:
!&gt;                &lt;= N  the Cholesky factorization of the matrix could
!&gt;                      not be performed because the leading principal
!&gt;                      minor of order i was not positive.
!&gt;                &gt; N   the SVD algorithm failed to converge;
!&gt;                      if INFO = N+i, i off-diagonal elements of the
!&gt;                      bidiagonal factor did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zpteqr (character compz, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer info)</h3>
<p><b>ZPTEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPTEQR computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric positive definite tridiagonal matrix by first factoring the
!&gt; matrix using DPTTRF and then calling ZBDSQR to compute the singular
!&gt; values of the bidiagonal factor.
!&gt;
!&gt; This routine computes the eigenvalues of the positive definite
!&gt; tridiagonal matrix to high relative accuracy.  This means that if the
!&gt; eigenvalues range over many orders of magnitude in size, then the
!&gt; small eigenvalues and corresponding eigenvectors will be computed
!&gt; more accurately than, for example, with the standard QR method.
!&gt;
!&gt; The eigenvectors of a full or band positive definite Hermitian matrix
!&gt; can also be found if ZHETRD, ZHPTRD, or ZHBTRD has been used to
!&gt; reduce this matrix to tridiagonal form.  (The reduction to
!&gt; tridiagonal form, however, may preclude the possibility of obtaining
!&gt; high relative accuracy in the small eigenvalues of the original
!&gt; matrix, if these eigenvalues range over many orders of magnitude.)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'V':  Compute eigenvectors of original Hermitian
!&gt;                  matrix also.  Array Z contains the unitary matrix
!&gt;                  used to reduce the original matrix to tridiagonal
!&gt;                  form.
!&gt;          = 'I':  Compute eigenvectors of tridiagonal matrix also.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix.
!&gt;          On normal exit, D contains the eigenvalues, in descending
!&gt;          order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the unitary matrix used in the
!&gt;          reduction to tridiagonal form.
!&gt;          On exit, if COMPZ = 'V', the orthonormal eigenvectors of the
!&gt;          original Hermitian matrix;
!&gt;          if COMPZ = 'I', the orthonormal eigenvectors of the
!&gt;          tridiagonal matrix.
!&gt;          If INFO &gt; 0 on exit, Z contains the eigenvectors associated
!&gt;          with only the stored eigenvalues.
!&gt;          If  COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          COMPZ = 'V' or 'I', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (4*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, and i is:
!&gt;                &lt;= N  the Cholesky factorization of the matrix could
!&gt;                      not be performed because the leading principal
!&gt;                      minor of order i was not positive.
!&gt;                &gt; N   the SVD algorithm failed to converge;
!&gt;                      if INFO = N+i, i off-diagonal elements of the
!&gt;                      bidiagonal factor did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
