---
title: "gesvdq(3)"
name: "gesvdq"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gesvdq/"
description: "gesvdq – gesvdq: SVD, QR with pivoting"
---

<p>gesvdq – gesvdq: SVD, QR with pivoting</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgesvdq (joba, jobp, jobr, jobu, jobv, m, n, a, lda, s, u, ldu, v, ldv, numrank, iwork, liwork, cwork, lcwork, rwork, lrwork, info) CGESVDQ computes the singular value decomposition (SVD) with a QR-Preconditioned QR SVD Method for GE matrices subroutine dgesvdq (joba, jobp, jobr, jobu, jobv, m, n, a, lda, s, u, ldu, v, ldv, numrank, iwork, liwork, work, lwork, rwork, lrwork, info) DGESVDQ computes the singular value decomposition (SVD) with a QR-Preconditioned QR SVD Method for GE matrices subroutine sgesvdq (joba, jobp, jobr, jobu, jobv, m, n, a, lda, s, u, ldu, v, ldv, numrank, iwork, liwork, work, lwork, rwork, lrwork, info) SGESVDQ computes the singular value decomposition (SVD) with a QR-Preconditioned QR SVD Method for GE matrices subroutine zgesvdq (joba, jobp, jobr, jobu, jobv, m, n, a, lda, s, u, ldu, v, ldv, numrank, iwork, liwork, cwork, lcwork, rwork, lrwork, info) ZGESVDQ computes the singular value decomposition (SVD) with a QR-Preconditioned QR SVD Method for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgesvdq (character joba, character jobp, character jobr, character jobu, character jobv, integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) s, complex, dimension( ldu, * ) u, integer ldu, complex, dimension( ldv, * ) v, integer ldv, integer numrank, integer, dimension( * ) iwork, integer liwork, complex, dimension( * ) cwork, integer lcwork, real, dimension( * ) rwork, integer lrwork, integer info)</h3>
<p><b> CGESVDQ computes the singular value decomposition (SVD) with a QR-Preconditioned QR SVD Method for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGESVDQ computes the singular value decomposition (SVD) of a complex
!&gt; M-by-N matrix A, where M &gt;= N. The SVD of A is written as
!&gt;                                    [++]   [xx]   [x0]   [xx]
!&gt;              A = U * SIGMA * V^*,  [++] = [xx] * [ox] * [xx]
!&gt;                                    [++]   [xx]
!&gt; where SIGMA is an N-by-N diagonal matrix, U is an M-by-N orthonormal
!&gt; matrix, and V is an N-by-N unitary matrix. The diagonal elements
!&gt; of SIGMA are the singular values of A. The columns of U and V are the
!&gt; left and the right singular vectors of A, respectively.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;  JOBA is CHARACTER*1
!&gt;  Specifies the level of accuracy in the computed SVD
!&gt;  = 'A' The requested accuracy corresponds to having the backward
!&gt;        error bounded by || delta A ||_F &lt;= f(m,n) * EPS * || A ||_F,
!&gt;        where EPS = SLAMCH('Epsilon'). This authorises CGESVDQ to
!&gt;        truncate the computed triangular factor in a rank revealing
!&gt;        QR factorization whenever the truncated part is below the
!&gt;        threshold of the order of EPS * ||A||_F. This is aggressive
!&gt;        truncation level.
!&gt;  = 'M' Similarly as with 'A', but the truncation is more gentle: it
!&gt;        is allowed only when there is a drop on the diagonal of the
!&gt;        triangular factor in the QR factorization. This is medium
!&gt;        truncation level.
!&gt;  = 'H' High accuracy requested. No numerical rank determination based
!&gt;        on the rank revealing QR factorization is attempted.
!&gt;  = 'E' Same as 'H', and in addition the condition number of column
!&gt;        scaled A is estimated and returned in  RWORK(1).
!&gt;        N^(-1/4)*RWORK(1) &lt;= ||pinv(A_scaled)||_2 &lt;= N^(1/4)*RWORK(1)
!&gt; </pre>
<p><i>JOBP</i></p>

<pre>!&gt;  JOBP is CHARACTER*1
!&gt;  = 'P' The rows of A are ordered in decreasing order with respect to
!&gt;        ||A(i,:)||_\infty. This enhances numerical accuracy at the cost
!&gt;        of extra data movement. Recommended for numerical robustness.
!&gt;  = 'N' No row pivoting.
!&gt; </pre>
<p><i>JOBR</i></p>

<pre>!&gt;          JOBR is CHARACTER*1
!&gt;          = 'T' After the initial pivoted QR factorization, CGESVD is applied to
!&gt;          the adjoint R**H of the computed triangular factor R. This involves
!&gt;          some extra data movement (matrix transpositions). Useful for
!&gt;          experiments, research and development.
!&gt;          = 'N' The triangular factor R is given as input to CGESVD. This may be
!&gt;          preferred as it involves less data movement.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'A' All M left singular vectors are computed and returned in the
!&gt;          matrix U. See the description of U.
!&gt;          = 'S' or 'U' N = min(M,N) left singular vectors are computed and returned
!&gt;          in the matrix U. See the description of U.
!&gt;          = 'R' Numerical rank NUMRANK is determined and only NUMRANK left singular
!&gt;          vectors are computed and returned in the matrix U.
!&gt;          = 'F' The N left singular vectors are returned in factored form as the
!&gt;          product of the Q factor from the initial QR factorization and the
!&gt;          N left singular vectors of (R**H , 0)**H. If row pivoting is used,
!&gt;          then the necessary information on the row pivoting is stored in
!&gt;          IWORK(N+1:N+M-1).
!&gt;          = 'N' The left singular vectors are not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'A', 'V' All N right singular vectors are computed and returned in
!&gt;          the matrix V.
!&gt;          = 'R' Numerical rank NUMRANK is determined and only NUMRANK right singular
!&gt;          vectors are computed and returned in the matrix V. This option is
!&gt;          allowed only if JOBU = 'R' or JOBU = 'N'; otherwise it is illegal.
!&gt;          = 'N' The right singular vectors are not computed.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.  M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array of dimensions LDA x N
!&gt;          On entry, the input matrix A.
!&gt;          On exit, if JOBU .NE. 'N' or JOBV .NE. 'N', the lower triangle of A contains
!&gt;          the Householder vectors as stored by CGEQP3. If JOBU = 'F', these Householder
!&gt;          vectors together with CWORK(1:N) can be used to restore the Q factors from
!&gt;          the initial pivoted QR factorization of A. See the description of U.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER.
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array of dimension N.
!&gt;          The singular values of A, ordered so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX array, dimension
!&gt;          LDU x M if JOBU = 'A'; see the description of LDU. In this case,
!&gt;          on exit, U contains the M left singular vectors.
!&gt;          LDU x N if JOBU = 'S', 'U', 'R' ; see the description of LDU. In this
!&gt;          case, U contains the leading N or the leading NUMRANK left singular vectors.
!&gt;          LDU x N if JOBU = 'F' ; see the description of LDU. In this case U
!&gt;          contains N x N unitary matrix that can be used to form the left
!&gt;          singular vectors.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER.
!&gt;          The leading dimension of the array U.
!&gt;          If JOBU = 'A', 'S', 'U', 'R',  LDU &gt;= max(1,M).
!&gt;          If JOBU = 'F',                 LDU &gt;= max(1,N).
!&gt;          Otherwise,                     LDU &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension
!&gt;          LDV x N if JOBV = 'A', 'V', 'R' or if JOBA = 'E' .
!&gt;          If JOBV = 'A', or 'V',  V contains the N-by-N unitary matrix  V**H;
!&gt;          If JOBV = 'R', V contains the first NUMRANK rows of V**H (the right
!&gt;          singular vectors, stored rowwise, of the NUMRANK largest singular values).
!&gt;          If JOBV = 'N' and JOBA = 'E', V is used as a workspace.
!&gt;          If JOBV = 'N', and JOBA.NE.'E', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If JOBV = 'A', 'V', 'R',  or JOBA = 'E', LDV &gt;= max(1,N).
!&gt;          Otherwise,                               LDV &gt;= 1.
!&gt; </pre>
<p><i>NUMRANK</i></p>

