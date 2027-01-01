---
title: "hegv_2stage(3)"
name: "hegv_2stage"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hegv_2stage/"
description: "hegv_2stage – {he,sy}gv_2stage: eig, QR iteration, 2-stage"
---

<p>hegv_2stage – {he,sy}gv_2stage: eig, QR iteration, 2-stage</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chegv_2stage (itype, jobz, uplo, n, a, lda, b, ldb, w, work, lwork, rwork, info) CHEGV_2STAGE subroutine dsygv_2stage (itype, jobz, uplo, n, a, lda, b, ldb, w, work, lwork, info) DSYGV_2STAGE subroutine ssygv_2stage (itype, jobz, uplo, n, a, lda, b, ldb, w, work, lwork, info) SSYGV_2STAGE subroutine zhegv_2stage (itype, jobz, uplo, n, a, lda, b, ldb, w, work, lwork, rwork, info) ZHEGV_2STAGE</p> <h2>Function Documentation</h2> <h3>subroutine chegv_2stage (integer itype, character jobz, character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, real, dimension( * ) w, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b>CHEGV_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHEGV_2STAGE computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.
!&gt; Here A and B are assumed to be Hermitian and B is also
!&gt; positive definite.
!&gt; This routine use the 2stage technique for the reduction to tridiagonal
!&gt; which showed higher performance on recent architecture and for large
!&gt; sizes N&gt;2000.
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
!&gt;                  Not available in this release.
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
!&gt;          On entry, the Hermitian positive definite matrix B.
!&gt;          If UPLO = 'U', the leading N-by-N upper triangular part of B
!&gt;          contains the upper triangular part of the matrix B.
!&gt;          If UPLO = 'L', the leading N-by-N lower triangular part of B
!&gt;          contains the lower triangular part of the matrix B.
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
!&gt;          The length of the array WORK. LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be queried.
!&gt;                                   LWORK = MAX(1, dimension) where
!&gt;                                   dimension = max(stage1,stage2) + (KD+1)*N + N
!&gt;                                             = N*KD + N*max(KD+1,FACTOPTNB)
!&gt;                                               + max(2*KD*KD, KD*NTHREADS)
!&gt;                                               + (KD+1)*N + N
!&gt;                                   where KD is the blocking size of the reduction,
!&gt;                                   FACTOPTNB is the blocking used by the QR or LQ
!&gt;                                   algorithm, usually FACTOPTNB=128 is a good choice
!&gt;                                   NTHREADS is the number of threads used when
!&gt;                                   openMP compilation is enabled, otherwise =1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be queried. Not yet available
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (max(1, 3*N-2))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  CPOTRF or CHEEV returned an error code:
!&gt;             &lt;= N:  if INFO = i, CHEEV failed to converge;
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  All details about the 2stage techniques are available in:
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h3>subroutine dsygv_2stage (integer itype, character jobz, character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) w, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYGV_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYGV_2STAGE computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a real generalized symmetric-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.
!&gt; Here A and B are assumed to be symmetric and B is also
!&gt; positive definite.
!&gt; This routine use the 2stage technique for the reduction to tridiagonal
!&gt; which showed higher performance on recent architecture and for large
!&gt; sizes N&gt;2000.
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
!&gt;                  Not available in this release.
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
!&gt;          On entry, the symmetric positive definite matrix B.
!&gt;          If UPLO = 'U', the leading N-by-N upper triangular part of B
!&gt;          contains the upper triangular part of the matrix B.
!&gt;          If UPLO = 'L', the leading N-by-N lower triangular part of B
!&gt;          contains the lower triangular part of the matrix B.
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
!&gt;          The length of the array WORK. LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be queried.
!&gt;                                   LWORK = MAX(1, dimension) where
!&gt;                                   dimension = max(stage1,stage2) + (KD+1)*N + 2*N
!&gt;                                             = N*KD + N*max(KD+1,FACTOPTNB)
!&gt;                                               + max(2*KD*KD, KD*NTHREADS)
!&gt;                                               + (KD+1)*N + 2*N
!&gt;                                   where KD is the blocking size of the reduction,
!&gt;                                   FACTOPTNB is the blocking used by the QR or LQ
!&gt;                                   algorithm, usually FACTOPTNB=128 is a good choice
!&gt;                                   NTHREADS is the number of threads used when
!&gt;                                   openMP compilation is enabled, otherwise =1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be queried. Not yet available
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  DPOTRF or DSYEV returned an error code:
!&gt;             &lt;= N:  if INFO = i, DSYEV failed to converge;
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  All details about the 2stage techniques are available in:
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h3>subroutine ssygv_2stage (integer itype, character jobz, character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) w, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYGV_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYGV_2STAGE computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a real generalized symmetric-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.
!&gt; Here A and B are assumed to be symmetric and B is also
!&gt; positive definite.
!&gt; This routine use the 2stage technique for the reduction to tridiagonal
!&gt; which showed higher performance on recent architecture and for large
!&gt; sizes N&gt;2000.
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
!&gt;                  Not available in this release.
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
!&gt;          On entry, the symmetric positive definite matrix B.
!&gt;          If UPLO = 'U', the leading N-by-N upper triangular part of B
!&gt;          contains the upper triangular part of the matrix B.
!&gt;          If UPLO = 'L', the leading N-by-N lower triangular part of B
!&gt;          contains the lower triangular part of the matrix B.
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
!&gt;          The length of the array WORK. LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be queried.
!&gt;                                   LWORK = MAX(1, dimension) where
!&gt;                                   dimension = max(stage1,stage2) + (KD+1)*N + 2*N
!&gt;                                             = N*KD + N*max(KD+1,FACTOPTNB)
!&gt;                                               + max(2*KD*KD, KD*NTHREADS)
!&gt;                                               + (KD+1)*N + 2*N
!&gt;                                   where KD is the blocking size of the reduction,
!&gt;                                   FACTOPTNB is the blocking used by the QR or LQ
!&gt;                                   algorithm, usually FACTOPTNB=128 is a good choice
!&gt;                                   NTHREADS is the number of threads used when
!&gt;                                   openMP compilation is enabled, otherwise =1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be queried. Not yet available
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  SPOTRF or SSYEV returned an error code:
!&gt;             &lt;= N:  if INFO = i, SSYEV failed to converge;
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  All details about the 2stage techniques are available in:
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h3>subroutine zhegv_2stage (integer itype, character jobz, character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) w, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZHEGV_2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHEGV_2STAGE computes all the eigenvalues, and optionally, the eigenvectors
!&gt; of a complex generalized Hermitian-definite eigenproblem, of the form
!&gt; A*x=(lambda)*B*x,  A*Bx=(lambda)*x,  or B*A*x=(lambda)*x.
!&gt; Here A and B are assumed to be Hermitian and B is also
!&gt; positive definite.
!&gt; This routine use the 2stage technique for the reduction to tridiagonal
!&gt; which showed higher performance on recent architecture and for large
!&gt; sizes N&gt;2000.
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
!&gt;                  Not available in this release.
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
!&gt;          On entry, the Hermitian positive definite matrix B.
!&gt;          If UPLO = 'U', the leading N-by-N upper triangular part of B
!&gt;          contains the upper triangular part of the matrix B.
!&gt;          If UPLO = 'L', the leading N-by-N lower triangular part of B
!&gt;          contains the lower triangular part of the matrix B.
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
!&gt;          The length of the array WORK. LWORK &gt;= 1, when N &lt;= 1;
!&gt;          otherwise
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be queried.
!&gt;                                   LWORK = MAX(1, dimension) where
!&gt;                                   dimension = max(stage1,stage2) + (KD+1)*N + N
!&gt;                                             = N*KD + N*max(KD+1,FACTOPTNB)
!&gt;                                               + max(2*KD*KD, KD*NTHREADS)
!&gt;                                               + (KD+1)*N + N
!&gt;                                   where KD is the blocking size of the reduction,
!&gt;                                   FACTOPTNB is the blocking used by the QR or LQ
!&gt;                                   algorithm, usually FACTOPTNB=128 is a good choice
!&gt;                                   NTHREADS is the number of threads used when
!&gt;                                   openMP compilation is enabled, otherwise =1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be queried. Not yet available
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (max(1, 3*N-2))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  ZPOTRF or ZHEEV returned an error code:
!&gt;             &lt;= N:  if INFO = i, ZHEEV failed to converge;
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  All details about the 2stage techniques are available in:
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
