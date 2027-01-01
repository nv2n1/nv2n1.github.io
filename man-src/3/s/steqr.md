---
title: "steqr(3)"
name: "steqr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-steqr/"
description: "steqr – steqr: eig, QR iteration"
---

<p>steqr – steqr: eig, QR iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine csteqr (compz, n, d, e, z, ldz, work, info) CSTEQR subroutine dsteqr (compz, n, d, e, z, ldz, work, info) DSTEQR subroutine ssteqr (compz, n, d, e, z, ldz, work, info) SSTEQR subroutine zsteqr (compz, n, d, e, z, ldz, work, info) ZSTEQR</p> <h2>Function Documentation</h2> <h3>subroutine csteqr (character compz, integer n, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer info)</h3>
<p><b>CSTEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSTEQR computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric tridiagonal matrix using the implicit QL or QR method.
!&gt; The eigenvectors of a full or band complex Hermitian matrix can also
!&gt; be found if CHETRD or CHPTRD or CHBTRD has been used to reduce this
!&gt; matrix to tridiagonal form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'V':  Compute eigenvalues and eigenvectors of the original
!&gt;                  Hermitian matrix.  On entry, Z must contain the
!&gt;                  unitary matrix used to reduce the original matrix
!&gt;                  to tridiagonal form.
!&gt;          = 'I':  Compute eigenvalues and eigenvectors of the
!&gt;                  tridiagonal matrix.  Z is initialized to the identity
!&gt;                  matrix.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the diagonal elements of the tridiagonal matrix.
!&gt;          On exit, if INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          On entry, if  COMPZ = 'V', then Z contains the unitary
!&gt;          matrix used in the reduction to tridiagonal form.
!&gt;          On exit, if INFO = 0, then if COMPZ = 'V', Z contains the
!&gt;          orthonormal eigenvectors of the original Hermitian matrix,
!&gt;          and if COMPZ = 'I', Z contains the orthonormal eigenvectors
!&gt;          of the symmetric tridiagonal matrix.
!&gt;          If COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          eigenvectors are desired, then  LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (max(1,2*N-2))
!&gt;          If COMPZ = 'N', then WORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  the algorithm has failed to find all the eigenvalues in
!&gt;                a total of 30*N iterations; if INFO = i, then i
!&gt;                elements of E have not converged to zero; on exit, D
!&gt;                and E contain the elements of a symmetric tridiagonal
!&gt;                matrix which is unitarily similar to the original
!&gt;                matrix.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsteqr (character compz, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer info)</h3>
<p><b>DSTEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSTEQR computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric tridiagonal matrix using the implicit QL or QR method.
!&gt; The eigenvectors of a full or band symmetric matrix can also be found
!&gt; if DSYTRD or DSPTRD or DSBTRD has been used to reduce this matrix to
!&gt; tridiagonal form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'V':  Compute eigenvalues and eigenvectors of the original
!&gt;                  symmetric matrix.  On entry, Z must contain the
!&gt;                  orthogonal matrix used to reduce the original matrix
!&gt;                  to tridiagonal form.
!&gt;          = 'I':  Compute eigenvalues and eigenvectors of the
!&gt;                  tridiagonal matrix.  Z is initialized to the identity
!&gt;                  matrix.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the diagonal elements of the tridiagonal matrix.
!&gt;          On exit, if INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
!&gt;          On entry, if  COMPZ = 'V', then Z contains the orthogonal
!&gt;          matrix used in the reduction to tridiagonal form.
!&gt;          On exit, if INFO = 0, then if  COMPZ = 'V', Z contains the
!&gt;          orthonormal eigenvectors of the original symmetric matrix,
!&gt;          and if COMPZ = 'I', Z contains the orthonormal eigenvectors
!&gt;          of the symmetric tridiagonal matrix.
!&gt;          If COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          eigenvectors are desired, then  LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (max(1,2*N-2))
!&gt;          If COMPZ = 'N', then WORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  the algorithm has failed to find all the eigenvalues in
!&gt;                a total of 30*N iterations; if INFO = i, then i
!&gt;                elements of E have not converged to zero; on exit, D
!&gt;                and E contain the elements of a symmetric tridiagonal
!&gt;                matrix which is orthogonally similar to the original
!&gt;                matrix.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssteqr (character compz, integer n, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer info)</h3>
<p><b>SSTEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSTEQR computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric tridiagonal matrix using the implicit QL or QR method.
!&gt; The eigenvectors of a full or band symmetric matrix can also be found
!&gt; if SSYTRD or SSPTRD or SSBTRD has been used to reduce this matrix to
!&gt; tridiagonal form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'V':  Compute eigenvalues and eigenvectors of the original
!&gt;                  symmetric matrix.  On entry, Z must contain the
!&gt;                  orthogonal matrix used to reduce the original matrix
!&gt;                  to tridiagonal form.
!&gt;          = 'I':  Compute eigenvalues and eigenvectors of the
!&gt;                  tridiagonal matrix.  Z is initialized to the identity
!&gt;                  matrix.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the diagonal elements of the tridiagonal matrix.
!&gt;          On exit, if INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
!&gt;          On entry, if  COMPZ = 'V', then Z contains the orthogonal
!&gt;          matrix used in the reduction to tridiagonal form.
!&gt;          On exit, if INFO = 0, then if  COMPZ = 'V', Z contains the
!&gt;          orthonormal eigenvectors of the original symmetric matrix,
!&gt;          and if COMPZ = 'I', Z contains the orthonormal eigenvectors
!&gt;          of the symmetric tridiagonal matrix.
!&gt;          If COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          eigenvectors are desired, then  LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (max(1,2*N-2))
!&gt;          If COMPZ = 'N', then WORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  the algorithm has failed to find all the eigenvalues in
!&gt;                a total of 30*N iterations; if INFO = i, then i
!&gt;                elements of E have not converged to zero; on exit, D
!&gt;                and E contain the elements of a symmetric tridiagonal
!&gt;                matrix which is orthogonally similar to the original
!&gt;                matrix.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsteqr (character compz, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer info)</h3>
<p><b>ZSTEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSTEQR computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric tridiagonal matrix using the implicit QL or QR method.
!&gt; The eigenvectors of a full or band complex Hermitian matrix can also
!&gt; be found if ZHETRD or ZHPTRD or ZHBTRD has been used to reduce this
!&gt; matrix to tridiagonal form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'V':  Compute eigenvalues and eigenvectors of the original
!&gt;                  Hermitian matrix.  On entry, Z must contain the
!&gt;                  unitary matrix used to reduce the original matrix
!&gt;                  to tridiagonal form.
!&gt;          = 'I':  Compute eigenvalues and eigenvectors of the
!&gt;                  tridiagonal matrix.  Z is initialized to the identity
!&gt;                  matrix.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the diagonal elements of the tridiagonal matrix.
!&gt;          On exit, if INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          On entry, if  COMPZ = 'V', then Z contains the unitary
!&gt;          matrix used in the reduction to tridiagonal form.
!&gt;          On exit, if INFO = 0, then if COMPZ = 'V', Z contains the
!&gt;          orthonormal eigenvectors of the original Hermitian matrix,
!&gt;          and if COMPZ = 'I', Z contains the orthonormal eigenvectors
!&gt;          of the symmetric tridiagonal matrix.
!&gt;          If COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          eigenvectors are desired, then  LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (max(1,2*N-2))
!&gt;          If COMPZ = 'N', then WORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  the algorithm has failed to find all the eigenvalues in
!&gt;                a total of 30*N iterations; if INFO = i, then i
!&gt;                elements of E have not converged to zero; on exit, D
!&gt;                and E contain the elements of a symmetric tridiagonal
!&gt;                matrix which is unitarily similar to the original
!&gt;                matrix.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