<pre>!&gt;          NUMRANK is INTEGER
!&gt;          NUMRANK is the numerical rank first determined after the rank
!&gt;          revealing QR factorization, following the strategy specified by the
!&gt;          value of JOBA. If JOBV = 'R' and JOBU = 'R', only NUMRANK
!&gt;          leading singular values and vectors are then requested in the call
!&gt;          of CGESVD. The final value of NUMRANK might be further reduced if
!&gt;          some singular values are computed as zeros.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (max(1, LIWORK)).
!&gt;          On exit, IWORK(1:N) contains column pivoting permutation of the
!&gt;          rank revealing QR factorization.
!&gt;          If JOBP = 'P', IWORK(N+1:N+M-1) contains the indices of the sequence
!&gt;          of row swaps used in row pivoting. These can be used to restore the
!&gt;          left singular vectors in the case JOBU = 'F'.
!&gt;
!&gt;          If LIWORK, LCWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          IWORK(1) returns the minimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          LIWORK &gt;= N + M - 1,  if JOBP = 'P';
!&gt;          LIWORK &gt;= N           if JOBP = 'N'.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the CWORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LCWORK is issued by XERBLA.
!&gt; </pre>
<p><i>CWORK</i></p>

<pre>!&gt;          CWORK is COMPLEX array, dimension (max(2, LCWORK)), used as a workspace.
!&gt;          On exit, if, on entry, LCWORK.NE.-1, CWORK(1:N) contains parameters
!&gt;          needed to recover the Q factor from the QR factorization computed by
!&gt;          CGEQP3.
!&gt;
!&gt;          If LIWORK, LCWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          CWORK(1) returns the optimal LCWORK, and
!&gt;          CWORK(2) returns the minimal LCWORK.
!&gt; </pre>
<p><i>LCWORK</i></p>

<pre>!&gt;          LCWORK is INTEGER
!&gt;          The dimension of the array CWORK. It is determined as follows:
!&gt;          Let  LWQP3 = N+1,  LWCON = 2*N, and let
!&gt;          LWUNQ = { MAX( N, 1 ),  if JOBU = 'R', 'S', or 'U'
!&gt;                  { MAX( M, 1 ),  if JOBU = 'A'
!&gt;          LWSVD = MAX( 3*N, 1 )
!&gt;          LWLQF = MAX( N/2, 1 ), LWSVD2 = MAX( 3*(N/2), 1 ), LWUNLQ = MAX( N, 1 ),
!&gt;          LWQRF = MAX( N/2, 1 ), LWUNQ2 = MAX( N, 1 )
!&gt;          Then the minimal value of LCWORK is:
!&gt;          = MAX( N + LWQP3, LWSVD )        if only the singular values are needed;
!&gt;          = MAX( N + LWQP3, LWCON, LWSVD ) if only the singular values are needed,
!&gt;                                   and a scaled condition estimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD, LWUNQ ) if the singular values and the left
!&gt;                                   singular vectors are requested;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD, LWUNQ ) if the singular values and the left
!&gt;                                   singular vectors are requested, and also
!&gt;                                   a scaled condition estimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD )        if the singular values and the right
!&gt;                                   singular vectors are requested;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD ) if the singular values and the right
!&gt;                                   singular vectors are requested, and also
!&gt;                                   a scaled condition etimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD, LWUNQ ) if the full SVD is requested with JOBV = 'R';
!&gt;                                   independent of JOBR;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD, LWUNQ ) if the full SVD is requested,
!&gt;                                   JOBV = 'R' and, also a scaled condition
!&gt;                                   estimate requested; independent of JOBR;
!&gt;          = MAX( N + MAX( LWQP3, LWSVD, LWUNQ ),
!&gt;         N + MAX( LWQP3, N/2+LWLQF, N/2+LWSVD2, N/2+LWUNLQ, LWUNQ) ) if the
!&gt;                         full SVD is requested with JOBV = 'A' or 'V', and
!&gt;                         JOBR ='N'
!&gt;          = MAX( N + MAX( LWQP3, LWCON, LWSVD, LWUNQ ),
!&gt;         N + MAX( LWQP3, LWCON, N/2+LWLQF, N/2+LWSVD2, N/2+LWUNLQ, LWUNQ ) )
!&gt;                         if the full SVD is requested with JOBV = 'A' or 'V', and
!&gt;                         JOBR ='N', and also a scaled condition number estimate
!&gt;                         requested.
!&gt;          = MAX( N + MAX( LWQP3, LWSVD, LWUNQ ),
!&gt;         N + MAX( LWQP3, N/2+LWQRF, N/2+LWSVD2, N/2+LWUNQ2, LWUNQ ) ) if the
!&gt;                         full SVD is requested with JOBV = 'A', 'V', and JOBR ='T'
!&gt;          = MAX( N + MAX( LWQP3, LWCON, LWSVD, LWUNQ ),
!&gt;         N + MAX( LWQP3, LWCON, N/2+LWQRF, N/2+LWSVD2, N/2+LWUNQ2, LWUNQ ) )
!&gt;                         if the full SVD is requested with JOBV = 'A', 'V' and
!&gt;                         JOBR ='T', and also a scaled condition number estimate
!&gt;                         requested.
!&gt;          Finally, LCWORK must be at least two: LCWORK = MAX( 2, LCWORK ).
!&gt;
!&gt;          If LCWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the CWORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LCWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (max(1, LRWORK)).
!&gt;          On exit,
!&gt;          1. If JOBA = 'E', RWORK(1) contains an estimate of the condition
!&gt;          number of column scaled A. If A = C * D where D is diagonal and C
!&gt;          has unit columns in the Euclidean norm, then, assuming full column rank,
!&gt;          N^(-1/4) * RWORK(1) &lt;= ||pinv(C)||_2 &lt;= N^(1/4) * RWORK(1).
!&gt;          Otherwise, RWORK(1) = -1.
!&gt;          2. RWORK(2) contains the number of singular values computed as
!&gt;          exact zeros in CGESVD applied to the upper triangular or trapezoidal
!&gt;          R (from the initial QR factorization). In case of early exit (no call to
!&gt;          CGESVD, such as in the case of zero matrix) RWORK(2) = -1.
!&gt;
!&gt;          If LIWORK, LCWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          RWORK(1) returns the minimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER.
!&gt;          The dimension of the array RWORK.
!&gt;          If JOBP ='P', then LRWORK &gt;= MAX(2, M, 5*N);
!&gt;          Otherwise, LRWORK &gt;= MAX(2, 5*N).
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the CWORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LCWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if CBDSQR did not converge, INFO specifies how many superdiagonals
!&gt;          of an intermediate bidiagonal form B (computed in CGESVD) did not
!&gt;          converge to zero.
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;   1. The data movement (matrix transpose) is coded using simple nested
!&gt;   DO-loops because BLAS and LAPACK do not provide corresponding subroutines.
!&gt;   Those DO-loops are easily identified in this source code - by the CONTINUE
!&gt;   statements labeled with 11**. In an optimized version of this code, the
!&gt;   nested DO loops should be replaced with calls to an optimized subroutine.
!&gt;   2. This code scales A by 1/SQRT(M) if the largest ABS(A(i,j)) could cause
!&gt;   column norm overflow. This is the minial precaution and it is left to the
!&gt;   SVD routine (CGESVD) to do its own preemptive scaling if potential over-
!&gt;   or underflows are detected. To avoid repeated scanning of the array A,
!&gt;   an optimal implementation would do all necessary scaling before calling
!&gt;   CGESVD and the scaling in CGESVD can be switched off.
!&gt;   3. Other comments related to code optimization are given in comments in the
!&gt;   code, enclosed in [[double brackets]].
!&gt; </pre> <p><b>Bugs, examples and comments</b></p> 

