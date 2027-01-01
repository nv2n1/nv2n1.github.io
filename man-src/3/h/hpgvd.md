---
title: "hpgvd(3)"
name: "hpgvd"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hpgvd/"
description: "hpgvd – {hp,sp}gvd: eig, divide and conquer"
---

<p>hpgvd – {hp,sp}gvd: eig, divide and conquer</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chpgvd (itype, jobz, uplo, n, ap, bp, w, z, ldz, work, lwork, rwork, lrwork, iwork, liwork, info) CHPGVD subroutine dspgvd (itype, jobz, uplo, n, ap, bp, w, z, ldz, work, lwork, iwork, liwork, info) DSPGVD subroutine sspgvd (itype, jobz, uplo, n, ap, bp, w, z, ldz, work, lwork, iwork, liwork, info) SSPGVD subroutine zhpgvd (itype, jobz, uplo, n, ap, bp, w, z, ldz, work, lwork, rwork, lrwork, iwork, liwork, info) ZHPGVD</p> <h2>Function Documentation</h2> <h3>subroutine chpgvd (integer itype, character jobz, character uplo, integer n, complex, dimension( * ) ap, complex, dimension( * ) bp, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>CHPGVD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPGVD computes all the eigenvalues and, optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A and
!&gt; B are assumed to be Hermitian, stored in packed format, and B is also
!&gt; positive definite.
!&gt; If eigenvectors are desired, it uses a divide and conquer algorithm.
!&gt;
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

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the required LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of array WORK.
!&gt;          If N &lt;= 1,               LWORK &gt;= 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK &gt;= N.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK &gt;= 2*N.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the required sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (MAX(1,LRWORK))
!&gt;          On exit, if INFO = 0, RWORK(1) returns the required LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of array RWORK.
!&gt;          If N &lt;= 1,               LRWORK &gt;= 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LRWORK &gt;= N.
!&gt;          If JOBZ = 'V' and N &gt; 1, LRWORK &gt;= 1 + 5*N + 2*N**2.
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the required sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the required LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of array IWORK.
!&gt;          If JOBZ  = 'N' or N &lt;= 1, LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LIWORK &gt;= 3 + 5*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the required sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  CPPTRF or CHPEVD returned an error code:
!&gt;             &lt;= N:  if INFO = i, CHPEVD failed to converge;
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine dspgvd (integer itype, character jobz, character uplo, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) bp, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>DSPGVD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPGVD computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a real generalized symmetric-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A and
!&gt; B are assumed to be symmetric, stored in packed format, and B is also
!&gt; positive definite.
!&gt; If eigenvectors are desired, it uses a divide and conquer algorithm.
!&gt;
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the required LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N &lt;= 1,               LWORK &gt;= 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK &gt;= 2*N.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK &gt;= 1 + 6*N + 2*N**2.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the required sizes of the WORK and IWORK
!&gt;          arrays, returns these values as the first entries of the WORK
!&gt;          and IWORK arrays, and no error message related to LWORK or
!&gt;          LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the required LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If JOBZ  = 'N' or N &lt;= 1, LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LIWORK &gt;= 3 + 5*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the required sizes of the WORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK and IWORK arrays, and no error message related to
!&gt;          LWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  DPPTRF or DSPEVD returned an error code:
!&gt;             &lt;= N:  if INFO = i, DSPEVD failed to converge;
!&gt;                    i off-diagonal elements of an intermediate
!&gt;                    tridiagonal form did not converge to zero;
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine sspgvd (integer itype, character jobz, character uplo, integer n, real, dimension( * ) ap, real, dimension( * ) bp, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>SSPGVD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPGVD computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a real generalized symmetric-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A and
!&gt; B are assumed to be symmetric, stored in packed format, and B is also
!&gt; positive definite.
!&gt; If eigenvectors are desired, it uses a divide and conquer algorithm.
!&gt;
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

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the required LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N &lt;= 1,               LWORK &gt;= 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK &gt;= 2*N.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK &gt;= 1 + 6*N + 2*N**2.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the required sizes of the WORK and IWORK
!&gt;          arrays, returns these values as the first entries of the WORK
!&gt;          and IWORK arrays, and no error message related to LWORK or
!&gt;          LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the required LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If JOBZ  = 'N' or N &lt;= 1, LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LIWORK &gt;= 3 + 5*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the required sizes of the WORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK and IWORK arrays, and no error message related to
!&gt;          LWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  SPPTRF or SSPEVD returned an error code:
!&gt;             &lt;= N:  if INFO = i, SSPEVD failed to converge;
!&gt;                    i off-diagonal elements of an intermediate
!&gt;                    tridiagonal form did not converge to zero;
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine zhpgvd (integer itype, character jobz, character uplo, integer n, complex*16, dimension( * ) ap, complex*16, dimension( * ) bp, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>ZHPGVD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPGVD computes all the eigenvalues and, optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A and
!&gt; B are assumed to be Hermitian, stored in packed format, and B is also
!&gt; positive definite.
!&gt; If eigenvectors are desired, it uses a divide and conquer algorithm.
!&gt;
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the required LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N &lt;= 1,               LWORK &gt;= 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK &gt;= N.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK &gt;= 2*N.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the required sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (MAX(1,LRWORK))
!&gt;          On exit, if INFO = 0, RWORK(1) returns the required LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of array RWORK.
!&gt;          If N &lt;= 1,               LRWORK &gt;= 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LRWORK &gt;= N.
!&gt;          If JOBZ = 'V' and N &gt; 1, LRWORK &gt;= 1 + 5*N + 2*N**2.
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the required sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the required LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of array IWORK.
!&gt;          If JOBZ  = 'N' or N &lt;= 1, LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LIWORK &gt;= 3 + 5*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the required sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  ZPPTRF or ZHPEVD returned an error code:
!&gt;             &lt;= N:  if INFO = i, ZHPEVD failed to converge;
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
