---
title: "hegvd(3)"
name: "hegvd"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hegvd/"
description: "hegvd – {he,sy}gvd: eig, divide and conquer"
---

<p>hegvd – {he,sy}gvd: eig, divide and conquer</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chegvd (itype, jobz, uplo, n, a, lda, b, ldb, w, work, lwork, rwork, lrwork, iwork, liwork, info) CHEGVD subroutine dsygvd (itype, jobz, uplo, n, a, lda, b, ldb, w, work, lwork, iwork, liwork, info) DSYGVD subroutine ssygvd (itype, jobz, uplo, n, a, lda, b, ldb, w, work, lwork, iwork, liwork, info) SSYGVD subroutine zhegvd (itype, jobz, uplo, n, a, lda, b, ldb, w, work, lwork, rwork, lrwork, iwork, liwork, info) ZHEGVD</p> <h2>Function Documentation</h2> <h3>subroutine chegvd (integer itype, character jobz, character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, real, dimension( * ) w, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>CHEGVD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHEGVD computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A and
!&gt; B are assumed to be Hermitian and B is also positive definite.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;
!&gt;          On exit, if JOBZ = 'V', then if INFO = 0, A contains the
!&gt;          matrix Z of eigenvectors.  The eigenvectors are normalized
!&gt;          as follows:
!&gt;          if ITYPE = 1 or 2, Z**H*B*Z = I;
!&gt;          if ITYPE = 3, Z**H*inv(B)*Z = I.
!&gt;          If JOBZ = 'N', then on exit the upper triangle (if UPLO='U')
!&gt;          or the lower triangle (if UPLO='L') of A, including the
!&gt;          diagonal, is destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB, N)
!&gt;          On entry, the Hermitian matrix B.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of B contains the
!&gt;          upper triangular part of the matrix B.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of B contains
!&gt;          the lower triangular part of the matrix B.
!&gt;
!&gt;          On exit, if INFO &lt;= N, the part of B containing the matrix is
!&gt;          overwritten by the triangular factor U or L from the Cholesky
!&gt;          factorization B = U**H*U or B = L*L**H.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.
!&gt;          If N &lt;= 1,                LWORK &gt;= 1.
!&gt;          If JOBZ  = 'N' and N &gt; 1, LWORK &gt;= N + 1.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LWORK &gt;= 2*N + N**2.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (MAX(1,LRWORK))
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of the array RWORK.
!&gt;          If N &lt;= 1,                LRWORK &gt;= 1.
!&gt;          If JOBZ  = 'N' and N &gt; 1, LRWORK &gt;= N.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LRWORK &gt;= 1 + 5*N + 2*N**2.
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If N &lt;= 1,                LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'N' and N &gt; 1, LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LIWORK &gt;= 3 + 5*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  CPOTRF or CHEEVD returned an error code:
!&gt;             &lt;= N:  if INFO = i and JOBZ = 'N', then the algorithm
!&gt;                    failed to converge; i off-diagonal elements of an
!&gt;                    intermediate tridiagonal form did not converge to
!&gt;                    zero;
!&gt;                    if INFO = i and JOBZ = 'V', then the algorithm
!&gt;                    failed to compute an eigenvalue while working on
!&gt;                    the submatrix lying in rows and columns INFO/(N+1)
!&gt;                    through mod(INFO,N+1);
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified so that no backsubstitution is performed if CHEEVD fails to
!&gt;  converge (NEIG in old code could be greater than N causing out of
!&gt;  bounds reference to A - reported by Ralf Meyer).  Also corrected the
!&gt;  description of INFO and the test on ITYPE. Sven, 16 Feb 05.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine dsygvd (integer itype, character jobz, character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) w, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>DSYGVD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYGVD computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a real generalized symmetric-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A and
!&gt; B are assumed to be symmetric and B is also positive definite.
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;
!&gt;          On exit, if JOBZ = 'V', then if INFO = 0, A contains the
!&gt;          matrix Z of eigenvectors.  The eigenvectors are normalized
!&gt;          as follows:
!&gt;          if ITYPE = 1 or 2, Z**T*B*Z = I;
!&gt;          if ITYPE = 3, Z**T*inv(B)*Z = I.
!&gt;          If JOBZ = 'N', then on exit the upper triangle (if UPLO='U')
!&gt;          or the lower triangle (if UPLO='L') of A, including the
!&gt;          diagonal, is destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, N)
!&gt;          On entry, the symmetric matrix B.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of B contains the
!&gt;          upper triangular part of the matrix B.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of B contains
!&gt;          the lower triangular part of the matrix B.
!&gt;
!&gt;          On exit, if INFO &lt;= N, the part of B containing the matrix is
!&gt;          overwritten by the triangular factor U or L from the Cholesky
!&gt;          factorization B = U**T*U or B = L*L**T.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N &lt;= 1,               LWORK &gt;= 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK &gt;= 2*N+1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK &gt;= 1 + 6*N + 2*N**2.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK and IWORK
!&gt;          arrays, returns these values as the first entries of the WORK
!&gt;          and IWORK arrays, and no error message related to LWORK or
!&gt;          LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If N &lt;= 1,                LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'N' and N &gt; 1, LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LIWORK &gt;= 3 + 5*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK and IWORK arrays, and no error message related to
!&gt;          LWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  DPOTRF or DSYEVD returned an error code:
!&gt;             &lt;= N:  if INFO = i and JOBZ = 'N', then the algorithm
!&gt;                    failed to converge; i off-diagonal elements of an
!&gt;                    intermediate tridiagonal form did not converge to
!&gt;                    zero;
!&gt;                    if INFO = i and JOBZ = 'V', then the algorithm
!&gt;                    failed to compute an eigenvalue while working on
!&gt;                    the submatrix lying in rows and columns INFO/(N+1)
!&gt;                    through mod(INFO,N+1);
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified so that no backsubstitution is performed if DSYEVD fails to
!&gt;  converge (NEIG in old code could be greater than N causing out of
!&gt;  bounds reference to A - reported by Ralf Meyer).  Also corrected the
!&gt;  description of INFO and the test on ITYPE. Sven, 16 Feb 05.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine ssygvd (integer itype, character jobz, character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) w, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>SSYGVD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYGVD computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a real generalized symmetric-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A and
!&gt; B are assumed to be symmetric and B is also positive definite.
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;
!&gt;          On exit, if JOBZ = 'V', then if INFO = 0, A contains the
!&gt;          matrix Z of eigenvectors.  The eigenvectors are normalized
!&gt;          as follows:
!&gt;          if ITYPE = 1 or 2, Z**T*B*Z = I;
!&gt;          if ITYPE = 3, Z**T*inv(B)*Z = I.
!&gt;          If JOBZ = 'N', then on exit the upper triangle (if UPLO='U')
!&gt;          or the lower triangle (if UPLO='L') of A, including the
!&gt;          diagonal, is destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, N)
!&gt;          On entry, the symmetric matrix B.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of B contains the
!&gt;          upper triangular part of the matrix B.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of B contains
!&gt;          the lower triangular part of the matrix B.
!&gt;
!&gt;          On exit, if INFO &lt;= N, the part of B containing the matrix is
!&gt;          overwritten by the triangular factor U or L from the Cholesky
!&gt;          factorization B = U**T*U or B = L*L**T.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N &lt;= 1,               LWORK &gt;= 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK &gt;= 2*N+1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK &gt;= 1 + 6*N + 2*N**2.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK and IWORK
!&gt;          arrays, returns these values as the first entries of the WORK
!&gt;          and IWORK arrays, and no error message related to LWORK or
!&gt;          LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If N &lt;= 1,                LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'N' and N &gt; 1, LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LIWORK &gt;= 3 + 5*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK and IWORK arrays, and no error message related to
!&gt;          LWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  SPOTRF or SSYEVD returned an error code:
!&gt;             &lt;= N:  if INFO = i and JOBZ = 'N', then the algorithm
!&gt;                    failed to converge; i off-diagonal elements of an
!&gt;                    intermediate tridiagonal form did not converge to
!&gt;                    zero;
!&gt;                    if INFO = i and JOBZ = 'V', then the algorithm
!&gt;                    failed to compute an eigenvalue while working on
!&gt;                    the submatrix lying in rows and columns INFO/(N+1)
!&gt;                    through mod(INFO,N+1);
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified so that no backsubstitution is performed if SSYEVD fails to
!&gt;  converge (NEIG in old code could be greater than N causing out of
!&gt;  bounds reference to A - reported by Ralf Meyer).  Also corrected the
!&gt;  description of INFO and the test on ITYPE. Sven, 16 Feb 05.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine zhegvd (integer itype, character jobz, character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) w, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>ZHEGVD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHEGVD computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.  Here A and
!&gt; B are assumed to be Hermitian and B is also positive definite.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of A contains the
!&gt;          upper triangular part of the matrix A.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of A contains
!&gt;          the lower triangular part of the matrix A.
!&gt;
!&gt;          On exit, if JOBZ = 'V', then if INFO = 0, A contains the
!&gt;          matrix Z of eigenvectors.  The eigenvectors are normalized
!&gt;          as follows:
!&gt;          if ITYPE = 1 or 2, Z**H*B*Z = I;
!&gt;          if ITYPE = 3, Z**H*inv(B)*Z = I.
!&gt;          If JOBZ = 'N', then on exit the upper triangle (if UPLO='U')
!&gt;          or the lower triangle (if UPLO='L') of A, including the
!&gt;          diagonal, is destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB, N)
!&gt;          On entry, the Hermitian matrix B.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of B contains the
!&gt;          upper triangular part of the matrix B.  If UPLO = 'L',
!&gt;          the leading N-by-N lower triangular part of B contains
!&gt;          the lower triangular part of the matrix B.
!&gt;
!&gt;          On exit, if INFO &lt;= N, the part of B containing the matrix is
!&gt;          overwritten by the triangular factor U or L from the Cholesky
!&gt;          factorization B = U**H*U or B = L*L**H.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.
!&gt;          If N &lt;= 1,                LWORK &gt;= 1.
!&gt;          If JOBZ  = 'N' and N &gt; 1, LWORK &gt;= N + 1.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LWORK &gt;= 2*N + N**2.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (MAX(1,LRWORK))
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of the array RWORK.
!&gt;          If N &lt;= 1,                LRWORK &gt;= 1.
!&gt;          If JOBZ  = 'N' and N &gt; 1, LRWORK &gt;= N.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LRWORK &gt;= 1 + 5*N + 2*N**2.
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If N &lt;= 1,                LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'N' and N &gt; 1, LIWORK &gt;= 1.
!&gt;          If JOBZ  = 'V' and N &gt; 1, LIWORK &gt;= 3 + 5*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  ZPOTRF or ZHEEVD returned an error code:
!&gt;             &lt;= N:  if INFO = i and JOBZ = 'N', then the algorithm
!&gt;                    failed to converge; i off-diagonal elements of an
!&gt;                    intermediate tridiagonal form did not converge to
!&gt;                    zero;
!&gt;                    if INFO = i and JOBZ = 'V', then the algorithm
!&gt;                    failed to compute an eigenvalue while working on
!&gt;                    the submatrix lying in rows and columns INFO/(N+1)
!&gt;                    through mod(INFO,N+1);
!&gt;             &gt; N:   if INFO = N + i, for 1 &lt;= i &lt;= N, then the leading
!&gt;                    principal minor of order i of B is not positive.
!&gt;                    The factorization of B could not be completed and
!&gt;                    no eigenvalues or eigenvectors were computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified so that no backsubstitution is performed if ZHEEVD fails to
!&gt;  converge (NEIG in old code could be greater than N causing out of
!&gt;  bounds reference to A - reported by Ralf Meyer).  Also corrected the
!&gt;  description of INFO and the test on ITYPE. Sven, 16 Feb 05.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