<pre>!&gt;  Please report all bugs and send interesting examples and/or comments to
!&gt;  drmac@math.hr. Thank you.
!&gt; </pre> <p><b>References</b></p> 

<pre>!&gt;  [1] Zlatko Drmac, Algorithm 977: A QR-Preconditioned QR SVD Method for
!&gt;      Computing the SVD with High Accuracy. ACM Trans. Math. Softw.
!&gt;      44(1): 11:1-11:30 (2017)
!&gt;
!&gt;  SIGMA library, xGESVDQ section updated February 2016.
!&gt;  Developed and coded by Zlatko Drmac, Department of Mathematics
!&gt;  University of Zagreb, Croatia, drmac@math.hr
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt; Developed and coded by Zlatko Drmac, Department of Mathematics
!&gt;  University of Zagreb, Croatia, drmac@math.hr
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgesvdq (character joba, character jobp, character jobr, character jobu, character jobv, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldv, * ) v, integer ldv, integer numrank, integer, dimension( * ) iwork, integer liwork, double precision, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer lrwork, integer info)</h3>
<p><b> DGESVDQ computes the singular value decomposition (SVD) with a QR-Preconditioned QR SVD Method for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGESVDQ computes the singular value decomposition (SVD) of a real
!&gt; M-by-N matrix A, where M &gt;= N. The SVD of A is written as
!&gt;                                    [++]   [xx]   [x0]   [xx]
!&gt;              A = U * SIGMA * V^*,  [++] = [xx] * [ox] * [xx]
!&gt;                                    [++]   [xx]
!&gt; where SIGMA is an N-by-N diagonal matrix, U is an M-by-N orthonormal
!&gt; matrix, and V is an N-by-N orthogonal matrix. The diagonal elements
!&gt; of SIGMA are the singular values of A. The columns of U and V are the
!&gt; left and the right singular vectors of A, respectively.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;  JOBA is CHARACTER*1
!&gt;  Specifies the level of accuracy in the computed SVD
!&gt;  = 'A' The requested accuracy corresponds to having the backward
!&gt;        error bounded by || delta A ||_F &lt;= f(m,n) * EPS * || A ||_F,
!&gt;        where EPS = DLAMCH('Epsilon'). This authorises DGESVDQ to
!&gt;        truncate the computed triangular factor in a rank revealing
!&gt;        QR factorization whenever the truncated part is below the
!&gt;        threshold of the order of EPS * ||A||_F. This is aggressive
!&gt;        truncation level.
!&gt;  = 'M' Similarly as with 'A', but the truncation is more gentle: it
!&gt;        is allowed only when there is a drop on the diagonal of the
!&gt;        triangular factor in the QR factorization. This is medium
!&gt;        truncation level.
!&gt;  = 'H' High accuracy requested. No numerical rank determination based
!&gt;        on the rank revealing QR factorization is attempted.
!&gt;  = 'E' Same as 'H', and in addition the condition number of column
!&gt;        scaled A is estimated and returned in  RWORK(1).
!&gt;        N^(-1/4)*RWORK(1) &lt;= ||pinv(A_scaled)||_2 &lt;= N^(1/4)*RWORK(1)
!&gt; </pre>
<p><i>JOBP</i></p>

<pre>!&gt;  JOBP is CHARACTER*1
!&gt;  = 'P' The rows of A are ordered in decreasing order with respect to
!&gt;        ||A(i,:)||_\infty. This enhances numerical accuracy at the cost
!&gt;        of extra data movement. Recommended for numerical robustness.
!&gt;  = 'N' No row pivoting.
!&gt; </pre>
<p><i>JOBR</i></p>

<pre>!&gt;          JOBR is CHARACTER*1
!&gt;          = 'T' After the initial pivoted QR factorization, DGESVD is applied to
!&gt;          the transposed R**T of the computed triangular factor R. This involves
!&gt;          some extra data movement (matrix transpositions). Useful for
!&gt;          experiments, research and development.
!&gt;          = 'N' The triangular factor R is given as input to DGESVD. This may be
!&gt;          preferred as it involves less data movement.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'A' All M left singular vectors are computed and returned in the
!&gt;          matrix U. See the description of U.
!&gt;          = 'S' or 'U' N = min(M,N) left singular vectors are computed and returned
!&gt;          in the matrix U. See the description of U.
!&gt;          = 'R' Numerical rank NUMRANK is determined and only NUMRANK left singular
!&gt;          vectors are computed and returned in the matrix U.
!&gt;          = 'F' The N left singular vectors are returned in factored form as the
!&gt;          product of the Q factor from the initial QR factorization and the
!&gt;          N left singular vectors of (R**T , 0)**T. If row pivoting is used,
!&gt;          then the necessary information on the row pivoting is stored in
!&gt;          IWORK(N+1:N+M-1).
!&gt;          = 'N' The left singular vectors are not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'A', 'V' All N right singular vectors are computed and returned in
!&gt;          the matrix V.
!&gt;          = 'R' Numerical rank NUMRANK is determined and only NUMRANK right singular
!&gt;          vectors are computed and returned in the matrix V. This option is
!&gt;          allowed only if JOBU = 'R' or JOBU = 'N'; otherwise it is illegal.
!&gt;          = 'N' The right singular vectors are not computed.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.  M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array of dimensions LDA x N
!&gt;          On entry, the input matrix A.
!&gt;          On exit, if JOBU .NE. 'N' or JOBV .NE. 'N', the lower triangle of A contains
!&gt;          the Householder vectors as stored by DGEQP3. If JOBU = 'F', these Householder
!&gt;          vectors together with WORK(1:N) can be used to restore the Q factors from
!&gt;          the initial pivoted QR factorization of A. See the description of U.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER.
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array of dimension N.
!&gt;          The singular values of A, ordered so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension
!&gt;          LDU x M if JOBU = 'A'; see the description of LDU. In this case,
!&gt;          on exit, U contains the M left singular vectors.
!&gt;          LDU x N if JOBU = 'S', 'U', 'R' ; see the description of LDU. In this
!&gt;          case, U contains the leading N or the leading NUMRANK left singular vectors.
!&gt;          LDU x N if JOBU = 'F' ; see the description of LDU. In this case U
!&gt;          contains N x N orthogonal matrix that can be used to form the left
!&gt;          singular vectors.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER.
!&gt;          The leading dimension of the array U.
!&gt;          If JOBU = 'A', 'S', 'U', 'R',  LDU &gt;= max(1,M).
!&gt;          If JOBU = 'F',                 LDU &gt;= max(1,N).
!&gt;          Otherwise,                     LDU &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension
!&gt;          LDV x N if JOBV = 'A', 'V', 'R' or if JOBA = 'E' .
!&gt;          If JOBV = 'A', or 'V',  V contains the N-by-N orthogonal matrix  V**T;
!&gt;          If JOBV = 'R', V contains the first NUMRANK rows of V**T (the right
!&gt;          singular vectors, stored rowwise, of the NUMRANK largest singular values).
!&gt;          If JOBV = 'N' and JOBA = 'E', V is used as a workspace.
!&gt;          If JOBV = 'N', and JOBA.NE.'E', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If JOBV = 'A', 'V', 'R',  or JOBA = 'E', LDV &gt;= max(1,N).
!&gt;          Otherwise,                               LDV &gt;= 1.
!&gt; </pre>
<p><i>NUMRANK</i></p>

