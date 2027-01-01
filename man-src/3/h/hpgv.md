---
title: "hpgv(3)"
name: "hpgv"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hpgv/"
description: "hpgv – {hp,sp}gv: eig, QR iteration"
---

<p>hpgv – {hp,sp}gv: eig, QR iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chpgv (itype, jobz, uplo, n, ap, bp, w, z, ldz, work, rwork, info) CHPGV subroutine dspgv (itype, jobz, uplo, n, ap, bp, w, z, ldz, work, info) DSPGV subroutine sspgv (itype, jobz, uplo, n, ap, bp, w, z, ldz, work, info) SSPGV subroutine zhpgv (itype, jobz, uplo, n, ap, bp, w, z, ldz, work, rwork, info) ZHPGV</p> <h2>Function Documentation</h2> <h3>subroutine chpgv (integer itype, character jobz, character uplo, integer n, complex, dimension( * ) ap, complex, dimension( * ) bp, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CHPGV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPGV computes all the eigenvalues and, optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.
!&gt; Here A and B are assumed to be Hermitian, stored in packed format,
!&gt; and B is also positive definite.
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
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the matrix Z of
!&gt;          eigenvectors.  The eigenvectors are normalized as follows:
!&gt;          if ITYPE = 1 or 2, Z**H*B*Z = I;
!&gt;          if ITYPE = 3, Z**H*inv(B)*Z = I.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (max(1, 2*N-1))
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (max(1, 3*N-2))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  CPPTRF or CHPEV returned an error code:
!&gt;             &lt;= N:  if INFO = i, CHPEV failed to converge;
!&gt;                    i off-diagonal elements of an intermediate
!&gt;                    tridiagonal form did not convergeto zero;
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= n, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dspgv (integer itype, character jobz, character uplo, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) bp, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer info)</h3>
<p><b>DSPGV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPGV computes all the eigenvalues and, optionally, the eigenvectors
!&gt; of a real generalized symmetric-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.
!&gt; Here A and B are assumed to be symmetric, stored in packed format,
!&gt; and B is also positive definite.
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
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the matrix Z of
!&gt;          eigenvectors.  The eigenvectors are normalized as follows:
!&gt;          if ITYPE = 1 or 2, Z**T*B*Z = I;
!&gt;          if ITYPE = 3, Z**T*inv(B)*Z = I.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (3*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  DPPTRF or DSPEV returned an error code:
!&gt;             &lt;= N:  if INFO = i, DSPEV failed to converge;
!&gt;                    i off-diagonal elements of an intermediate
!&gt;                    tridiagonal form did not converge to zero.
!&gt;             &gt; N:   if INFO = n + i, for 1 &lt;= i &lt;= n, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sspgv (integer itype, character jobz, character uplo, integer n, real, dimension( * ) ap, real, dimension( * ) bp, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer info)</h3>
<p><b>SSPGV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPGV computes all the eigenvalues and, optionally, the eigenvectors
!&gt; of a real generalized symmetric-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.
!&gt; Here A and B are assumed to be symmetric, stored in packed format,
!&gt; and B is also positive definite.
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
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the matrix Z of
!&gt;          eigenvectors.  The eigenvectors are normalized as follows:
!&gt;          if ITYPE = 1 or 2, Z**T*B*Z = I;
!&gt;          if ITYPE = 3, Z**T*inv(B)*Z = I.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (3*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  SPPTRF or SSPEV returned an error code:
!&gt;             &lt;= N:  if INFO = i, SSPEV failed to converge;
!&gt;                    i off-diagonal elements of an intermediate
!&gt;                    tridiagonal form did not converge to zero.
!&gt;             &gt; N:   if INFO = n + i, for 1 &lt;= i &lt;= n, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhpgv (integer itype, character jobz, character uplo, integer n, complex*16, dimension( * ) ap, complex*16, dimension( * ) bp, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZHPGV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPGV computes all the eigenvalues and, optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.
!&gt; Here A and B are assumed to be Hermitian, stored in packed format,
!&gt; and B is also positive definite.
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
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the matrix Z of
!&gt;          eigenvectors.  The eigenvectors are normalized as follows:
!&gt;          if ITYPE = 1 or 2, Z**H*B*Z = I;
!&gt;          if ITYPE = 3, Z**H*inv(B)*Z = I.
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (max(1, 2*N-1))
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (max(1, 3*N-2))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  ZPPTRF or ZHPEV returned an error code:
!&gt;             &lt;= N:  if INFO = i, ZHPEV failed to converge;
!&gt;                    i off-diagonal elements of an intermediate
!&gt;                    tridiagonal form did not convergeto zero;
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= n, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
