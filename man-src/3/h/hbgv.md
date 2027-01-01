---
title: "hbgv(3)"
name: "hbgv"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hbgv/"
description: "hbgv – {hb,sb}gv: eig, QR iteration"
---

<p>hbgv – {hb,sb}gv: eig, QR iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chbgv (jobz, uplo, n, ka, kb, ab, ldab, bb, ldbb, w, z, ldz, work, rwork, info) CHBGV subroutine dsbgv (jobz, uplo, n, ka, kb, ab, ldab, bb, ldbb, w, z, ldz, work, info) DSBGV subroutine ssbgv (jobz, uplo, n, ka, kb, ab, ldab, bb, ldbb, w, z, ldz, work, info) SSBGV subroutine zhbgv (jobz, uplo, n, ka, kb, ab, ldab, bb, ldbb, w, z, ldz, work, rwork, info) ZHBGV</p> <h2>Function Documentation</h2> <h3>subroutine chbgv (character jobz, character uplo, integer n, integer ka, integer kb, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldbb, * ) bb, integer ldbb, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CHBGV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHBGV computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite banded eigenproblem, of
!&gt; the form A*x=(lambda)*B*x. Here A and B are assumed to be Hermitian
!&gt; and banded, and B is also positive definite.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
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

<pre>!&gt;          RWORK is REAL array, dimension (3*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is:
!&gt;             &lt;= N:  the algorithm failed to converge:
!&gt;                    i off-diagonal elements of an intermediate
!&gt;                    tridiagonal form did not converge to zero;
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then CPBSTF
!&gt;                    returned INFO = i: B is not positive definite.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsbgv (character jobz, character uplo, integer n, integer ka, integer kb, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( ldbb, * ) bb, integer ldbb, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer info)</h3>
<p><b>DSBGV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSBGV computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a real generalized symmetric-definite banded eigenproblem, of
!&gt; the form A*x=(lambda)*B*x. Here A and B are assumed to be symmetric
!&gt; and banded, and B is also positive definite.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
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
!&gt;          if UPLO = 'U', BB(kb+1+i-j,j) = B(i,j) for max(1,j-kb)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', BB(1+i-j,j)    = B(i,j) for j&lt;=i&lt;=min(n,j+kb).
!&gt;
!&gt;          On exit, the factor S from the split Cholesky factorization
!&gt;          B = S**T*S, as returned by DPBSTF.
!&gt; </pre>
<p><i>LDBB</i></p>

<pre>!&gt;          LDBB is INTEGER
!&gt;          The leading dimension of the array BB.  LDBB &gt;= KB+1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the matrix Z of
!&gt;          eigenvectors, with the i-th column of Z holding the
!&gt;          eigenvector associated with W(i). The eigenvectors are
!&gt;          normalized so that Z**T*B*Z = I.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (3*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is:
!&gt;             &lt;= N:  the algorithm failed to converge:
!&gt;                    i off-diagonal elements of an intermediate
!&gt;                    tridiagonal form did not converge to zero;
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then DPBSTF
!&gt;                    returned INFO = i: B is not positive definite.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssbgv (character jobz, character uplo, integer n, integer ka, integer kb, real, dimension( ldab, * ) ab, integer ldab, real, dimension( ldbb, * ) bb, integer ldbb, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer info)</h3>
<p><b>SSBGV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSBGV computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a real generalized symmetric-definite banded eigenproblem, of
!&gt; the form A*x=(lambda)*B*x. Here A and B are assumed to be symmetric
!&gt; and banded, and B is also positive definite.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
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
!&gt;          if UPLO = 'U', BB(kb+1+i-j,j) = B(i,j) for max(1,j-kb)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', BB(1+i-j,j)    = B(i,j) for j&lt;=i&lt;=min(n,j+kb).
!&gt;
!&gt;          On exit, the factor S from the split Cholesky factorization
!&gt;          B = S**T*S, as returned by SPBSTF.
!&gt; </pre>
<p><i>LDBB</i></p>

<pre>!&gt;          LDBB is INTEGER
!&gt;          The leading dimension of the array BB.  LDBB &gt;= KB+1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the matrix Z of
!&gt;          eigenvectors, with the i-th column of Z holding the
!&gt;          eigenvector associated with W(i). The eigenvectors are
!&gt;          normalized so that Z**T*B*Z = I.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (3*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is:
!&gt;             &lt;= N:  the algorithm failed to converge:
!&gt;                    i off-diagonal elements of an intermediate
!&gt;                    tridiagonal form did not converge to zero;
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then SPBSTF
!&gt;                    returned INFO = i: B is not positive definite.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhbgv (character jobz, character uplo, integer n, integer ka, integer kb, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldbb, * ) bb, integer ldbb, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZHBGV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHBGV computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite banded eigenproblem, of
!&gt; the form A*x=(lambda)*B*x. Here A and B are assumed to be Hermitian
!&gt; and banded, and B is also positive definite.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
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

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (3*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is:
!&gt;             &lt;= N:  the algorithm failed to converge:
!&gt;                    i off-diagonal elements of an intermediate
!&gt;                    tridiagonal form did not converge to zero;
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then ZPBSTF
!&gt;                    returned INFO = i: B is not positive definite.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