<pre>!&gt;          NUMRANK is INTEGER
!&gt;          NUMRANK is the numerical rank first determined after the rank
!&gt;          revealing QR factorization, following the strategy specified by the
!&gt;          value of JOBA. If JOBV = 'R' and JOBU = 'R', only NUMRANK
!&gt;          leading singular values and vectors are then requested in the call
!&gt;          of DGESVD. The final value of NUMRANK might be further reduced if
!&gt;          some singular values are computed as zeros.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (max(1, LIWORK)).
!&gt;          On exit, IWORK(1:N) contains column pivoting permutation of the
!&gt;          rank revealing QR factorization.
!&gt;          If JOBP = 'P', IWORK(N+1:N+M-1) contains the indices of the sequence
!&gt;          of row swaps used in row pivoting. These can be used to restore the
!&gt;          left singular vectors in the case JOBU = 'F'.
!&gt;
!&gt;          If LIWORK, LWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          IWORK(1) returns the minimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          LIWORK &gt;= N + M - 1,     if JOBP = 'P' and JOBA .NE. 'E';
!&gt;          LIWORK &gt;= N              if JOBP = 'N' and JOBA .NE. 'E';
!&gt;          LIWORK &gt;= N + M - 1 + N, if JOBP = 'P' and JOBA = 'E';
!&gt;          LIWORK &gt;= N + N          if JOBP = 'N' and JOBA = 'E'.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the WORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (max(2, LWORK)), used as a workspace.
!&gt;          On exit, if, on entry, LWORK.NE.-1, WORK(1:N) contains parameters
!&gt;          needed to recover the Q factor from the QR factorization computed by
!&gt;          DGEQP3.
!&gt;
!&gt;          If LIWORK, LWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          WORK(1) returns the optimal LWORK, and
!&gt;          WORK(2) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. It is determined as follows:
!&gt;          Let  LWQP3 = 3*N+1,  LWCON = 3*N, and let
!&gt;          LWORQ = { MAX( N, 1 ),  if JOBU = 'R', 'S', or 'U'
!&gt;                  { MAX( M, 1 ),  if JOBU = 'A'
!&gt;          LWSVD = MAX( 5*N, 1 )
!&gt;          LWLQF = MAX( N/2, 1 ), LWSVD2 = MAX( 5*(N/2), 1 ), LWORLQ = MAX( N, 1 ),
!&gt;          LWQRF = MAX( N/2, 1 ), LWORQ2 = MAX( N, 1 )
!&gt;          Then the minimal value of LWORK is:
!&gt;          = MAX( N + LWQP3, LWSVD )        if only the singular values are needed;
!&gt;          = MAX( N + LWQP3, LWCON, LWSVD ) if only the singular values are needed,
!&gt;                                   and a scaled condition estimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD, LWORQ ) if the singular values and the left
!&gt;                                   singular vectors are requested;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD, LWORQ ) if the singular values and the left
!&gt;                                   singular vectors are requested, and also
!&gt;                                   a scaled condition estimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD )        if the singular values and the right
!&gt;                                   singular vectors are requested;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD ) if the singular values and the right
!&gt;                                   singular vectors are requested, and also
!&gt;                                   a scaled condition etimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD, LWORQ ) if the full SVD is requested with JOBV = 'R';
!&gt;                                   independent of JOBR;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD, LWORQ ) if the full SVD is requested,
!&gt;                                   JOBV = 'R' and, also a scaled condition
!&gt;                                   estimate requested; independent of JOBR;
!&gt;          = MAX( N + MAX( LWQP3, LWSVD, LWORQ ),
!&gt;         N + MAX( LWQP3, N/2+LWLQF, N/2+LWSVD2, N/2+LWORLQ, LWORQ) ) if the
!&gt;                         full SVD is requested with JOBV = 'A' or 'V', and
!&gt;                         JOBR ='N'
!&gt;          = MAX( N + MAX( LWQP3, LWCON, LWSVD, LWORQ ),
!&gt;         N + MAX( LWQP3, LWCON, N/2+LWLQF, N/2+LWSVD2, N/2+LWORLQ, LWORQ ) )
!&gt;                         if the full SVD is requested with JOBV = 'A' or 'V', and
!&gt;                         JOBR ='N', and also a scaled condition number estimate
!&gt;                         requested.
!&gt;          = MAX( N + MAX( LWQP3, LWSVD, LWORQ ),
!&gt;         N + MAX( LWQP3, N/2+LWQRF, N/2+LWSVD2, N/2+LWORQ2, LWORQ ) ) if the
!&gt;                         full SVD is requested with JOBV = 'A', 'V', and JOBR ='T'
!&gt;          = MAX( N + MAX( LWQP3, LWCON, LWSVD, LWORQ ),
!&gt;         N + MAX( LWQP3, LWCON, N/2+LWQRF, N/2+LWSVD2, N/2+LWORQ2, LWORQ ) )
!&gt;                         if the full SVD is requested with JOBV = 'A' or 'V', and
!&gt;                         JOBR ='T', and also a scaled condition number estimate
!&gt;                         requested.
!&gt;          Finally, LWORK must be at least two: LWORK = MAX( 2, LWORK ).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the WORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (max(1, LRWORK)).
!&gt;          On exit,
!&gt;          1. If JOBA = 'E', RWORK(1) contains an estimate of the condition
!&gt;          number of column scaled A. If A = C * D where D is diagonal and C
!&gt;          has unit columns in the Euclidean norm, then, assuming full column rank,
!&gt;          N^(-1/4) * RWORK(1) &lt;= ||pinv(C)||_2 &lt;= N^(1/4) * RWORK(1).
!&gt;          Otherwise, RWORK(1) = -1.
!&gt;          2. RWORK(2) contains the number of singular values computed as
!&gt;          exact zeros in DGESVD applied to the upper triangular or trapezoidal
!&gt;          R (from the initial QR factorization). In case of early exit (no call to
!&gt;          DGESVD, such as in the case of zero matrix) RWORK(2) = -1.
!&gt;
!&gt;          If LIWORK, LWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          RWORK(1) returns the minimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER.
!&gt;          The dimension of the array RWORK.
!&gt;          If JOBP ='P', then LRWORK &gt;= MAX(2, M).
!&gt;          Otherwise, LRWORK &gt;= 2
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the WORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if DBDSQR did not converge, INFO specifies how many superdiagonals
!&gt;          of an intermediate bidiagonal form B (computed in DGESVD) did not
!&gt;          converge to zero.
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;   1. The data movement (matrix transpose) is coded using simple nested
!&gt;   DO-loops because BLAS and LAPACK do not provide corresponding subroutines.
!&gt;   Those DO-loops are easily identified in this source code - by the CONTINUE
!&gt;   statements labeled with 11**. In an optimized version of this code, the
!&gt;   nested DO loops should be replaced with calls to an optimized subroutine.
!&gt;   2. This code scales A by 1/SQRT(M) if the largest ABS(A(i,j)) could cause
!&gt;   column norm overflow. This is the minial precaution and it is left to the
!&gt;   SVD routine (CGESVD) to do its own preemptive scaling if potential over-
!&gt;   or underflows are detected. To avoid repeated scanning of the array A,
!&gt;   an optimal implementation would do all necessary scaling before calling
!&gt;   CGESVD and the scaling in CGESVD can be switched off.
!&gt;   3. Other comments related to code optimization are given in comments in the
!&gt;   code, enclosed in [[double brackets]].
!&gt; </pre> <p><b>Bugs, examples and comments</b></p> 

<pre>!&gt;  Please report all bugs and send interesting examples and/or comments to
!&gt;  drmac@math.hr. Thank you.
!&gt; </pre> <p><b>References</b></p> 

<pre>!&gt;  [1] Zlatko Drmac, Algorithm 977: A QR-Preconditioned QR SVD Method for
!&gt;      Computing the SVD with High Accuracy. ACM Trans. Math. Softw.
!&gt;      44(1): 11:1-11:30 (2017)
!&gt;
!&gt;  SIGMA library, xGESVDQ section updated February 2016.
!&gt;  Developed and coded by Zlatko Drmac, Department of Mathematics
!&gt;  University of Zagreb, Croatia, drmac@math.hr
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt; Developed and coded by Zlatko Drmac, Department of Mathematics
!&gt;  University of Zagreb, Croatia, drmac@math.hr
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgesvdq (character joba, character jobp, character jobr, character jobu, character jobv, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldv, * ) v, integer ldv, integer numrank, integer, dimension( * ) iwork, integer liwork, real, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer lrwork, integer info)</h3>
<p><b> SGESVDQ computes the singular value decomposition (SVD) with a QR-Preconditioned QR SVD Method for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGESVDQ computes the singular value decomposition (SVD) of a real
!&gt; M-by-N matrix A, where M &gt;= N. The SVD of A is written as
!&gt;                                    [++]   [xx]   [x0]   [xx]
!&gt;              A = U * SIGMA * V^*,  [++] = [xx] * [ox] * [xx]
!&gt;                                    [++]   [xx]
!&gt; where SIGMA is an N-by-N diagonal matrix, U is an M-by-N orthonormal
!&gt; matrix, and V is an N-by-N orthogonal matrix. The diagonal elements
!&gt; of SIGMA are the singular values of A. The columns of U and V are the
!&gt; left and the right singular vectors of A, respectively.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;  JOBA is CHARACTER*1
!&gt;  Specifies the level of accuracy in the computed SVD
!&gt;  = 'A' The requested accuracy corresponds to having the backward
!&gt;        error bounded by || delta A ||_F &lt;= f(m,n) * EPS * || A ||_F,
!&gt;        where EPS = SLAMCH('Epsilon'). This authorises CGESVDQ to
!&gt;        truncate the computed triangular factor in a rank revealing
!&gt;        QR factorization whenever the truncated part is below the
!&gt;        threshold of the order of EPS * ||A||_F. This is aggressive
!&gt;        truncation level.
!&gt;  = 'M' Similarly as with 'A', but the truncation is more gentle: it
!&gt;        is allowed only when there is a drop on the diagonal of the
!&gt;        triangular factor in the QR factorization. This is medium
!&gt;        truncation level.
!&gt;  = 'H' High accuracy requested. No numerical rank determination based
!&gt;        on the rank revealing QR factorization is attempted.
!&gt;  = 'E' Same as 'H', and in addition the condition number of column
!&gt;        scaled A is estimated and returned in  RWORK(1).
!&gt;        N^(-1/4)*RWORK(1) &lt;= ||pinv(A_scaled)||_2 &lt;= N^(1/4)*RWORK(1)
!&gt; </pre>
<p><i>JOBP</i></p>

<pre>!&gt;  JOBP is CHARACTER*1
!&gt;  = 'P' The rows of A are ordered in decreasing order with respect to
!&gt;        ||A(i,:)||_\infty. This enhances numerical accuracy at the cost
!&gt;        of extra data movement. Recommended for numerical robustness.
!&gt;  = 'N' No row pivoting.
!&gt; </pre>
<p><i>JOBR</i></p>

<pre>!&gt;          JOBR is CHARACTER*1
!&gt;          = 'T' After the initial pivoted QR factorization, SGESVD is applied to
!&gt;          the transposed R**T of the computed triangular factor R. This involves
!&gt;          some extra data movement (matrix transpositions). Useful for
!&gt;          experiments, research and development.
!&gt;          = 'N' The triangular factor R is given as input to SGESVD. This may be
!&gt;          preferred as it involves less data movement.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'A' All M left singular vectors are computed and returned in the
!&gt;          matrix U. See the description of U.
!&gt;          = 'S' or 'U' N = min(M,N) left singular vectors are computed and returned
!&gt;          in the matrix U. See the description of U.
!&gt;          = 'R' Numerical rank NUMRANK is determined and only NUMRANK left singular
!&gt;          vectors are computed and returned in the matrix U.
!&gt;          = 'F' The N left singular vectors are returned in factored form as the
!&gt;          product of the Q factor from the initial QR factorization and the
!&gt;          N left singular vectors of (R**T , 0)**T. If row pivoting is used,
!&gt;          then the necessary information on the row pivoting is stored in
!&gt;          IWORK(N+1:N+M-1).
!&gt;          = 'N' The left singular vectors are not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'A', 'V' All N right singular vectors are computed and returned in
!&gt;          the matrix V.
!&gt;          = 'R' Numerical rank NUMRANK is determined and only NUMRANK right singular
!&gt;          vectors are computed and returned in the matrix V. This option is
!&gt;          allowed only if JOBU = 'R' or JOBU = 'N'; otherwise it is illegal.
!&gt;          = 'N' The right singular vectors are not computed.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.  M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array of dimensions LDA x N
!&gt;          On entry, the input matrix A.
!&gt;          On exit, if JOBU .NE. 'N' or JOBV .NE. 'N', the lower triangle of A contains
!&gt;          the Householder vectors as stored by SGEQP3. If JOBU = 'F', these Householder
!&gt;          vectors together with WORK(1:N) can be used to restore the Q factors from
!&gt;          the initial pivoted QR factorization of A. See the description of U.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER.
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array of dimension N.
!&gt;          The singular values of A, ordered so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension
!&gt;          LDU x M if JOBU = 'A'; see the description of LDU. In this case,
!&gt;          on exit, U contains the M left singular vectors.
!&gt;          LDU x N if JOBU = 'S', 'U', 'R' ; see the description of LDU. In this
!&gt;          case, U contains the leading N or the leading NUMRANK left singular vectors.
!&gt;          LDU x N if JOBU = 'F' ; see the description of LDU. In this case U
!&gt;          contains N x N orthogonal matrix that can be used to form the left
!&gt;          singular vectors.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER.
!&gt;          The leading dimension of the array U.
!&gt;          If JOBU = 'A', 'S', 'U', 'R',  LDU &gt;= max(1,M).
!&gt;          If JOBU = 'F',                 LDU &gt;= max(1,N).
!&gt;          Otherwise,                     LDU &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension
!&gt;          LDV x N if JOBV = 'A', 'V', 'R' or if JOBA = 'E' .
!&gt;          If JOBV = 'A', or 'V',  V contains the N-by-N orthogonal matrix  V**T;
!&gt;          If JOBV = 'R', V contains the first NUMRANK rows of V**T (the right
!&gt;          singular vectors, stored rowwise, of the NUMRANK largest singular values).
!&gt;          If JOBV = 'N' and JOBA = 'E', V is used as a workspace.
!&gt;          If JOBV = 'N', and JOBA.NE.'E', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If JOBV = 'A', 'V', 'R',  or JOBA = 'E', LDV &gt;= max(1,N).
!&gt;          Otherwise,                               LDV &gt;= 1.
!&gt; </pre>
<p><i>NUMRANK</i></p>

<pre>!&gt;          NUMRANK is INTEGER
!&gt;          NUMRANK is the numerical rank first determined after the rank
!&gt;          revealing QR factorization, following the strategy specified by the
!&gt;          value of JOBA. If JOBV = 'R' and JOBU = 'R', only NUMRANK
!&gt;          leading singular values and vectors are then requested in the call
!&gt;          of SGESVD. The final value of NUMRANK might be further reduced if
!&gt;          some singular values are computed as zeros.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (max(1, LIWORK)).
!&gt;          On exit, IWORK(1:N) contains column pivoting permutation of the
!&gt;          rank revealing QR factorization.
!&gt;          If JOBP = 'P', IWORK(N+1:N+M-1) contains the indices of the sequence
!&gt;          of row swaps used in row pivoting. These can be used to restore the
!&gt;          left singular vectors in the case JOBU = 'F'.
!&gt;
!&gt;          If LIWORK, LWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          IWORK(1) returns the minimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          LIWORK &gt;= N + M - 1,     if JOBP = 'P' and JOBA .NE. 'E';
!&gt;          LIWORK &gt;= N              if JOBP = 'N' and JOBA .NE. 'E';
!&gt;          LIWORK &gt;= N + M - 1 + N, if JOBP = 'P' and JOBA = 'E';
!&gt;          LIWORK &gt;= N + N          if JOBP = 'N' and JOBA = 'E'.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the WORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (max(2, LWORK)), used as a workspace.
!&gt;          On exit, if, on entry, LWORK.NE.-1, WORK(1:N) contains parameters
!&gt;          needed to recover the Q factor from the QR factorization computed by
!&gt;          SGEQP3.
!&gt;
!&gt;          If LIWORK, LWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          WORK(1) returns the optimal LWORK, and
!&gt;          WORK(2) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. It is determined as follows:
!&gt;          Let  LWQP3 = 3*N+1,  LWCON = 3*N, and let
!&gt;          LWORQ = { MAX( N, 1 ),  if JOBU = 'R', 'S', or 'U'
!&gt;                  { MAX( M, 1 ),  if JOBU = 'A'
!&gt;          LWSVD = MAX( 5*N, 1 )
!&gt;          LWLQF = MAX( N/2, 1 ), LWSVD2 = MAX( 5*(N/2), 1 ), LWORLQ = MAX( N, 1 ),
!&gt;          LWQRF = MAX( N/2, 1 ), LWORQ2 = MAX( N, 1 )
!&gt;          Then the minimal value of LWORK is:
!&gt;          = MAX( N + LWQP3, LWSVD )        if only the singular values are needed;
!&gt;          = MAX( N + LWQP3, LWCON, LWSVD ) if only the singular values are needed,
!&gt;                                   and a scaled condition estimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD, LWORQ ) if the singular values and the left
!&gt;                                   singular vectors are requested;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD, LWORQ ) if the singular values and the left
!&gt;                                   singular vectors are requested, and also
!&gt;                                   a scaled condition estimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD )        if the singular values and the right
!&gt;                                   singular vectors are requested;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD ) if the singular values and the right
!&gt;                                   singular vectors are requested, and also
!&gt;                                   a scaled condition etimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD, LWORQ ) if the full SVD is requested with JOBV = 'R';
!&gt;                                   independent of JOBR;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD, LWORQ ) if the full SVD is requested,
!&gt;                                   JOBV = 'R' and, also a scaled condition
!&gt;                                   estimate requested; independent of JOBR;
!&gt;          = MAX( N + MAX( LWQP3, LWSVD, LWORQ ),
!&gt;         N + MAX( LWQP3, N/2+LWLQF, N/2+LWSVD2, N/2+LWORLQ, LWORQ) ) if the
!&gt;                         full SVD is requested with JOBV = 'A' or 'V', and
!&gt;                         JOBR ='N'
!&gt;          = MAX( N + MAX( LWQP3, LWCON, LWSVD, LWORQ ),
!&gt;         N + MAX( LWQP3, LWCON, N/2+LWLQF, N/2+LWSVD2, N/2+LWORLQ, LWORQ ) )
!&gt;                         if the full SVD is requested with JOBV = 'A' or 'V', and
!&gt;                         JOBR ='N', and also a scaled condition number estimate
!&gt;                         requested.
!&gt;          = MAX( N + MAX( LWQP3, LWSVD, LWORQ ),
!&gt;         N + MAX( LWQP3, N/2+LWQRF, N/2+LWSVD2, N/2+LWORQ2, LWORQ ) ) if the
!&gt;                         full SVD is requested with JOBV = 'A', 'V', and JOBR ='T'
!&gt;          = MAX( N + MAX( LWQP3, LWCON, LWSVD, LWORQ ),
!&gt;         N + MAX( LWQP3, LWCON, N/2+LWQRF, N/2+LWSVD2, N/2+LWORQ2, LWORQ ) )
!&gt;                         if the full SVD is requested with JOBV = 'A' or 'V', and
!&gt;                         JOBR ='T', and also a scaled condition number estimate
!&gt;                         requested.
!&gt;          Finally, LWORK must be at least two: LWORK = MAX( 2, LWORK ).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the WORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (max(1, LRWORK)).
!&gt;          On exit,
!&gt;          1. If JOBA = 'E', RWORK(1) contains an estimate of the condition
!&gt;          number of column scaled A. If A = C * D where D is diagonal and C
!&gt;          has unit columns in the Euclidean norm, then, assuming full column rank,
!&gt;          N^(-1/4) * RWORK(1) &lt;= ||pinv(C)||_2 &lt;= N^(1/4) * RWORK(1).
!&gt;          Otherwise, RWORK(1) = -1.
!&gt;          2. RWORK(2) contains the number of singular values computed as
!&gt;          exact zeros in SGESVD applied to the upper triangular or trapezoidal
!&gt;          R (from the initial QR factorization). In case of early exit (no call to
!&gt;          SGESVD, such as in the case of zero matrix) RWORK(2) = -1.
!&gt;
!&gt;          If LIWORK, LWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          RWORK(1) returns the minimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER.
!&gt;          The dimension of the array RWORK.
!&gt;          If JOBP ='P', then LRWORK &gt;= MAX(2, M).
!&gt;          Otherwise, LRWORK &gt;= 2
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the WORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if SBDSQR did not converge, INFO specifies how many superdiagonals
!&gt;          of an intermediate bidiagonal form B (computed in SGESVD) did not
!&gt;          converge to zero.
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;   1. The data movement (matrix transpose) is coded using simple nested
!&gt;   DO-loops because BLAS and LAPACK do not provide corresponding subroutines.
!&gt;   Those DO-loops are easily identified in this source code - by the CONTINUE
!&gt;   statements labeled with 11**. In an optimized version of this code, the
!&gt;   nested DO loops should be replaced with calls to an optimized subroutine.
!&gt;   2. This code scales A by 1/SQRT(M) if the largest ABS(A(i,j)) could cause
!&gt;   column norm overflow. This is the minial precaution and it is left to the
!&gt;   SVD routine (CGESVD) to do its own preemptive scaling if potential over-
!&gt;   or underflows are detected. To avoid repeated scanning of the array A,
!&gt;   an optimal implementation would do all necessary scaling before calling
!&gt;   CGESVD and the scaling in CGESVD can be switched off.
!&gt;   3. Other comments related to code optimization are given in comments in the
!&gt;   code, enclosed in [[double brackets]].
!&gt; </pre> <p><b>Bugs, examples and comments</b></p> 

<pre>!&gt;  Please report all bugs and send interesting examples and/or comments to
!&gt;  drmac@math.hr. Thank you.
!&gt; </pre> <p><b>References</b></p> 

<pre>!&gt;  [1] Zlatko Drmac, Algorithm 977: A QR-Preconditioned QR SVD Method for
!&gt;      Computing the SVD with High Accuracy. ACM Trans. Math. Softw.
!&gt;      44(1): 11:1-11:30 (2017)
!&gt;
!&gt;  SIGMA library, xGESVDQ section updated February 2016.
!&gt;  Developed and coded by Zlatko Drmac, Department of Mathematics
!&gt;  University of Zagreb, Croatia, drmac@math.hr
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt; Developed and coded by Zlatko Drmac, Department of Mathematics
!&gt;  University of Zagreb, Croatia, drmac@math.hr
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgesvdq (character joba, character jobp, character jobr, character jobu, character jobv, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, complex*16, dimension( ldu, * ) u, integer ldu, complex*16, dimension( ldv, * ) v, integer ldv, integer numrank, integer, dimension( * ) iwork, integer liwork, complex*16, dimension( * ) cwork, integer lcwork, double precision, dimension( * ) rwork, integer lrwork, integer info)</h3>
<p><b> ZGESVDQ computes the singular value decomposition (SVD) with a QR-Preconditioned QR SVD Method for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZCGESVDQ computes the singular value decomposition (SVD) of a complex
!&gt; M-by-N matrix A, where M &gt;= N. The SVD of A is written as
!&gt;                                    [++]   [xx]   [x0]   [xx]
!&gt;              A = U * SIGMA * V^*,  [++] = [xx] * [ox] * [xx]
!&gt;                                    [++]   [xx]
!&gt; where SIGMA is an N-by-N diagonal matrix, U is an M-by-N orthonormal
!&gt; matrix, and V is an N-by-N unitary matrix. The diagonal elements
!&gt; of SIGMA are the singular values of A. The columns of U and V are the
!&gt; left and the right singular vectors of A, respectively.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;  JOBA is CHARACTER*1
!&gt;  Specifies the level of accuracy in the computed SVD
!&gt;  = 'A' The requested accuracy corresponds to having the backward
!&gt;        error bounded by || delta A ||_F &lt;= f(m,n) * EPS * || A ||_F,
!&gt;        where EPS = DLAMCH('Epsilon'). This authorises ZGESVDQ to
!&gt;        truncate the computed triangular factor in a rank revealing
!&gt;        QR factorization whenever the truncated part is below the
!&gt;        threshold of the order of EPS * ||A||_F. This is aggressive
!&gt;        truncation level.
!&gt;  = 'M' Similarly as with 'A', but the truncation is more gentle: it
!&gt;        is allowed only when there is a drop on the diagonal of the
!&gt;        triangular factor in the QR factorization. This is medium
!&gt;        truncation level.
!&gt;  = 'H' High accuracy requested. No numerical rank determination based
!&gt;        on the rank revealing QR factorization is attempted.
!&gt;  = 'E' Same as 'H', and in addition the condition number of column
!&gt;        scaled A is estimated and returned in  RWORK(1).
!&gt;        N^(-1/4)*RWORK(1) &lt;= ||pinv(A_scaled)||_2 &lt;= N^(1/4)*RWORK(1)
!&gt; </pre>
<p><i>JOBP</i></p>

<pre>!&gt;  JOBP is CHARACTER*1
!&gt;  = 'P' The rows of A are ordered in decreasing order with respect to
!&gt;        ||A(i,:)||_\infty. This enhances numerical accuracy at the cost
!&gt;        of extra data movement. Recommended for numerical robustness.
!&gt;  = 'N' No row pivoting.
!&gt; </pre>
<p><i>JOBR</i></p>

<pre>!&gt;          JOBR is CHARACTER*1
!&gt;          = 'T' After the initial pivoted QR factorization, ZGESVD is applied to
!&gt;          the adjoint R**H of the computed triangular factor R. This involves
!&gt;          some extra data movement (matrix transpositions). Useful for
!&gt;          experiments, research and development.
!&gt;          = 'N' The triangular factor R is given as input to CGESVD. This may be
!&gt;          preferred as it involves less data movement.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'A' All M left singular vectors are computed and returned in the
!&gt;          matrix U. See the description of U.
!&gt;          = 'S' or 'U' N = min(M,N) left singular vectors are computed and returned
!&gt;          in the matrix U. See the description of U.
!&gt;          = 'R' Numerical rank NUMRANK is determined and only NUMRANK left singular
!&gt;          vectors are computed and returned in the matrix U.
!&gt;          = 'F' The N left singular vectors are returned in factored form as the
!&gt;          product of the Q factor from the initial QR factorization and the
!&gt;          N left singular vectors of (R**H , 0)**H. If row pivoting is used,
!&gt;          then the necessary information on the row pivoting is stored in
!&gt;          IWORK(N+1:N+M-1).
!&gt;          = 'N' The left singular vectors are not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'A', 'V' All N right singular vectors are computed and returned in
!&gt;          the matrix V.
!&gt;          = 'R' Numerical rank NUMRANK is determined and only NUMRANK right singular
!&gt;          vectors are computed and returned in the matrix V. This option is
!&gt;          allowed only if JOBU = 'R' or JOBU = 'N'; otherwise it is illegal.
!&gt;          = 'N' The right singular vectors are not computed.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.  M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array of dimensions LDA x N
!&gt;          On entry, the input matrix A.
!&gt;          On exit, if JOBU .NE. 'N' or JOBV .NE. 'N', the lower triangle of A contains
!&gt;          the Householder vectors as stored by ZGEQP3. If JOBU = 'F', these Householder
!&gt;          vectors together with CWORK(1:N) can be used to restore the Q factors from
!&gt;          the initial pivoted QR factorization of A. See the description of U.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER.
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array of dimension N.
!&gt;          The singular values of A, ordered so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX*16 array, dimension
!&gt;          LDU x M if JOBU = 'A'; see the description of LDU. In this case,
!&gt;          on exit, U contains the M left singular vectors.
!&gt;          LDU x N if JOBU = 'S', 'U', 'R' ; see the description of LDU. In this
!&gt;          case, U contains the leading N or the leading NUMRANK left singular vectors.
!&gt;          LDU x N if JOBU = 'F' ; see the description of LDU. In this case U
!&gt;          contains N x N unitary matrix that can be used to form the left
!&gt;          singular vectors.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER.
!&gt;          The leading dimension of the array U.
!&gt;          If JOBU = 'A', 'S', 'U', 'R',  LDU &gt;= max(1,M).
!&gt;          If JOBU = 'F',                 LDU &gt;= max(1,N).
!&gt;          Otherwise,                     LDU &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension
!&gt;          LDV x N if JOBV = 'A', 'V', 'R' or if JOBA = 'E' .
!&gt;          If JOBV = 'A', or 'V',  V contains the N-by-N unitary matrix  V**H;
!&gt;          If JOBV = 'R', V contains the first NUMRANK rows of V**H (the right
!&gt;          singular vectors, stored rowwise, of the NUMRANK largest singular values).
!&gt;          If JOBV = 'N' and JOBA = 'E', V is used as a workspace.
!&gt;          If JOBV = 'N', and JOBA.NE.'E', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If JOBV = 'A', 'V', 'R',  or JOBA = 'E', LDV &gt;= max(1,N).
!&gt;          Otherwise,                               LDV &gt;= 1.
!&gt; </pre>
<p><i>NUMRANK</i></p>

<pre>!&gt;          NUMRANK is INTEGER
!&gt;          NUMRANK is the numerical rank first determined after the rank
!&gt;          revealing QR factorization, following the strategy specified by the
!&gt;          value of JOBA. If JOBV = 'R' and JOBU = 'R', only NUMRANK
!&gt;          leading singular values and vectors are then requested in the call
!&gt;          of CGESVD. The final value of NUMRANK might be further reduced if
!&gt;          some singular values are computed as zeros.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (max(1, LIWORK)).
!&gt;          On exit, IWORK(1:N) contains column pivoting permutation of the
!&gt;          rank revealing QR factorization.
!&gt;          If JOBP = 'P', IWORK(N+1:N+M-1) contains the indices of the sequence
!&gt;          of row swaps used in row pivoting. These can be used to restore the
!&gt;          left singular vectors in the case JOBU = 'F'.
!&gt;
!&gt;          If LIWORK, LCWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          IWORK(1) returns the minimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          LIWORK &gt;= N + M - 1,  if JOBP = 'P';
!&gt;          LIWORK &gt;= N           if JOBP = 'N'.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the CWORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LCWORK is issued by XERBLA.
!&gt; </pre>
<p><i>CWORK</i></p>

<pre>!&gt;          CWORK is COMPLEX*12 array, dimension (max(2, LCWORK)), used as a workspace.
!&gt;          On exit, if, on entry, LCWORK.NE.-1, CWORK(1:N) contains parameters
!&gt;          needed to recover the Q factor from the QR factorization computed by
!&gt;          ZGEQP3.
!&gt;
!&gt;          If LIWORK, LCWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          CWORK(1) returns the optimal LCWORK, and
!&gt;          CWORK(2) returns the minimal LCWORK.
!&gt; </pre>
<p><i>LCWORK</i></p>

<pre>!&gt;          LCWORK is INTEGER
!&gt;          The dimension of the array CWORK. It is determined as follows:
!&gt;          Let  LWQP3 = N+1,  LWCON = 2*N, and let
!&gt;          LWUNQ = { MAX( N, 1 ),  if JOBU = 'R', 'S', or 'U'
!&gt;          { MAX( M, 1 ),  if JOBU = 'A'
!&gt;          LWSVD = MAX( 3*N, 1 )
!&gt;          LWLQF = MAX( N/2, 1 ), LWSVD2 = MAX( 3*(N/2), 1 ), LWUNLQ = MAX( N, 1 ),
!&gt;          LWQRF = MAX( N/2, 1 ), LWUNQ2 = MAX( N, 1 )
!&gt;          Then the minimal value of LCWORK is:
!&gt;          = MAX( N + LWQP3, LWSVD )        if only the singular values are needed;
!&gt;          = MAX( N + LWQP3, LWCON, LWSVD ) if only the singular values are needed,
!&gt;                                   and a scaled condition estimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD, LWUNQ ) if the singular values and the left
!&gt;                                   singular vectors are requested;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD, LWUNQ ) if the singular values and the left
!&gt;                                   singular vectors are requested, and also
!&gt;                                   a scaled condition estimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD )        if the singular values and the right
!&gt;                                   singular vectors are requested;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD ) if the singular values and the right
!&gt;                                   singular vectors are requested, and also
!&gt;                                   a scaled condition etimate requested;
!&gt;
!&gt;          = N + MAX( LWQP3, LWSVD, LWUNQ ) if the full SVD is requested with JOBV = 'R';
!&gt;                                   independent of JOBR;
!&gt;          = N + MAX( LWQP3, LWCON, LWSVD, LWUNQ ) if the full SVD is requested,
!&gt;                                   JOBV = 'R' and, also a scaled condition
!&gt;                                   estimate requested; independent of JOBR;
!&gt;          = MAX( N + MAX( LWQP3, LWSVD, LWUNQ ),
!&gt;         N + MAX( LWQP3, N/2+LWLQF, N/2+LWSVD2, N/2+LWUNLQ, LWUNQ) ) if the
!&gt;                         full SVD is requested with JOBV = 'A' or 'V', and
!&gt;                         JOBR ='N'
!&gt;          = MAX( N + MAX( LWQP3, LWCON, LWSVD, LWUNQ ),
!&gt;         N + MAX( LWQP3, LWCON, N/2+LWLQF, N/2+LWSVD2, N/2+LWUNLQ, LWUNQ ) )
!&gt;                         if the full SVD is requested with JOBV = 'A' or 'V', and
!&gt;                         JOBR ='N', and also a scaled condition number estimate
!&gt;                         requested.
!&gt;          = MAX( N + MAX( LWQP3, LWSVD, LWUNQ ),
!&gt;         N + MAX( LWQP3, N/2+LWQRF, N/2+LWSVD2, N/2+LWUNQ2, LWUNQ ) ) if the
!&gt;                         full SVD is requested with JOBV = 'A', 'V', and JOBR ='T'
!&gt;          = MAX( N + MAX( LWQP3, LWCON, LWSVD, LWUNQ ),
!&gt;         N + MAX( LWQP3, LWCON, N/2+LWQRF, N/2+LWSVD2, N/2+LWUNQ2, LWUNQ ) )
!&gt;                         if the full SVD is requested with JOBV = 'A', 'V' and
!&gt;                         JOBR ='T', and also a scaled condition number estimate
!&gt;                         requested.
!&gt;          Finally, LCWORK must be at least two: LCWORK = MAX( 2, LCWORK ).
!&gt;
!&gt;          If LCWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the CWORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LCWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (max(1, LRWORK)).
!&gt;          On exit,
!&gt;          1. If JOBA = 'E', RWORK(1) contains an estimate of the condition
!&gt;          number of column scaled A. If A = C * D where D is diagonal and C
!&gt;          has unit columns in the Euclidean norm, then, assuming full column rank,
!&gt;          N^(-1/4) * RWORK(1) &lt;= ||pinv(C)||_2 &lt;= N^(1/4) * RWORK(1).
!&gt;          Otherwise, RWORK(1) = -1.
!&gt;          2. RWORK(2) contains the number of singular values computed as
!&gt;          exact zeros in ZGESVD applied to the upper triangular or trapezoidal
!&gt;          R (from the initial QR factorization). In case of early exit (no call to
!&gt;          ZGESVD, such as in the case of zero matrix) RWORK(2) = -1.
!&gt;
!&gt;          If LIWORK, LCWORK, or LRWORK = -1, then on exit, if INFO = 0,
!&gt;          RWORK(1) returns the minimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER.
!&gt;          The dimension of the array RWORK.
!&gt;          If JOBP ='P', then LRWORK &gt;= MAX(2, M, 5*N);
!&gt;          Otherwise, LRWORK &gt;= MAX(2, 5*N).
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates and returns the optimal and minimal sizes
!&gt;          for the CWORK, IWORK, and RWORK arrays, and no error
!&gt;          message related to LCWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if ZBDSQR did not converge, INFO specifies how many superdiagonals
!&gt;          of an intermediate bidiagonal form B (computed in ZGESVD) did not
!&gt;          converge to zero.
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;   1. The data movement (matrix transpose) is coded using simple nested
!&gt;   DO-loops because BLAS and LAPACK do not provide corresponding subroutines.
!&gt;   Those DO-loops are easily identified in this source code - by the CONTINUE
!&gt;   statements labeled with 11**. In an optimized version of this code, the
!&gt;   nested DO loops should be replaced with calls to an optimized subroutine.
!&gt;   2. This code scales A by 1/SQRT(M) if the largest ABS(A(i,j)) could cause
!&gt;   column norm overflow. This is the minial precaution and it is left to the
!&gt;   SVD routine (CGESVD) to do its own preemptive scaling if potential over-
!&gt;   or underflows are detected. To avoid repeated scanning of the array A,
!&gt;   an optimal implementation would do all necessary scaling before calling
!&gt;   CGESVD and the scaling in CGESVD can be switched off.
!&gt;   3. Other comments related to code optimization are given in comments in the
!&gt;   code, enclosed in [[double brackets]].
!&gt; </pre> <p><b>Bugs, examples and comments</b></p> 

<pre>!&gt;  Please report all bugs and send interesting examples and/or comments to
!&gt;  drmac@math.hr. Thank you.
!&gt; </pre> <p><b>References</b></p> 

<pre>!&gt;  [1] Zlatko Drmac, Algorithm 977: A QR-Preconditioned QR SVD Method for
!&gt;      Computing the SVD with High Accuracy. ACM Trans. Math. Softw.
!&gt;      44(1): 11:1-11:30 (2017)
!&gt;
!&gt;  SIGMA library, xGESVDQ section updated February 2016.
!&gt;  Developed and coded by Zlatko Drmac, Department of Mathematics
!&gt;  University of Zagreb, Croatia, drmac@math.hr
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt; Developed and coded by Zlatko Drmac, Department of Mathematics
!&gt;  University of Zagreb, Croatia, drmac@math.hr
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
