---
title: "gejsv(3)"
name: "gejsv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gejsv/"
description: "gejsv – gejsv: SVD, Jacobi, high-level"
---

<p>gejsv – gejsv: SVD, Jacobi, high-level</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgejsv (joba, jobu, jobv, jobr, jobt, jobp, m, n, a, lda, sva, u, ldu, v, ldv, cwork, lwork, rwork, lrwork, iwork, info) CGEJSV subroutine dgejsv (joba, jobu, jobv, jobr, jobt, jobp, m, n, a, lda, sva, u, ldu, v, ldv, work, lwork, iwork, info) DGEJSV subroutine sgejsv (joba, jobu, jobv, jobr, jobt, jobp, m, n, a, lda, sva, u, ldu, v, ldv, work, lwork, iwork, info) SGEJSV subroutine zgejsv (joba, jobu, jobv, jobr, jobt, jobp, m, n, a, lda, sva, u, ldu, v, ldv, cwork, lwork, rwork, lrwork, iwork, info) ZGEJSV</p> <h2>Function Documentation</h2> <h3>subroutine cgejsv (character*1 joba, character*1 jobu, character*1 jobv, character*1 jobr, character*1 jobt, character*1 jobp, integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( n ) sva, complex, dimension( ldu, * ) u, integer ldu, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( lwork ) cwork, integer lwork, real, dimension( lrwork ) rwork, integer lrwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>CGEJSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEJSV computes the singular value decomposition (SVD) of a complex M-by-N
!&gt; matrix [A], where M &gt;= N. The SVD of [A] is written as
!&gt;
!&gt;              [A] = [U] * [SIGMA] * [V]^*,
!&gt;
!&gt; where [SIGMA] is an N-by-N (M-by-N) matrix which is zero except for its N
!&gt; diagonal elements, [U] is an M-by-N (or M-by-M) unitary matrix, and
!&gt; [V] is an N-by-N unitary matrix. The diagonal elements of [SIGMA] are
!&gt; the singular values of [A]. The columns of [U] and [V] are the left and
!&gt; the right singular vectors of [A], respectively. The matrices [U] and [V]
!&gt; are computed and stored in the arrays U and V, respectively. The diagonal
!&gt; of [SIGMA] is computed and stored in the array SVA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;          JOBA is CHARACTER*1
!&gt;         Specifies the level of accuracy:
!&gt;       = 'C': This option works well (high relative accuracy) if A = B * D,
!&gt;              with well-conditioned B and arbitrary diagonal matrix D.
!&gt;              The accuracy cannot be spoiled by COLUMN scaling. The
!&gt;              accuracy of the computed output depends on the condition of
!&gt;              B, and the procedure aims at the best theoretical accuracy.
!&gt;              The relative error max_{i=1:N}|d sigma_i| / sigma_i is
!&gt;              bounded by f(M,N)*epsilon* cond(B), independent of D.
!&gt;              The input matrix is preprocessed with the QRF with column
!&gt;              pivoting. This initial preprocessing and preconditioning by
!&gt;              a rank revealing QR factorization is common for all values of
!&gt;              JOBA. Additional actions are specified as follows:
!&gt;       = 'E': Computation as with 'C' with an additional estimate of the
!&gt;              condition number of B. It provides a realistic error bound.
!&gt;       = 'F': If A = D1 * C * D2 with ill-conditioned diagonal scalings
!&gt;              D1, D2, and well-conditioned matrix C, this option gives
!&gt;              higher accuracy than the 'C' option. If the structure of the
!&gt;              input matrix is not known, and relative accuracy is
!&gt;              desirable, then this option is advisable. The input matrix A
!&gt;              is preprocessed with QR factorization with FULL (row and
!&gt;              column) pivoting.
!&gt;       = 'G': Computation as with 'F' with an additional estimate of the
!&gt;              condition number of B, where A=B*D. If A has heavily weighted
!&gt;              rows, then using this condition number gives too pessimistic
!&gt;              error bound.
!&gt;       = 'A': Small singular values are not well determined by the data 
!&gt;              and are considered as noisy; the matrix is treated as
!&gt;              numerically rank deficient. The error in the computed
!&gt;              singular values is bounded by f(m,n)*epsilon*||A||.
!&gt;              The computed SVD A = U * S * V^* restores A up to
!&gt;              f(m,n)*epsilon*||A||.
!&gt;              This gives the procedure the licence to discard (set to zero)
!&gt;              all singular values below N*epsilon*||A||.
!&gt;       = 'R': Similar as in 'A'. Rank revealing property of the initial
!&gt;              QR factorization is used do reveal (using triangular factor)
!&gt;              a gap sigma_{r+1} &lt; epsilon * sigma_r in which case the
!&gt;              numerical RANK is declared to be r. The SVD is computed with
!&gt;              absolute error bounds, but more accurately than with 'A'.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;         Specifies whether to compute the columns of U:
!&gt;       = 'U': N columns of U are returned in the array U.
!&gt;       = 'F': full set of M left sing. vectors is returned in the array U.
!&gt;       = 'W': U may be used as workspace of length M*N. See the description
!&gt;              of U.
!&gt;       = 'N': U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;         Specifies whether to compute the matrix V:
!&gt;       = 'V': N columns of V are returned in the array V; Jacobi rotations
!&gt;              are not explicitly accumulated.
!&gt;       = 'J': N columns of V are returned in the array V, but they are
!&gt;              computed as the product of Jacobi rotations, if JOBT = 'N'.
!&gt;       = 'W': V may be used as workspace of length N*N. See the description
!&gt;              of V.
!&gt;       = 'N': V is not computed.
!&gt; </pre>
<p><i>JOBR</i></p>

<pre>!&gt;          JOBR is CHARACTER*1
!&gt;         Specifies the RANGE for the singular values. Issues the licence to
!&gt;         set to zero small positive singular values if they are outside
!&gt;         specified range. If A .NE. 0 is scaled so that the largest singular
!&gt;         value of c*A is around SQRT(BIG), BIG=SLAMCH('O'), then JOBR issues
!&gt;         the licence to kill columns of A whose norm in c*A is less than
!&gt;         SQRT(SFMIN) (for JOBR = 'R'), or less than SMALL=SFMIN/EPSLN,
!&gt;         where SFMIN=SLAMCH('S'), EPSLN=SLAMCH('E').
!&gt;       = 'N': Do not kill small columns of c*A. This option assumes that
!&gt;              BLAS and QR factorizations and triangular solvers are
!&gt;              implemented to work in that range. If the condition of A
!&gt;              is greater than BIG, use CGESVJ.
!&gt;       = 'R': RESTRICTED range for sigma(c*A) is [SQRT(SFMIN), SQRT(BIG)]
!&gt;              (roughly, as described above). This option is recommended.
!&gt;                                             ===========================
!&gt;         For computing the singular values in the FULL range [SFMIN,BIG]
!&gt;         use CGESVJ.
!&gt; </pre>
<p><i>JOBT</i></p>

<pre>!&gt;          JOBT is CHARACTER*1
!&gt;         If the matrix is square then the procedure may determine to use
!&gt;         transposed A if A^* seems to be better with respect to convergence.
!&gt;         If the matrix is not square, JOBT is ignored.
!&gt;         The decision is based on two values of entropy over the adjoint
!&gt;         orbit of A^* * A. See the descriptions of RWORK(6) and RWORK(7).
!&gt;       = 'T': transpose if entropy test indicates possibly faster
!&gt;         convergence of Jacobi process if A^* is taken as input. If A is
!&gt;         replaced with A^*, then the row pivoting is included automatically.
!&gt;       = 'N': do not speculate.
!&gt;         The option 'T' can be used to compute only the singular values, or
!&gt;         the full SVD (U, SIGMA and V). For only one set of singular vectors
!&gt;         (U or V), the caller should provide both U and V, as one of the
!&gt;         matrices is used as workspace if the matrix A is transposed.
!&gt;         The implementer can easily remove this constraint and make the
!&gt;         code more complicated. See the descriptions of U and V.
!&gt;         In general, this option is considered experimental, and 'N'; should
!&gt;         be preferred. This is subject to changes in the future.
!&gt; </pre>
<p><i>JOBP</i></p>

<pre>!&gt;          JOBP is CHARACTER*1
!&gt;         Issues the licence to introduce structured perturbations to drown
!&gt;         denormalized numbers. This licence should be active if the
!&gt;         denormals are poorly implemented, causing slow computation,
!&gt;         especially in cases of fast convergence (!). For details see [1,2].
!&gt;         For the sake of simplicity, this perturbations are included only
!&gt;         when the full SVD or only the singular values are requested. The
!&gt;         implementer/user can easily add the perturbation for the cases of
!&gt;         computing one set of singular vectors.
!&gt;       = 'P': introduce perturbation
!&gt;       = 'N': do not perturb
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;         The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The number of columns of the input matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is REAL array, dimension (N)
!&gt;          On exit,
!&gt;          - For RWORK(1)/RWORK(2) = ONE: The singular values of A. During
!&gt;            the computation SVA contains Euclidean column norms of the
!&gt;            iterated matrices in the array A.
!&gt;          - For RWORK(1) .NE. RWORK(2): The singular values of A are
!&gt;            (RWORK(1)/RWORK(2)) * SVA(1:N). This factored form is used if
!&gt;            sigma_max(A) overflows or if small singular values have been
!&gt;            saved from underflow by scaling the input matrix A.
!&gt;          - If JOBR='R' then some of the singular values may be returned
!&gt;            as exact zeros obtained by  because they are
!&gt;            below the numerical rank threshold or are denormalized numbers.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX array, dimension ( LDU, N ) or ( LDU, M )
!&gt;          If JOBU = 'U', then U contains on exit the M-by-N matrix of
!&gt;                         the left singular vectors.
!&gt;          If JOBU = 'F', then U contains on exit the M-by-M matrix of
!&gt;                         the left singular vectors, including an ONB
!&gt;                         of the orthogonal complement of the Range(A).
!&gt;          If JOBU = 'W'  .AND. (JOBV = 'V' .AND. JOBT = 'T' .AND. M = N),
!&gt;                         then U is used as workspace if the procedure
!&gt;                         replaces A with A^*. In that case, [V] is computed
!&gt;                         in U as left singular vectors of A^* and then
!&gt;                         copied back to the V array. This 'W' option is just
!&gt;                         a reminder to the caller that in this case U is
!&gt;                         reserved as workspace of length N*N.
!&gt;          If JOBU = 'N'  U is not referenced, unless JOBT='T'.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U,  LDU &gt;= 1.
!&gt;          IF  JOBU = 'U' or 'F' or 'W',  then LDU &gt;= M.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension ( LDV, N )
!&gt;          If JOBV = 'V', 'J' then V contains on exit the N-by-N matrix of
!&gt;                         the right singular vectors;
!&gt;          If JOBV = 'W', AND (JOBU = 'U' AND JOBT = 'T' AND M = N),
!&gt;                         then V is used as workspace if the procedure
!&gt;                         replaces A with A^*. In that case, [U] is computed
!&gt;                         in V as right singular vectors of A^* and then
!&gt;                         copied back to the U array. This 'W' option is just
!&gt;                         a reminder to the caller that in this case V is
!&gt;                         reserved as workspace of length N*N.
!&gt;          If JOBV = 'N'  V is not referenced, unless JOBT='T'.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V,  LDV &gt;= 1.
!&gt;          If JOBV = 'V' or 'J' or 'W', then LDV &gt;= N.
!&gt; </pre>
<p><i>CWORK</i></p>

<pre>!&gt;          CWORK is COMPLEX array, dimension (MAX(2,LWORK))
!&gt;          If the call to CGEJSV is a workspace query (indicated by LWORK=-1 or
!&gt;          LRWORK=-1), then on exit CWORK(1) contains the required length of 
!&gt;          CWORK for the job parameters used in the call.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          Length of CWORK to confirm proper allocation of workspace.
!&gt;          LWORK depends on the job:
!&gt;
!&gt;          1. If only SIGMA is needed ( JOBU = 'N', JOBV = 'N' ) and
!&gt;            1.1 .. no scaled condition estimate required (JOBA.NE.'E'.AND.JOBA.NE.'G'):
!&gt;               LWORK &gt;= 2*N+1. This is the minimal requirement.
!&gt;               -&gt;&gt; For optimal performance (blocked code) the optimal value
!&gt;               is LWORK &gt;= N + (N+1)*NB. Here NB is the optimal
!&gt;               block size for CGEQP3 and CGEQRF.
!&gt;               In general, optimal LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(CGEQP3),N+LWORK(CGEQRF), LWORK(CGESVJ)).        
!&gt;            1.2. .. an estimate of the scaled condition number of A is
!&gt;               required (JOBA='E', or 'G'). In this case, LWORK the minimal
!&gt;               requirement is LWORK &gt;= N*N + 2*N.
!&gt;               -&gt;&gt; For optimal performance (blocked code) the optimal value
!&gt;               is LWORK &gt;= max(N+(N+1)*NB, N*N+2*N)=N**2+2*N.
!&gt;               In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(CGEQP3),N+LWORK(CGEQRF), LWORK(CGESVJ),
!&gt;                            N*N+LWORK(CPOCON)).
!&gt;          2. If SIGMA and the right singular vectors are needed (JOBV = 'V'),
!&gt;             (JOBU = 'N')
!&gt;            2.1   .. no scaled condition estimate requested (JOBE = 'N'):    
!&gt;            -&gt; the minimal requirement is LWORK &gt;= 3*N.
!&gt;            -&gt; For optimal performance, 
!&gt;               LWORK &gt;= max(N+(N+1)*NB, 2*N+N*NB)=2*N+N*NB,
!&gt;               where NB is the optimal block size for CGEQP3, CGEQRF, CGELQF,
!&gt;               CUNMLQ. In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(CGEQP3), N+LWORK(CGESVJ),
!&gt;                       N+LWORK(CGELQF), 2*N+LWORK(CGEQRF), N+LWORK(CUNMLQ)).
!&gt;            2.2 .. an estimate of the scaled condition number of A is
!&gt;               required (JOBA='E', or 'G').
!&gt;            -&gt; the minimal requirement is LWORK &gt;= 3*N.      
!&gt;            -&gt; For optimal performance, 
!&gt;               LWORK &gt;= max(N+(N+1)*NB, 2*N,2*N+N*NB)=2*N+N*NB,
!&gt;               where NB is the optimal block size for CGEQP3, CGEQRF, CGELQF,
!&gt;               CUNMLQ. In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(CGEQP3), LWORK(CPOCON), N+LWORK(CGESVJ),
!&gt;                       N+LWORK(CGELQF), 2*N+LWORK(CGEQRF), N+LWORK(CUNMLQ)).   
!&gt;          3. If SIGMA and the left singular vectors are needed
!&gt;            3.1  .. no scaled condition estimate requested (JOBE = 'N'):
!&gt;            -&gt; the minimal requirement is LWORK &gt;= 3*N.
!&gt;            -&gt; For optimal performance:
!&gt;               if JOBU = 'U' :: LWORK &gt;= max(3*N, N+(N+1)*NB, 2*N+N*NB)=2*N+N*NB,
!&gt;               where NB is the optimal block size for CGEQP3, CGEQRF, CUNMQR.
!&gt;               In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(CGEQP3), 2*N+LWORK(CGEQRF), N+LWORK(CUNMQR)). 
!&gt;            3.2  .. an estimate of the scaled condition number of A is
!&gt;               required (JOBA='E', or 'G').
!&gt;            -&gt; the minimal requirement is LWORK &gt;= 3*N.
!&gt;            -&gt; For optimal performance:
!&gt;               if JOBU = 'U' :: LWORK &gt;= max(3*N, N+(N+1)*NB, 2*N+N*NB)=2*N+N*NB,
!&gt;               where NB is the optimal block size for CGEQP3, CGEQRF, CUNMQR.
!&gt;               In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(CGEQP3),N+LWORK(CPOCON),
!&gt;                        2*N+LWORK(CGEQRF), N+LWORK(CUNMQR)).
!&gt;
!&gt;          4. If the full SVD is needed: (JOBU = 'U' or JOBU = 'F') and
!&gt;            4.1. if JOBV = 'V'
!&gt;               the minimal requirement is LWORK &gt;= 5*N+2*N*N.
!&gt;            4.2. if JOBV = 'J' the minimal requirement is
!&gt;               LWORK &gt;= 4*N+N*N.
!&gt;            In both cases, the allocated CWORK can accommodate blocked runs
!&gt;            of CGEQP3, CGEQRF, CGELQF, CUNMQR, CUNMLQ.
!&gt; 
!&gt;          If the call to CGEJSV is a workspace query (indicated by LWORK=-1 or
!&gt;          LRWORK=-1), then on exit CWORK(1) contains the optimal and CWORK(2) contains the
!&gt;          minimal length of CWORK for the job parameters used in the call.        
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (MAX(7,LRWORK))
!&gt;          On exit,
!&gt;          RWORK(1) = Determines the scaling factor SCALE = RWORK(2) / RWORK(1)
!&gt;                    such that SCALE*SVA(1:N) are the computed singular values
!&gt;                    of A. (See the description of SVA().)
!&gt;          RWORK(2) = See the description of RWORK(1).
!&gt;          RWORK(3) = SCONDA is an estimate for the condition number of
!&gt;                    column equilibrated A. (If JOBA = 'E' or 'G')
!&gt;                    SCONDA is an estimate of SQRT(||(R^* * R)^(-1)||_1).
!&gt;                    It is computed using CPOCON. It holds
!&gt;                    N^(-1/4) * SCONDA &lt;= ||R^(-1)||_2 &lt;= N^(1/4) * SCONDA
!&gt;                    where R is the triangular factor from the QRF of A.
!&gt;                    However, if R is truncated and the numerical rank is
!&gt;                    determined to be strictly smaller than N, SCONDA is
!&gt;                    returned as -1, thus indicating that the smallest
!&gt;                    singular values might be lost.
!&gt;
!&gt;          If full SVD is needed, the following two condition numbers are
!&gt;          useful for the analysis of the algorithm. They are provided for
!&gt;          a developer/implementer who is familiar with the details of
!&gt;          the method.
!&gt;
!&gt;          RWORK(4) = an estimate of the scaled condition number of the
!&gt;                    triangular factor in the first QR factorization.
!&gt;          RWORK(5) = an estimate of the scaled condition number of the
!&gt;                    triangular factor in the second QR factorization.
!&gt;          The following two parameters are computed if JOBT = 'T'.
!&gt;          They are provided for a developer/implementer who is familiar
!&gt;          with the details of the method.
!&gt;          RWORK(6) = the entropy of A^* * A :: this is the Shannon entropy
!&gt;                    of diag(A^* * A) / Trace(A^* * A) taken as point in the
!&gt;                    probability simplex.
!&gt;          RWORK(7) = the entropy of A * A^*. (See the description of RWORK(6).)
!&gt;          If the call to CGEJSV is a workspace query (indicated by LWORK=-1 or
!&gt;          LRWORK=-1), then on exit RWORK(1) contains the required length of
!&gt;          RWORK for the job parameters used in the call.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          Length of RWORK to confirm proper allocation of workspace.
!&gt;          LRWORK depends on the job:
!&gt;
!&gt;       1. If only the singular values are requested i.e. if
!&gt;          LSAME(JOBU,'N') .AND. LSAME(JOBV,'N')
!&gt;          then:
!&gt;          1.1. If LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G'),
!&gt;               then: LRWORK = max( 7, 2 * M ).
!&gt;          1.2. Otherwise, LRWORK  = max( 7,  N ).
!&gt;       2. If singular values with the right singular vectors are requested
!&gt;          i.e. if
!&gt;          (LSAME(JOBV,'V').OR.LSAME(JOBV,'J')) .AND.
!&gt;          .NOT.(LSAME(JOBU,'U').OR.LSAME(JOBU,'F'))
!&gt;          then:
!&gt;          2.1. If LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G'),
!&gt;          then LRWORK = max( 7, 2 * M ).
!&gt;          2.2. Otherwise, LRWORK  = max( 7,  N ).
!&gt;       3. If singular values with the left singular vectors are requested, i.e. if
!&gt;          (LSAME(JOBU,'U').OR.LSAME(JOBU,'F')) .AND.
!&gt;          .NOT.(LSAME(JOBV,'V').OR.LSAME(JOBV,'J'))
!&gt;          then:
!&gt;          3.1. If LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G'),
!&gt;          then LRWORK = max( 7, 2 * M ).
!&gt;          3.2. Otherwise, LRWORK  = max( 7,  N ).
!&gt;       4. If singular values with both the left and the right singular vectors
!&gt;          are requested, i.e. if
!&gt;          (LSAME(JOBU,'U').OR.LSAME(JOBU,'F')) .AND.
!&gt;          (LSAME(JOBV,'V').OR.LSAME(JOBV,'J'))
!&gt;          then:
!&gt;          4.1. If LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G'),
!&gt;          then LRWORK = max( 7, 2 * M ).
!&gt;          4.2. Otherwise, LRWORK  = max( 7, N ).
!&gt; 
!&gt;          If, on entry, LRWORK = -1 or LWORK=-1, a workspace query is assumed and 
!&gt;          the length of RWORK is returned in RWORK(1). 
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, of dimension at least 4, that further depends
!&gt;          on the job:
!&gt; 
!&gt;          1. If only the singular values are requested then:
!&gt;             If ( LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G') ) 
!&gt;             then the length of IWORK is N+M; otherwise the length of IWORK is N.
!&gt;          2. If the singular values and the right singular vectors are requested then:
!&gt;             If ( LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G') ) 
!&gt;             then the length of IWORK is N+M; otherwise the length of IWORK is N. 
!&gt;          3. If the singular values and the left singular vectors are requested then:
!&gt;             If ( LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G') ) 
!&gt;             then the length of IWORK is N+M; otherwise the length of IWORK is N. 
!&gt;          4. If the singular values with both the left and the right singular vectors
!&gt;             are requested, then:      
!&gt;             4.1. If LSAME(JOBV,'J') the length of IWORK is determined as follows:
!&gt;                  If ( LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G') ) 
!&gt;                  then the length of IWORK is N+M; otherwise the length of IWORK is N. 
!&gt;             4.2. If LSAME(JOBV,'V') the length of IWORK is determined as follows:
!&gt;                  If ( LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G') ) 
!&gt;                  then the length of IWORK is 2*N+M; otherwise the length of IWORK is 2*N.
!&gt;        
!&gt;          On exit,
!&gt;          IWORK(1) = the numerical rank determined after the initial
!&gt;                     QR factorization with pivoting. See the descriptions
!&gt;                     of JOBA and JOBR.
!&gt;          IWORK(2) = the number of the computed nonzero singular values
!&gt;          IWORK(3) = if nonzero, a warning message:
!&gt;                     If IWORK(3) = 1 then some of the column norms of A
!&gt;                     were denormalized floats. The requested high accuracy
!&gt;                     is not warranted by the data.
!&gt;          IWORK(4) = 1 or -1. If IWORK(4) = 1, then the procedure used A^* to
!&gt;                     do the job as specified by the JOB parameters.
!&gt;          If the call to CGEJSV is a workspace query (indicated by LWORK = -1 and 
!&gt;          LRWORK = -1), then on exit IWORK(1) contains the required length of 
!&gt;          IWORK for the job parameters used in the call.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           &lt; 0:  if INFO = -i, then the i-th argument had an illegal value.
!&gt;           = 0:  successful exit;
!&gt;           &gt; 0:  CGEJSV  did not converge in the maximal allowed number
!&gt;                 of sweeps. The computed values may be inaccurate.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;  CGEJSV implements a preconditioned Jacobi SVD algorithm. It uses CGEQP3,
!&gt;  CGEQRF, and CGELQF as preprocessors and preconditioners. Optionally, an
!&gt;  additional row pivoting can be used as a preprocessor, which in some
!&gt;  cases results in much higher accuracy. An example is matrix A with the
!&gt;  structure A = D1 * C * D2, where D1, D2 are arbitrarily ill-conditioned
!&gt;  diagonal matrices and C is well-conditioned matrix. In that case, complete
!&gt;  pivoting in the first QR factorizations provides accuracy dependent on the
!&gt;  condition number of C, and independent of D1, D2. Such higher accuracy is
!&gt;  not completely understood theoretically, but it works well in practice.
!&gt;  Further, if A can be written as A = B*D, with well-conditioned B and some
!&gt;  diagonal D, then the high accuracy is guaranteed, both theoretically and
!&gt;  in software, independent of D. For more details see [1], [2].
!&gt;     The computational range for the singular values can be the full range
!&gt;  ( UNDERFLOW,OVERFLOW ), provided that the machine arithmetic and the BLAS
!&gt;  &amp; LAPACK routines called by CGEJSV are implemented to work in that range.
!&gt;  If that is not the case, then the restriction for safe computation with
!&gt;  the singular values in the range of normalized IEEE numbers is that the
!&gt;  spectral condition number kappa(A)=sigma_max(A)/sigma_min(A) does not
!&gt;  overflow. This code (CGEJSV) is best used in this restricted range,
!&gt;  meaning that singular values of magnitude below ||A||_2 / SLAMCH('O') are
!&gt;  returned as zeros. See JOBR for details on this.
!&gt;     Further, this implementation is somewhat slower than the one described
!&gt;  in [1,2] due to replacement of some non-LAPACK components, and because
!&gt;  the choice of some tuning parameters in the iterative part (CGESVJ) is
!&gt;  left to the implementer on a particular machine.
!&gt;     The rank revealing QR factorization (in this code: CGEQP3) should be
!&gt;  implemented as in [3]. We have a new version of CGEQP3 under development
!&gt;  that is more robust than the current one in LAPACK, with a cleaner cut in
!&gt;  rank deficient cases. It will be available in the SIGMA library [4].
!&gt;  If M is much larger than N, it is obvious that the initial QRF with
!&gt;  column pivoting can be preprocessed by the QRF without pivoting. That
!&gt;  well known trick is not used in CGEJSV because in some cases heavy row
!&gt;  weighting can be treated with complete pivoting. The overhead in cases
!&gt;  M much larger than N is then only due to pivoting, but the benefits in
!&gt;  terms of accuracy have prevailed. The implementer/user can incorporate
!&gt;  this extra QRF step easily. The implementer can also improve data movement
!&gt;  (matrix transpose, matrix copy, matrix transposed copy) - this
!&gt;  implementation of CGEJSV uses only the simplest, naive data movement.
!&gt; </pre> <p><b>Contributor:</b></p>
<p>Zlatko Drmac (Zagreb, Croatia)</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt; [1] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm I.
!&gt;     SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1322-1342.
!&gt;     LAPACK Working note 169.
!&gt; [2] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm II.
!&gt;     SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1343-1362.
!&gt;     LAPACK Working note 170.
!&gt; [3] Z. Drmac and Z. Bujanovic: On the failure of rank-revealing QR
!&gt;     factorization software - a case study.
!&gt;     ACM Trans. Math. Softw. Vol. 35, No 2 (2008), pp. 1-28.
!&gt;     LAPACK Working note 176.
!&gt; [4] Z. Drmac: SIGMA - mathematical software library for accurate SVD, PSV,
!&gt;     QSVD, (H,K)-SVD computations.
!&gt;     Department of Mathematics, University of Zagreb, 2008, 2016.
!&gt; </pre> <p><b>Bugs, examples and comments:</b></p>
<p>Please report all bugs and send interesting examples and/or comments to drmac@math.hr. Thank you.</p> <h3>subroutine dgejsv (character*1 joba, character*1 jobu, character*1 jobv, character*1 jobr, character*1 jobt, character*1 jobp, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( n ) sva, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( lwork ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DGEJSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEJSV computes the singular value decomposition (SVD) of a real M-by-N
!&gt; matrix [A], where M &gt;= N. The SVD of [A] is written as
!&gt;
!&gt;              [A] = [U] * [SIGMA] * [V]^t,
!&gt;
!&gt; where [SIGMA] is an N-by-N (M-by-N) matrix which is zero except for its N
!&gt; diagonal elements, [U] is an M-by-N (or M-by-M) orthonormal matrix, and
!&gt; [V] is an N-by-N orthogonal matrix. The diagonal elements of [SIGMA] are
!&gt; the singular values of [A]. The columns of [U] and [V] are the left and
!&gt; the right singular vectors of [A], respectively. The matrices [U] and [V]
!&gt; are computed and stored in the arrays U and V, respectively. The diagonal
!&gt; of [SIGMA] is computed and stored in the array SVA.
!&gt; DGEJSV can sometimes compute tiny singular values and their singular vectors much
!&gt; more accurately than other SVD routines, see below under Further Details.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;          JOBA is CHARACTER*1
!&gt;        Specifies the level of accuracy:
!&gt;       = 'C': This option works well (high relative accuracy) if A = B * D,
!&gt;             with well-conditioned B and arbitrary diagonal matrix D.
!&gt;             The accuracy cannot be spoiled by COLUMN scaling. The
!&gt;             accuracy of the computed output depends on the condition of
!&gt;             B, and the procedure aims at the best theoretical accuracy.
!&gt;             The relative error max_{i=1:N}|d sigma_i| / sigma_i is
!&gt;             bounded by f(M,N)*epsilon* cond(B), independent of D.
!&gt;             The input matrix is preprocessed with the QRF with column
!&gt;             pivoting. This initial preprocessing and preconditioning by
!&gt;             a rank revealing QR factorization is common for all values of
!&gt;             JOBA. Additional actions are specified as follows:
!&gt;       = 'E': Computation as with 'C' with an additional estimate of the
!&gt;             condition number of B. It provides a realistic error bound.
!&gt;       = 'F': If A = D1 * C * D2 with ill-conditioned diagonal scalings
!&gt;             D1, D2, and well-conditioned matrix C, this option gives
!&gt;             higher accuracy than the 'C' option. If the structure of the
!&gt;             input matrix is not known, and relative accuracy is
!&gt;             desirable, then this option is advisable. The input matrix A
!&gt;             is preprocessed with QR factorization with FULL (row and
!&gt;             column) pivoting.
!&gt;       = 'G': Computation as with 'F' with an additional estimate of the
!&gt;             condition number of B, where A=D*B. If A has heavily weighted
!&gt;             rows, then using this condition number gives too pessimistic
!&gt;             error bound.
!&gt;       = 'A': Small singular values are the noise and the matrix is treated
!&gt;             as numerically rank deficient. The error in the computed
!&gt;             singular values is bounded by f(m,n)*epsilon*||A||.
!&gt;             The computed SVD A = U * S * V^t restores A up to
!&gt;             f(m,n)*epsilon*||A||.
!&gt;             This gives the procedure the licence to discard (set to zero)
!&gt;             all singular values below N*epsilon*||A||.
!&gt;       = 'R': Similar as in 'A'. Rank revealing property of the initial
!&gt;             QR factorization is used do reveal (using triangular factor)
!&gt;             a gap sigma_{r+1} &lt; epsilon * sigma_r in which case the
!&gt;             numerical RANK is declared to be r. The SVD is computed with
!&gt;             absolute error bounds, but more accurately than with 'A'.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;        Specifies whether to compute the columns of U:
!&gt;       = 'U': N columns of U are returned in the array U.
!&gt;       = 'F': full set of M left sing. vectors is returned in the array U.
!&gt;       = 'W': U may be used as workspace of length M*N. See the description
!&gt;             of U.
!&gt;       = 'N': U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;        Specifies whether to compute the matrix V:
!&gt;       = 'V': N columns of V are returned in the array V; Jacobi rotations
!&gt;             are not explicitly accumulated.
!&gt;       = 'J': N columns of V are returned in the array V, but they are
!&gt;             computed as the product of Jacobi rotations. This option is
!&gt;             allowed only if JOBU .NE. 'N', i.e. in computing the full SVD.
!&gt;       = 'W': V may be used as workspace of length N*N. See the description
!&gt;             of V.
!&gt;       = 'N': V is not computed.
!&gt; </pre>
<p><i>JOBR</i></p>

<pre>!&gt;          JOBR is CHARACTER*1
!&gt;        Specifies the RANGE for the singular values. Issues the licence to
!&gt;        set to zero small positive singular values if they are outside
!&gt;        specified range. If A .NE. 0 is scaled so that the largest singular
!&gt;        value of c*A is around DSQRT(BIG), BIG=SLAMCH('O'), then JOBR issues
!&gt;        the licence to kill columns of A whose norm in c*A is less than
!&gt;        DSQRT(SFMIN) (for JOBR = 'R'), or less than SMALL=SFMIN/EPSLN,
!&gt;        where SFMIN=SLAMCH('S'), EPSLN=SLAMCH('E').
!&gt;       = 'N': Do not kill small columns of c*A. This option assumes that
!&gt;             BLAS and QR factorizations and triangular solvers are
!&gt;             implemented to work in that range. If the condition of A
!&gt;             is greater than BIG, use DGESVJ.
!&gt;       = 'R': RESTRICTED range for sigma(c*A) is [DSQRT(SFMIN), DSQRT(BIG)]
!&gt;             (roughly, as described above). This option is recommended.
!&gt;                                            ~~~~~~~~~~~~~~~~~~~~~~~~~~~
!&gt;        For computing the singular values in the FULL range [SFMIN,BIG]
!&gt;        use DGESVJ.
!&gt; </pre>
<p><i>JOBT</i></p>

<pre>!&gt;          JOBT is CHARACTER*1
!&gt;        If the matrix is square then the procedure may determine to use
!&gt;        transposed A if A^t seems to be better with respect to convergence.
!&gt;        If the matrix is not square, JOBT is ignored. This is subject to
!&gt;        changes in the future.
!&gt;        The decision is based on two values of entropy over the adjoint
!&gt;        orbit of A^t * A. See the descriptions of WORK(6) and WORK(7).
!&gt;       = 'T': transpose if entropy test indicates possibly faster
!&gt;        convergence of Jacobi process if A^t is taken as input. If A is
!&gt;        replaced with A^t, then the row pivoting is included automatically.
!&gt;       = 'N': do not speculate.
!&gt;        This option can be used to compute only the singular values, or the
!&gt;        full SVD (U, SIGMA and V). For only one set of singular vectors
!&gt;        (U or V), the caller should provide both U and V, as one of the
!&gt;        matrices is used as workspace if the matrix A is transposed.
!&gt;        The implementer can easily remove this constraint and make the
!&gt;        code more complicated. See the descriptions of U and V.
!&gt; </pre>
<p><i>JOBP</i></p>

<pre>!&gt;          JOBP is CHARACTER*1
!&gt;        Issues the licence to introduce structured perturbations to drown
!&gt;        denormalized numbers. This licence should be active if the
!&gt;        denormals are poorly implemented, causing slow computation,
!&gt;        especially in cases of fast convergence (!). For details see [1,2].
!&gt;        For the sake of simplicity, this perturbations are included only
!&gt;        when the full SVD or only the singular values are requested. The
!&gt;        implementer/user can easily add the perturbation for the cases of
!&gt;        computing one set of singular vectors.
!&gt;       = 'P': introduce perturbation
!&gt;       = 'N': do not perturb
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;         The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The number of columns of the input matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is DOUBLE PRECISION array, dimension (N)
!&gt;          On exit,
!&gt;          - For WORK(1)/WORK(2) = ONE: The singular values of A. During the
!&gt;            computation SVA contains Euclidean column norms of the
!&gt;            iterated matrices in the array A.
!&gt;          - For WORK(1) .NE. WORK(2): The singular values of A are
!&gt;            (WORK(1)/WORK(2)) * SVA(1:N). This factored form is used if
!&gt;            sigma_max(A) overflows or if small singular values have been
!&gt;            saved from underflow by scaling the input matrix A.
!&gt;          - If JOBR='R' then some of the singular values may be returned
!&gt;            as exact zeros obtained by  because they are
!&gt;            below the numerical rank threshold or are denormalized numbers.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension ( LDU, N ) or ( LDU, M )
!&gt;          If JOBU = 'U', then U contains on exit the M-by-N matrix of
!&gt;                         the left singular vectors.
!&gt;          If JOBU = 'F', then U contains on exit the M-by-M matrix of
!&gt;                         the left singular vectors, including an ONB
!&gt;                         of the orthogonal complement of the Range(A).
!&gt;          If JOBU = 'W'  .AND. (JOBV = 'V' .AND. JOBT = 'T' .AND. M = N),
!&gt;                         then U is used as workspace if the procedure
!&gt;                         replaces A with A^t. In that case, [V] is computed
!&gt;                         in U as left singular vectors of A^t and then
!&gt;                         copied back to the V array. This 'W' option is just
!&gt;                         a reminder to the caller that in this case U is
!&gt;                         reserved as workspace of length N*N.
!&gt;          If JOBU = 'N'  U is not referenced, unless JOBT='T'.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U,  LDU &gt;= 1.
!&gt;          IF  JOBU = 'U' or 'F' or 'W',  then LDU &gt;= M.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension ( LDV, N )
!&gt;          If JOBV = 'V', 'J' then V contains on exit the N-by-N matrix of
!&gt;                         the right singular vectors;
!&gt;          If JOBV = 'W', AND (JOBU = 'U' AND JOBT = 'T' AND M = N),
!&gt;                         then V is used as workspace if the procedure
!&gt;                         replaces A with A^t. In that case, [U] is computed
!&gt;                         in V as right singular vectors of A^t and then
!&gt;                         copied back to the U array. This 'W' option is just
!&gt;                         a reminder to the caller that in this case V is
!&gt;                         reserved as workspace of length N*N.
!&gt;          If JOBV = 'N'  V is not referenced, unless JOBT='T'.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V,  LDV &gt;= 1.
!&gt;          If JOBV = 'V' or 'J' or 'W', then LDV &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(7,LWORK))
!&gt;          On exit, if N &gt; 0 .AND. M &gt; 0 (else not referenced),
!&gt;          WORK(1) = SCALE = WORK(2) / WORK(1) is the scaling factor such
!&gt;                    that SCALE*SVA(1:N) are the computed singular values
!&gt;                    of A. (See the description of SVA().)
!&gt;          WORK(2) = See the description of WORK(1).
!&gt;          WORK(3) = SCONDA is an estimate for the condition number of
!&gt;                    column equilibrated A. (If JOBA = 'E' or 'G')
!&gt;                    SCONDA is an estimate of DSQRT(||(R^t * R)^(-1)||_1).
!&gt;                    It is computed using DPOCON. It holds
!&gt;                    N^(-1/4) * SCONDA &lt;= ||R^(-1)||_2 &lt;= N^(1/4) * SCONDA
!&gt;                    where R is the triangular factor from the QRF of A.
!&gt;                    However, if R is truncated and the numerical rank is
!&gt;                    determined to be strictly smaller than N, SCONDA is
!&gt;                    returned as -1, thus indicating that the smallest
!&gt;                    singular values might be lost.
!&gt;
!&gt;          If full SVD is needed, the following two condition numbers are
!&gt;          useful for the analysis of the algorithm. They are provided for
!&gt;          a developer/implementer who is familiar with the details of
!&gt;          the method.
!&gt;
!&gt;          WORK(4) = an estimate of the scaled condition number of the
!&gt;                    triangular factor in the first QR factorization.
!&gt;          WORK(5) = an estimate of the scaled condition number of the
!&gt;                    triangular factor in the second QR factorization.
!&gt;          The following two parameters are computed if JOBT = 'T'.
!&gt;          They are provided for a developer/implementer who is familiar
!&gt;          with the details of the method.
!&gt;
!&gt;          WORK(6) = the entropy of A^t*A :: this is the Shannon entropy
!&gt;                    of diag(A^t*A) / Trace(A^t*A) taken as point in the
!&gt;                    probability simplex.
!&gt;          WORK(7) = the entropy of A*A^t.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          Length of WORK to confirm proper allocation of work space.
!&gt;          LWORK depends on the job:
!&gt;
!&gt;          If only SIGMA is needed (JOBU = 'N', JOBV = 'N') and
!&gt;            -&gt; .. no scaled condition estimate required (JOBE = 'N'):
!&gt;               LWORK &gt;= max(2*M+N,4*N+1,7). This is the minimal requirement.
!&gt;               -&gt;&gt; For optimal performance (blocked code) the optimal value
!&gt;               is LWORK &gt;= max(2*M+N,3*N+(N+1)*NB,7). Here NB is the optimal
!&gt;               block size for DGEQP3 and DGEQRF.
!&gt;               In general, optimal LWORK is computed as
!&gt;               LWORK &gt;= max(2*M+N,N+LWORK(DGEQP3),N+LWORK(DGEQRF), 7).
!&gt;            -&gt; .. an estimate of the scaled condition number of A is
!&gt;               required (JOBA='E', 'G'). In this case, LWORK is the maximum
!&gt;               of the above and N*N+4*N, i.e. LWORK &gt;= max(2*M+N,N*N+4*N,7).
!&gt;               -&gt;&gt; For optimal performance (blocked code) the optimal value
!&gt;               is LWORK &gt;= max(2*M+N,3*N+(N+1)*NB, N*N+4*N, 7).
!&gt;               In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(2*M+N,N+LWORK(DGEQP3),N+LWORK(DGEQRF),
!&gt;                                                     N+N*N+LWORK(DPOCON),7).
!&gt;
!&gt;          If SIGMA and the right singular vectors are needed (JOBV = 'V'),
!&gt;            -&gt; the minimal requirement is LWORK &gt;= max(2*M+N,4*N+1,7).
!&gt;            -&gt; For optimal performance, LWORK &gt;= max(2*M+N,3*N+(N+1)*NB,7),
!&gt;               where NB is the optimal block size for DGEQP3, DGEQRF, DGELQF,
!&gt;               DORMLQ. In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(2*M+N,N+LWORK(DGEQP3), N+LWORK(DPOCON),
!&gt;                       N+LWORK(DGELQF), 2*N+LWORK(DGEQRF), N+LWORK(DORMLQ)).
!&gt;
!&gt;          If SIGMA and the left singular vectors are needed
!&gt;            -&gt; the minimal requirement is LWORK &gt;= max(2*M+N,4*N+1,7).
!&gt;            -&gt; For optimal performance:
!&gt;               if JOBU = 'U' :: LWORK &gt;= max(2*M+N,3*N+(N+1)*NB,7),
!&gt;               if JOBU = 'F' :: LWORK &gt;= max(2*M+N,3*N+(N+1)*NB,N+M*NB,7),
!&gt;               where NB is the optimal block size for DGEQP3, DGEQRF, DORMQR.
!&gt;               In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(2*M+N,N+LWORK(DGEQP3),N+LWORK(DPOCON),
!&gt;                        2*N+LWORK(DGEQRF), N+LWORK(DORMQR)).
!&gt;               Here LWORK(DORMQR) equals N*NB (for JOBU = 'U') or
!&gt;               M*NB (for JOBU = 'F').
!&gt;
!&gt;          If the full SVD is needed: (JOBU = 'U' or JOBU = 'F') and
!&gt;            -&gt; if JOBV = 'V'
!&gt;               the minimal requirement is LWORK &gt;= max(2*M+N,6*N+2*N*N).
!&gt;            -&gt; if JOBV = 'J' the minimal requirement is
!&gt;               LWORK &gt;= max(2*M+N, 4*N+N*N,2*N+N*N+6).
!&gt;            -&gt; For optimal performance, LWORK should be additionally
!&gt;               larger than N+M*NB, where NB is the optimal block size
!&gt;               for DORMQR.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(3,M+3*N)).
!&gt;          On exit,
!&gt;          IWORK(1) = the numerical rank determined after the initial
!&gt;                     QR factorization with pivoting. See the descriptions
!&gt;                     of JOBA and JOBR.
!&gt;          IWORK(2) = the number of the computed nonzero singular values
!&gt;          IWORK(3) = if nonzero, a warning message:
!&gt;                     If IWORK(3) = 1 then some of the column norms of A
!&gt;                     were denormalized floats. The requested high accuracy
!&gt;                     is not warranted by the data.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           &lt; 0:  if INFO = -i, then the i-th argument had an illegal value.
!&gt;           = 0:  successful exit;
!&gt;           &gt; 0:  DGEJSV  did not converge in the maximal allowed number
!&gt;                 of sweeps. The computed values may be inaccurate.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  DGEJSV implements a preconditioned Jacobi SVD algorithm. It uses DGEQP3,
!&gt;  DGEQRF, and DGELQF as preprocessors and preconditioners. Optionally, an
!&gt;  additional row pivoting can be used as a preprocessor, which in some
!&gt;  cases results in much higher accuracy. An example is matrix A with the
!&gt;  structure A = D1 * C * D2, where D1, D2 are arbitrarily ill-conditioned
!&gt;  diagonal matrices and C is well-conditioned matrix. In that case, complete
!&gt;  pivoting in the first QR factorizations provides accuracy dependent on the
!&gt;  condition number of C, and independent of D1, D2. Such higher accuracy is
!&gt;  not completely understood theoretically, but it works well in practice.
!&gt;  Further, if A can be written as A = B*D, with well-conditioned B and some
!&gt;  diagonal D, then the high accuracy is guaranteed, both theoretically and
!&gt;  in software, independent of D. For more details see [1], [2].
!&gt;     The computational range for the singular values can be the full range
!&gt;  ( UNDERFLOW,OVERFLOW ), provided that the machine arithmetic and the BLAS
!&gt;  &amp; LAPACK routines called by DGEJSV are implemented to work in that range.
!&gt;  If that is not the case, then the restriction for safe computation with
!&gt;  the singular values in the range of normalized IEEE numbers is that the
!&gt;  spectral condition number kappa(A)=sigma_max(A)/sigma_min(A) does not
!&gt;  overflow. This code (DGEJSV) is best used in this restricted range,
!&gt;  meaning that singular values of magnitude below ||A||_2 / DLAMCH('O') are
!&gt;  returned as zeros. See JOBR for details on this.
!&gt;     Further, this implementation is somewhat slower than the one described
!&gt;  in [1,2] due to replacement of some non-LAPACK components, and because
!&gt;  the choice of some tuning parameters in the iterative part (DGESVJ) is
!&gt;  left to the implementer on a particular machine.
!&gt;     The rank revealing QR factorization (in this code: DGEQP3) should be
!&gt;  implemented as in [3]. We have a new version of DGEQP3 under development
!&gt;  that is more robust than the current one in LAPACK, with a cleaner cut in
!&gt;  rank deficient cases. It will be available in the SIGMA library [4].
!&gt;  If M is much larger than N, it is obvious that the initial QRF with
!&gt;  column pivoting can be preprocessed by the QRF without pivoting. That
!&gt;  well known trick is not used in DGEJSV because in some cases heavy row
!&gt;  weighting can be treated with complete pivoting. The overhead in cases
!&gt;  M much larger than N is then only due to pivoting, but the benefits in
!&gt;  terms of accuracy have prevailed. The implementer/user can incorporate
!&gt;  this extra QRF step easily. The implementer can also improve data movement
!&gt;  (matrix transpose, matrix copy, matrix transposed copy) - this
!&gt;  implementation of DGEJSV uses only the simplest, naive data movement.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Zlatko Drmac (Zagreb, Croatia) and Kresimir Veselic (Hagen, Germany)</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt; [1] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm I.
!&gt;     SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1322-1342.
!&gt;     LAPACK Working note 169.
!&gt; [2] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm II.
!&gt;     SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1343-1362.
!&gt;     LAPACK Working note 170.
!&gt; [3] Z. Drmac and Z. Bujanovic: On the failure of rank-revealing QR
!&gt;     factorization software - a case study.
!&gt;     ACM Trans. Math. Softw. Vol. 35, No 2 (2008), pp. 1-28.
!&gt;     LAPACK Working note 176.
!&gt; [4] Z. Drmac: SIGMA - mathematical software library for accurate SVD, PSV,
!&gt;     QSVD, (H,K)-SVD computations.
!&gt;     Department of Mathematics, University of Zagreb, 2008.
!&gt; </pre> <p><b>Bugs, examples and comments:</b></p>
<p>Please report all bugs and send interesting examples and/or comments to drmac@math.hr. Thank you.</p> <h3>subroutine sgejsv (character*1 joba, character*1 jobu, character*1 jobv, character*1 jobr, character*1 jobt, character*1 jobp, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( n ) sva, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldv, * ) v, integer ldv, real, dimension( lwork ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SGEJSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEJSV computes the singular value decomposition (SVD) of a real M-by-N
!&gt; matrix [A], where M &gt;= N. The SVD of [A] is written as
!&gt;
!&gt;              [A] = [U] * [SIGMA] * [V]^t,
!&gt;
!&gt; where [SIGMA] is an N-by-N (M-by-N) matrix which is zero except for its N
!&gt; diagonal elements, [U] is an M-by-N (or M-by-M) orthonormal matrix, and
!&gt; [V] is an N-by-N orthogonal matrix. The diagonal elements of [SIGMA] are
!&gt; the singular values of [A]. The columns of [U] and [V] are the left and
!&gt; the right singular vectors of [A], respectively. The matrices [U] and [V]
!&gt; are computed and stored in the arrays U and V, respectively. The diagonal
!&gt; of [SIGMA] is computed and stored in the array SVA.
!&gt; SGEJSV can sometimes compute tiny singular values and their singular vectors much
!&gt; more accurately than other SVD routines, see below under Further Details.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;          JOBA is CHARACTER*1
!&gt;         Specifies the level of accuracy:
!&gt;       = 'C': This option works well (high relative accuracy) if A = B * D,
!&gt;              with well-conditioned B and arbitrary diagonal matrix D.
!&gt;              The accuracy cannot be spoiled by COLUMN scaling. The
!&gt;              accuracy of the computed output depends on the condition of
!&gt;              B, and the procedure aims at the best theoretical accuracy.
!&gt;              The relative error max_{i=1:N}|d sigma_i| / sigma_i is
!&gt;              bounded by f(M,N)*epsilon* cond(B), independent of D.
!&gt;              The input matrix is preprocessed with the QRF with column
!&gt;              pivoting. This initial preprocessing and preconditioning by
!&gt;              a rank revealing QR factorization is common for all values of
!&gt;              JOBA. Additional actions are specified as follows:
!&gt;       = 'E': Computation as with 'C' with an additional estimate of the
!&gt;              condition number of B. It provides a realistic error bound.
!&gt;       = 'F': If A = D1 * C * D2 with ill-conditioned diagonal scalings
!&gt;              D1, D2, and well-conditioned matrix C, this option gives
!&gt;              higher accuracy than the 'C' option. If the structure of the
!&gt;              input matrix is not known, and relative accuracy is
!&gt;              desirable, then this option is advisable. The input matrix A
!&gt;              is preprocessed with QR factorization with FULL (row and
!&gt;              column) pivoting.
!&gt;       = 'G': Computation as with 'F' with an additional estimate of the
!&gt;              condition number of B, where A=D*B. If A has heavily weighted
!&gt;              rows, then using this condition number gives too pessimistic
!&gt;              error bound.
!&gt;       = 'A': Small singular values are the noise and the matrix is treated
!&gt;              as numerically rank deficient. The error in the computed
!&gt;              singular values is bounded by f(m,n)*epsilon*||A||.
!&gt;              The computed SVD A = U * S * V^t restores A up to
!&gt;              f(m,n)*epsilon*||A||.
!&gt;              This gives the procedure the licence to discard (set to zero)
!&gt;              all singular values below N*epsilon*||A||.
!&gt;       = 'R': Similar as in 'A'. Rank revealing property of the initial
!&gt;              QR factorization is used do reveal (using triangular factor)
!&gt;              a gap sigma_{r+1} &lt; epsilon * sigma_r in which case the
!&gt;              numerical RANK is declared to be r. The SVD is computed with
!&gt;              absolute error bounds, but more accurately than with 'A'.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;         Specifies whether to compute the columns of U:
!&gt;       = 'U': N columns of U are returned in the array U.
!&gt;       = 'F': full set of M left sing. vectors is returned in the array U.
!&gt;       = 'W': U may be used as workspace of length M*N. See the description
!&gt;              of U.
!&gt;       = 'N': U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;         Specifies whether to compute the matrix V:
!&gt;       = 'V': N columns of V are returned in the array V; Jacobi rotations
!&gt;              are not explicitly accumulated.
!&gt;       = 'J': N columns of V are returned in the array V, but they are
!&gt;              computed as the product of Jacobi rotations. This option is
!&gt;              allowed only if JOBU .NE. 'N', i.e. in computing the full SVD.
!&gt;       = 'W': V may be used as workspace of length N*N. See the description
!&gt;              of V.
!&gt;       = 'N': V is not computed.
!&gt; </pre>
<p><i>JOBR</i></p>

<pre>!&gt;          JOBR is CHARACTER*1
!&gt;         Specifies the RANGE for the singular values. Issues the licence to
!&gt;         set to zero small positive singular values if they are outside
!&gt;         specified range. If A .NE. 0 is scaled so that the largest singular
!&gt;         value of c*A is around SQRT(BIG), BIG=SLAMCH('O'), then JOBR issues
!&gt;         the licence to kill columns of A whose norm in c*A is less than
!&gt;         SQRT(SFMIN) (for JOBR = 'R'), or less than SMALL=SFMIN/EPSLN,
!&gt;         where SFMIN=SLAMCH('S'), EPSLN=SLAMCH('E').
!&gt;       = 'N': Do not kill small columns of c*A. This option assumes that
!&gt;              BLAS and QR factorizations and triangular solvers are
!&gt;              implemented to work in that range. If the condition of A
!&gt;              is greater than BIG, use SGESVJ.
!&gt;       = 'R': RESTRICTED range for sigma(c*A) is [SQRT(SFMIN), SQRT(BIG)]
!&gt;              (roughly, as described above). This option is recommended.
!&gt;                                             ===========================
!&gt;         For computing the singular values in the FULL range [SFMIN,BIG]
!&gt;         use SGESVJ.
!&gt; </pre>
<p><i>JOBT</i></p>

<pre>!&gt;          JOBT is CHARACTER*1
!&gt;         If the matrix is square then the procedure may determine to use
!&gt;         transposed A if A^t seems to be better with respect to convergence.
!&gt;         If the matrix is not square, JOBT is ignored. This is subject to
!&gt;         changes in the future.
!&gt;         The decision is based on two values of entropy over the adjoint
!&gt;         orbit of A^t * A. See the descriptions of WORK(6) and WORK(7).
!&gt;       = 'T': transpose if entropy test indicates possibly faster
!&gt;         convergence of Jacobi process if A^t is taken as input. If A is
!&gt;         replaced with A^t, then the row pivoting is included automatically.
!&gt;       = 'N': do not speculate.
!&gt;         This option can be used to compute only the singular values, or the
!&gt;         full SVD (U, SIGMA and V). For only one set of singular vectors
!&gt;         (U or V), the caller should provide both U and V, as one of the
!&gt;         matrices is used as workspace if the matrix A is transposed.
!&gt;         The implementer can easily remove this constraint and make the
!&gt;         code more complicated. See the descriptions of U and V.
!&gt; </pre>
<p><i>JOBP</i></p>

<pre>!&gt;          JOBP is CHARACTER*1
!&gt;         Issues the licence to introduce structured perturbations to drown
!&gt;         denormalized numbers. This licence should be active if the
!&gt;         denormals are poorly implemented, causing slow computation,
!&gt;         especially in cases of fast convergence (!). For details see [1,2].
!&gt;         For the sake of simplicity, this perturbations are included only
!&gt;         when the full SVD or only the singular values are requested. The
!&gt;         implementer/user can easily add the perturbation for the cases of
!&gt;         computing one set of singular vectors.
!&gt;       = 'P': introduce perturbation
!&gt;       = 'N': do not perturb
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;         The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The number of columns of the input matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is REAL array, dimension (N)
!&gt;          On exit,
!&gt;          - For WORK(1)/WORK(2) = ONE: The singular values of A. During the
!&gt;            computation SVA contains Euclidean column norms of the
!&gt;            iterated matrices in the array A.
!&gt;          - For WORK(1) .NE. WORK(2): The singular values of A are
!&gt;            (WORK(1)/WORK(2)) * SVA(1:N). This factored form is used if
!&gt;            sigma_max(A) overflows or if small singular values have been
!&gt;            saved from underflow by scaling the input matrix A.
!&gt;          - If JOBR='R' then some of the singular values may be returned
!&gt;            as exact zeros obtained by  because they are
!&gt;            below the numerical rank threshold or are denormalized numbers.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension ( LDU, N ) or ( LDU, M )
!&gt;          If JOBU = 'U', then U contains on exit the M-by-N matrix of
!&gt;                         the left singular vectors.
!&gt;          If JOBU = 'F', then U contains on exit the M-by-M matrix of
!&gt;                         the left singular vectors, including an ONB
!&gt;                         of the orthogonal complement of the Range(A).
!&gt;          If JOBU = 'W'  .AND. (JOBV = 'V' .AND. JOBT = 'T' .AND. M = N),
!&gt;                         then U is used as workspace if the procedure
!&gt;                         replaces A with A^t. In that case, [V] is computed
!&gt;                         in U as left singular vectors of A^t and then
!&gt;                         copied back to the V array. This 'W' option is just
!&gt;                         a reminder to the caller that in this case U is
!&gt;                         reserved as workspace of length N*N.
!&gt;          If JOBU = 'N'  U is not referenced, unless JOBT='T'.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U,  LDU &gt;= 1.
!&gt;          IF  JOBU = 'U' or 'F' or 'W',  then LDU &gt;= M.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension ( LDV, N )
!&gt;          If JOBV = 'V', 'J' then V contains on exit the N-by-N matrix of
!&gt;                         the right singular vectors;
!&gt;          If JOBV = 'W', AND (JOBU = 'U' AND JOBT = 'T' AND M = N),
!&gt;                         then V is used as workspace if the procedure
!&gt;                         replaces A with A^t. In that case, [U] is computed
!&gt;                         in V as right singular vectors of A^t and then
!&gt;                         copied back to the U array. This 'W' option is just
!&gt;                         a reminder to the caller that in this case V is
!&gt;                         reserved as workspace of length N*N.
!&gt;          If JOBV = 'N'  V is not referenced, unless JOBT='T'.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V,  LDV &gt;= 1.
!&gt;          If JOBV = 'V' or 'J' or 'W', then LDV &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(7,LWORK))
!&gt;          On exit,
!&gt;          WORK(1) = SCALE = WORK(2) / WORK(1) is the scaling factor such
!&gt;                    that SCALE*SVA(1:N) are the computed singular values
!&gt;                    of A. (See the description of SVA().)
!&gt;          WORK(2) = See the description of WORK(1).
!&gt;          WORK(3) = SCONDA is an estimate for the condition number of
!&gt;                    column equilibrated A. (If JOBA = 'E' or 'G')
!&gt;                    SCONDA is an estimate of SQRT(||(R^t * R)^(-1)||_1).
!&gt;                    It is computed using SPOCON. It holds
!&gt;                    N^(-1/4) * SCONDA &lt;= ||R^(-1)||_2 &lt;= N^(1/4) * SCONDA
!&gt;                    where R is the triangular factor from the QRF of A.
!&gt;                    However, if R is truncated and the numerical rank is
!&gt;                    determined to be strictly smaller than N, SCONDA is
!&gt;                    returned as -1, thus indicating that the smallest
!&gt;                    singular values might be lost.
!&gt;
!&gt;          If full SVD is needed, the following two condition numbers are
!&gt;          useful for the analysis of the algorithm. They are provided for
!&gt;          a developer/implementer who is familiar with the details of
!&gt;          the method.
!&gt;
!&gt;          WORK(4) = an estimate of the scaled condition number of the
!&gt;                    triangular factor in the first QR factorization.
!&gt;          WORK(5) = an estimate of the scaled condition number of the
!&gt;                    triangular factor in the second QR factorization.
!&gt;          The following two parameters are computed if JOBT = 'T'.
!&gt;          They are provided for a developer/implementer who is familiar
!&gt;          with the details of the method.
!&gt;
!&gt;          WORK(6) = the entropy of A^t*A :: this is the Shannon entropy
!&gt;                    of diag(A^t*A) / Trace(A^t*A) taken as point in the
!&gt;                    probability simplex.
!&gt;          WORK(7) = the entropy of A*A^t.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          Length of WORK to confirm proper allocation of work space.
!&gt;          LWORK depends on the job:
!&gt;
!&gt;          If only SIGMA is needed ( JOBU = 'N', JOBV = 'N' ) and
!&gt;            -&gt; .. no scaled condition estimate required (JOBE = 'N'):
!&gt;               LWORK &gt;= max(2*M+N,4*N+1,7). This is the minimal requirement.
!&gt;               -&gt;&gt; For optimal performance (blocked code) the optimal value
!&gt;               is LWORK &gt;= max(2*M+N,3*N+(N+1)*NB,7). Here NB is the optimal
!&gt;               block size for SGEQP3 and SGEQRF.
!&gt;               In general, optimal LWORK is computed as
!&gt;               LWORK &gt;= max(2*M+N,N+LWORK(SGEQP3),N+LWORK(SGEQRF), 7).
!&gt;            -&gt; .. an estimate of the scaled condition number of A is
!&gt;               required (JOBA='E', 'G'). In this case, LWORK is the maximum
!&gt;               of the above and N*N+4*N, i.e. LWORK &gt;= max(2*M+N,N*N+4*N,7).
!&gt;               -&gt;&gt; For optimal performance (blocked code) the optimal value
!&gt;               is LWORK &gt;= max(2*M+N,3*N+(N+1)*NB, N*N+4*N, 7).
!&gt;               In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(2*M+N,N+LWORK(SGEQP3),N+LWORK(SGEQRF),
!&gt;                                                     N+N*N+LWORK(SPOCON),7).
!&gt;
!&gt;          If SIGMA and the right singular vectors are needed (JOBV = 'V'),
!&gt;            -&gt; the minimal requirement is LWORK &gt;= max(2*M+N,4*N+1,7).
!&gt;            -&gt; For optimal performance, LWORK &gt;= max(2*M+N,3*N+(N+1)*NB,7),
!&gt;               where NB is the optimal block size for SGEQP3, SGEQRF, SGELQF,
!&gt;               SORMLQ. In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(2*M+N,N+LWORK(SGEQP3), N+LWORK(SPOCON),
!&gt;                       N+LWORK(SGELQF), 2*N+LWORK(SGEQRF), N+LWORK(SORMLQ)).
!&gt;
!&gt;          If SIGMA and the left singular vectors are needed
!&gt;            -&gt; the minimal requirement is LWORK &gt;= max(2*M+N,4*N+1,7).
!&gt;            -&gt; For optimal performance:
!&gt;               if JOBU = 'U' :: LWORK &gt;= max(2*M+N,3*N+(N+1)*NB,7),
!&gt;               if JOBU = 'F' :: LWORK &gt;= max(2*M+N,3*N+(N+1)*NB,N+M*NB,7),
!&gt;               where NB is the optimal block size for SGEQP3, SGEQRF, SORMQR.
!&gt;               In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(2*M+N,N+LWORK(SGEQP3),N+LWORK(SPOCON),
!&gt;                        2*N+LWORK(SGEQRF), N+LWORK(SORMQR)).
!&gt;               Here LWORK(SORMQR) equals N*NB (for JOBU = 'U') or
!&gt;               M*NB (for JOBU = 'F').
!&gt;
!&gt;          If the full SVD is needed: (JOBU = 'U' or JOBU = 'F') and
!&gt;            -&gt; if JOBV = 'V'
!&gt;               the minimal requirement is LWORK &gt;= max(2*M+N,6*N+2*N*N).
!&gt;            -&gt; if JOBV = 'J' the minimal requirement is
!&gt;               LWORK &gt;= max(2*M+N, 4*N+N*N,2*N+N*N+6).
!&gt;            -&gt; For optimal performance, LWORK should be additionally
!&gt;               larger than N+M*NB, where NB is the optimal block size
!&gt;               for SORMQR.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(3,M+3*N)).
!&gt;          On exit,
!&gt;          IWORK(1) = the numerical rank determined after the initial
!&gt;                     QR factorization with pivoting. See the descriptions
!&gt;                     of JOBA and JOBR.
!&gt;          IWORK(2) = the number of the computed nonzero singular values
!&gt;          IWORK(3) = if nonzero, a warning message:
!&gt;                     If IWORK(3) = 1 then some of the column norms of A
!&gt;                     were denormalized floats. The requested high accuracy
!&gt;                     is not warranted by the data.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           &lt; 0:  if INFO = -i, then the i-th argument had an illegal value.
!&gt;           = 0:  successful exit;
!&gt;           &gt; 0:  SGEJSV  did not converge in the maximal allowed number
!&gt;                 of sweeps. The computed values may be inaccurate.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  SGEJSV implements a preconditioned Jacobi SVD algorithm. It uses SGEQP3,
!&gt;  SGEQRF, and SGELQF as preprocessors and preconditioners. Optionally, an
!&gt;  additional row pivoting can be used as a preprocessor, which in some
!&gt;  cases results in much higher accuracy. An example is matrix A with the
!&gt;  structure A = D1 * C * D2, where D1, D2 are arbitrarily ill-conditioned
!&gt;  diagonal matrices and C is well-conditioned matrix. In that case, complete
!&gt;  pivoting in the first QR factorizations provides accuracy dependent on the
!&gt;  condition number of C, and independent of D1, D2. Such higher accuracy is
!&gt;  not completely understood theoretically, but it works well in practice.
!&gt;  Further, if A can be written as A = B*D, with well-conditioned B and some
!&gt;  diagonal D, then the high accuracy is guaranteed, both theoretically and
!&gt;  in software, independent of D. For more details see [1], [2].
!&gt;     The computational range for the singular values can be the full range
!&gt;  ( UNDERFLOW,OVERFLOW ), provided that the machine arithmetic and the BLAS
!&gt;  &amp; LAPACK routines called by SGEJSV are implemented to work in that range.
!&gt;  If that is not the case, then the restriction for safe computation with
!&gt;  the singular values in the range of normalized IEEE numbers is that the
!&gt;  spectral condition number kappa(A)=sigma_max(A)/sigma_min(A) does not
!&gt;  overflow. This code (SGEJSV) is best used in this restricted range,
!&gt;  meaning that singular values of magnitude below ||A||_2 / SLAMCH('O') are
!&gt;  returned as zeros. See JOBR for details on this.
!&gt;     Further, this implementation is somewhat slower than the one described
!&gt;  in [1,2] due to replacement of some non-LAPACK components, and because
!&gt;  the choice of some tuning parameters in the iterative part (SGESVJ) is
!&gt;  left to the implementer on a particular machine.
!&gt;     The rank revealing QR factorization (in this code: SGEQP3) should be
!&gt;  implemented as in [3]. We have a new version of SGEQP3 under development
!&gt;  that is more robust than the current one in LAPACK, with a cleaner cut in
!&gt;  rank deficient cases. It will be available in the SIGMA library [4].
!&gt;  If M is much larger than N, it is obvious that the initial QRF with
!&gt;  column pivoting can be preprocessed by the QRF without pivoting. That
!&gt;  well known trick is not used in SGEJSV because in some cases heavy row
!&gt;  weighting can be treated with complete pivoting. The overhead in cases
!&gt;  M much larger than N is then only due to pivoting, but the benefits in
!&gt;  terms of accuracy have prevailed. The implementer/user can incorporate
!&gt;  this extra QRF step easily. The implementer can also improve data movement
!&gt;  (matrix transpose, matrix copy, matrix transposed copy) - this
!&gt;  implementation of SGEJSV uses only the simplest, naive data movement.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Zlatko Drmac (Zagreb, Croatia) and Kresimir Veselic (Hagen, Germany)</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt; [1] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm I.
!&gt;     SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1322-1342.
!&gt;     LAPACK Working note 169.
!&gt; [2] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm II.
!&gt;     SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1343-1362.
!&gt;     LAPACK Working note 170.
!&gt; [3] Z. Drmac and Z. Bujanovic: On the failure of rank-revealing QR
!&gt;     factorization software - a case study.
!&gt;     ACM Trans. Math. Softw. Vol. 35, No 2 (2008), pp. 1-28.
!&gt;     LAPACK Working note 176.
!&gt; [4] Z. Drmac: SIGMA - mathematical software library for accurate SVD, PSV,
!&gt;     QSVD, (H,K)-SVD computations.
!&gt;     Department of Mathematics, University of Zagreb, 2008.
!&gt; </pre> <p><b>Bugs, examples and comments:</b></p>
<p>Please report all bugs and send interesting examples and/or comments to drmac@math.hr. Thank you.</p> <h3>subroutine zgejsv (character*1 joba, character*1 jobu, character*1 jobv, character*1 jobr, character*1 jobt, character*1 jobp, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( n ) sva, complex*16, dimension( ldu, * ) u, integer ldu, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( lwork ) cwork, integer lwork, double precision, dimension( lrwork ) rwork, integer lrwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>ZGEJSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEJSV computes the singular value decomposition (SVD) of a complex M-by-N
!&gt; matrix [A], where M &gt;= N. The SVD of [A] is written as
!&gt;
!&gt;              [A] = [U] * [SIGMA] * [V]^*,
!&gt;
!&gt; where [SIGMA] is an N-by-N (M-by-N) matrix which is zero except for its N
!&gt; diagonal elements, [U] is an M-by-N (or M-by-M) unitary matrix, and
!&gt; [V] is an N-by-N unitary matrix. The diagonal elements of [SIGMA] are
!&gt; the singular values of [A]. The columns of [U] and [V] are the left and
!&gt; the right singular vectors of [A], respectively. The matrices [U] and [V]
!&gt; are computed and stored in the arrays U and V, respectively. The diagonal
!&gt; of [SIGMA] is computed and stored in the array SVA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;          JOBA is CHARACTER*1
!&gt;         Specifies the level of accuracy:
!&gt;       = 'C': This option works well (high relative accuracy) if A = B * D,
!&gt;              with well-conditioned B and arbitrary diagonal matrix D.
!&gt;              The accuracy cannot be spoiled by COLUMN scaling. The
!&gt;              accuracy of the computed output depends on the condition of
!&gt;              B, and the procedure aims at the best theoretical accuracy.
!&gt;              The relative error max_{i=1:N}|d sigma_i| / sigma_i is
!&gt;              bounded by f(M,N)*epsilon* cond(B), independent of D.
!&gt;              The input matrix is preprocessed with the QRF with column
!&gt;              pivoting. This initial preprocessing and preconditioning by
!&gt;              a rank revealing QR factorization is common for all values of
!&gt;              JOBA. Additional actions are specified as follows:
!&gt;       = 'E': Computation as with 'C' with an additional estimate of the
!&gt;              condition number of B. It provides a realistic error bound.
!&gt;       = 'F': If A = D1 * C * D2 with ill-conditioned diagonal scalings
!&gt;              D1, D2, and well-conditioned matrix C, this option gives
!&gt;              higher accuracy than the 'C' option. If the structure of the
!&gt;              input matrix is not known, and relative accuracy is
!&gt;              desirable, then this option is advisable. The input matrix A
!&gt;              is preprocessed with QR factorization with FULL (row and
!&gt;              column) pivoting.
!&gt;       = 'G': Computation as with 'F' with an additional estimate of the
!&gt;              condition number of B, where A=B*D. If A has heavily weighted
!&gt;              rows, then using this condition number gives too pessimistic
!&gt;              error bound.
!&gt;       = 'A': Small singular values are not well determined by the data 
!&gt;              and are considered as noisy; the matrix is treated as
!&gt;              numerically rank deficient. The error in the computed
!&gt;              singular values is bounded by f(m,n)*epsilon*||A||.
!&gt;              The computed SVD A = U * S * V^* restores A up to
!&gt;              f(m,n)*epsilon*||A||.
!&gt;              This gives the procedure the licence to discard (set to zero)
!&gt;              all singular values below N*epsilon*||A||.
!&gt;       = 'R': Similar as in 'A'. Rank revealing property of the initial
!&gt;              QR factorization is used do reveal (using triangular factor)
!&gt;              a gap sigma_{r+1} &lt; epsilon * sigma_r in which case the
!&gt;              numerical RANK is declared to be r. The SVD is computed with
!&gt;              absolute error bounds, but more accurately than with 'A'.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;         Specifies whether to compute the columns of U:
!&gt;       = 'U': N columns of U are returned in the array U.
!&gt;       = 'F': full set of M left sing. vectors is returned in the array U.
!&gt;       = 'W': U may be used as workspace of length M*N. See the description
!&gt;              of U.
!&gt;       = 'N': U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;         Specifies whether to compute the matrix V:
!&gt;       = 'V': N columns of V are returned in the array V; Jacobi rotations
!&gt;              are not explicitly accumulated.
!&gt;       = 'J': N columns of V are returned in the array V, but they are
!&gt;              computed as the product of Jacobi rotations, if JOBT = 'N'.
!&gt;       = 'W': V may be used as workspace of length N*N. See the description
!&gt;              of V.
!&gt;       = 'N': V is not computed.
!&gt; </pre>
<p><i>JOBR</i></p>

<pre>!&gt;          JOBR is CHARACTER*1
!&gt;         Specifies the RANGE for the singular values. Issues the licence to
!&gt;         set to zero small positive singular values if they are outside
!&gt;         specified range. If A .NE. 0 is scaled so that the largest singular
!&gt;         value of c*A is around SQRT(BIG), BIG=DLAMCH('O'), then JOBR issues
!&gt;         the licence to kill columns of A whose norm in c*A is less than
!&gt;         SQRT(SFMIN) (for JOBR = 'R'), or less than SMALL=SFMIN/EPSLN,
!&gt;         where SFMIN=DLAMCH('S'), EPSLN=DLAMCH('E').
!&gt;       = 'N': Do not kill small columns of c*A. This option assumes that
!&gt;              BLAS and QR factorizations and triangular solvers are
!&gt;              implemented to work in that range. If the condition of A
!&gt;              is greater than BIG, use ZGESVJ.
!&gt;       = 'R': RESTRICTED range for sigma(c*A) is [SQRT(SFMIN), SQRT(BIG)]
!&gt;              (roughly, as described above). This option is recommended.
!&gt;                                             ===========================
!&gt;         For computing the singular values in the FULL range [SFMIN,BIG]
!&gt;         use ZGESVJ.
!&gt; </pre>
<p><i>JOBT</i></p>

<pre>!&gt;          JOBT is CHARACTER*1
!&gt;         If the matrix is square then the procedure may determine to use
!&gt;         transposed A if A^* seems to be better with respect to convergence.
!&gt;         If the matrix is not square, JOBT is ignored. 
!&gt;         The decision is based on two values of entropy over the adjoint
!&gt;         orbit of A^* * A. See the descriptions of RWORK(6) and RWORK(7).
!&gt;       = 'T': transpose if entropy test indicates possibly faster
!&gt;         convergence of Jacobi process if A^* is taken as input. If A is
!&gt;         replaced with A^*, then the row pivoting is included automatically.
!&gt;       = 'N': do not speculate.
!&gt;         The option 'T' can be used to compute only the singular values, or
!&gt;         the full SVD (U, SIGMA and V). For only one set of singular vectors
!&gt;         (U or V), the caller should provide both U and V, as one of the
!&gt;         matrices is used as workspace if the matrix A is transposed.
!&gt;         The implementer can easily remove this constraint and make the
!&gt;         code more complicated. See the descriptions of U and V.
!&gt;         In general, this option is considered experimental, and 'N'; should
!&gt;         be preferred. This is subject to changes in the future.
!&gt; </pre>
<p><i>JOBP</i></p>

<pre>!&gt;          JOBP is CHARACTER*1
!&gt;         Issues the licence to introduce structured perturbations to drown
!&gt;         denormalized numbers. This licence should be active if the
!&gt;         denormals are poorly implemented, causing slow computation,
!&gt;         especially in cases of fast convergence (!). For details see [1,2].
!&gt;         For the sake of simplicity, this perturbations are included only
!&gt;         when the full SVD or only the singular values are requested. The
!&gt;         implementer/user can easily add the perturbation for the cases of
!&gt;         computing one set of singular vectors.
!&gt;       = 'P': introduce perturbation
!&gt;       = 'N': do not perturb
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;         The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The number of columns of the input matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is DOUBLE PRECISION array, dimension (N)
!&gt;          On exit,
!&gt;          - For RWORK(1)/RWORK(2) = ONE: The singular values of A. During
!&gt;            the computation SVA contains Euclidean column norms of the
!&gt;            iterated matrices in the array A.
!&gt;          - For RWORK(1) .NE. RWORK(2): The singular values of A are
!&gt;            (RWORK(1)/RWORK(2)) * SVA(1:N). This factored form is used if
!&gt;            sigma_max(A) overflows or if small singular values have been
!&gt;            saved from underflow by scaling the input matrix A.
!&gt;          - If JOBR='R' then some of the singular values may be returned
!&gt;            as exact zeros obtained by  because they are
!&gt;            below the numerical rank threshold or are denormalized numbers.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX*16 array, dimension ( LDU, N )
!&gt;          If JOBU = 'U', then U contains on exit the M-by-N matrix of
!&gt;                         the left singular vectors.
!&gt;          If JOBU = 'F', then U contains on exit the M-by-M matrix of
!&gt;                         the left singular vectors, including an ONB
!&gt;                         of the orthogonal complement of the Range(A).
!&gt;          If JOBU = 'W'  .AND. (JOBV = 'V' .AND. JOBT = 'T' .AND. M = N),
!&gt;                         then U is used as workspace if the procedure
!&gt;                         replaces A with A^*. In that case, [V] is computed
!&gt;                         in U as left singular vectors of A^* and then
!&gt;                         copied back to the V array. This 'W' option is just
!&gt;                         a reminder to the caller that in this case U is
!&gt;                         reserved as workspace of length N*N.
!&gt;          If JOBU = 'N'  U is not referenced, unless JOBT='T'.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U,  LDU &gt;= 1.
!&gt;          IF  JOBU = 'U' or 'F' or 'W',  then LDU &gt;= M.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension ( LDV, N )
!&gt;          If JOBV = 'V', 'J' then V contains on exit the N-by-N matrix of
!&gt;                         the right singular vectors;
!&gt;          If JOBV = 'W', AND (JOBU = 'U' AND JOBT = 'T' AND M = N),
!&gt;                         then V is used as workspace if the procedure
!&gt;                         replaces A with A^*. In that case, [U] is computed
!&gt;                         in V as right singular vectors of A^* and then
!&gt;                         copied back to the U array. This 'W' option is just
!&gt;                         a reminder to the caller that in this case V is
!&gt;                         reserved as workspace of length N*N.
!&gt;          If JOBV = 'N'  V is not referenced, unless JOBT='T'.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V,  LDV &gt;= 1.
!&gt;          If JOBV = 'V' or 'J' or 'W', then LDV &gt;= N.
!&gt; </pre>
<p><i>CWORK</i></p>

<pre>!&gt;          CWORK is COMPLEX*16 array, dimension (MAX(2,LWORK))
!&gt;          If the call to ZGEJSV is a workspace query (indicated by LWORK=-1 or
!&gt;          LRWORK=-1), then on exit CWORK(1) contains the required length of
!&gt;          CWORK for the job parameters used in the call.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          Length of CWORK to confirm proper allocation of workspace.
!&gt;          LWORK depends on the job:
!&gt;
!&gt;          1. If only SIGMA is needed ( JOBU = 'N', JOBV = 'N' ) and
!&gt;            1.1 .. no scaled condition estimate required (JOBA.NE.'E'.AND.JOBA.NE.'G'):
!&gt;               LWORK &gt;= 2*N+1. This is the minimal requirement.
!&gt;               -&gt;&gt; For optimal performance (blocked code) the optimal value
!&gt;               is LWORK &gt;= N + (N+1)*NB. Here NB is the optimal
!&gt;               block size for ZGEQP3 and ZGEQRF.
!&gt;               In general, optimal LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(ZGEQP3),N+LWORK(ZGEQRF), LWORK(ZGESVJ)).
!&gt;            1.2. .. an estimate of the scaled condition number of A is
!&gt;               required (JOBA='E', or 'G'). In this case, LWORK the minimal
!&gt;               requirement is LWORK &gt;= N*N + 2*N.
!&gt;               -&gt;&gt; For optimal performance (blocked code) the optimal value
!&gt;               is LWORK &gt;= max(N+(N+1)*NB, N*N+2*N)=N**2+2*N.
!&gt;               In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(ZGEQP3),N+LWORK(ZGEQRF), LWORK(ZGESVJ),
!&gt;                            N*N+LWORK(ZPOCON)).
!&gt;          2. If SIGMA and the right singular vectors are needed (JOBV = 'V'),
!&gt;             (JOBU = 'N')
!&gt;            2.1   .. no scaled condition estimate requested (JOBE = 'N'):    
!&gt;            -&gt; the minimal requirement is LWORK &gt;= 3*N.
!&gt;            -&gt; For optimal performance, 
!&gt;               LWORK &gt;= max(N+(N+1)*NB, 2*N+N*NB)=2*N+N*NB,
!&gt;               where NB is the optimal block size for ZGEQP3, ZGEQRF, ZGELQF,
!&gt;               ZUNMLQ. In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(ZGEQP3), N+LWORK(ZGESVJ),
!&gt;                       N+LWORK(ZGELQF), 2*N+LWORK(ZGEQRF), N+LWORK(ZUNMLQ)).
!&gt;            2.2 .. an estimate of the scaled condition number of A is
!&gt;               required (JOBA='E', or 'G').
!&gt;            -&gt; the minimal requirement is LWORK &gt;= 3*N.      
!&gt;            -&gt; For optimal performance, 
!&gt;               LWORK &gt;= max(N+(N+1)*NB, 2*N,2*N+N*NB)=2*N+N*NB,
!&gt;               where NB is the optimal block size for ZGEQP3, ZGEQRF, ZGELQF,
!&gt;               ZUNMLQ. In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(ZGEQP3), LWORK(ZPOCON), N+LWORK(ZGESVJ),
!&gt;                       N+LWORK(ZGELQF), 2*N+LWORK(ZGEQRF), N+LWORK(ZUNMLQ)).   
!&gt;          3. If SIGMA and the left singular vectors are needed
!&gt;            3.1  .. no scaled condition estimate requested (JOBE = 'N'):
!&gt;            -&gt; the minimal requirement is LWORK &gt;= 3*N.
!&gt;            -&gt; For optimal performance:
!&gt;               if JOBU = 'U' :: LWORK &gt;= max(3*N, N+(N+1)*NB, 2*N+N*NB)=2*N+N*NB,
!&gt;               where NB is the optimal block size for ZGEQP3, ZGEQRF, ZUNMQR.
!&gt;               In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(ZGEQP3), 2*N+LWORK(ZGEQRF), N+LWORK(ZUNMQR)). 
!&gt;            3.2  .. an estimate of the scaled condition number of A is
!&gt;               required (JOBA='E', or 'G').
!&gt;            -&gt; the minimal requirement is LWORK &gt;= 3*N.
!&gt;            -&gt; For optimal performance:
!&gt;               if JOBU = 'U' :: LWORK &gt;= max(3*N, N+(N+1)*NB, 2*N+N*NB)=2*N+N*NB,
!&gt;               where NB is the optimal block size for ZGEQP3, ZGEQRF, ZUNMQR.
!&gt;               In general, the optimal length LWORK is computed as
!&gt;               LWORK &gt;= max(N+LWORK(ZGEQP3),N+LWORK(ZPOCON),
!&gt;                        2*N+LWORK(ZGEQRF), N+LWORK(ZUNMQR)).
!&gt;          4. If the full SVD is needed: (JOBU = 'U' or JOBU = 'F') and 
!&gt;            4.1. if JOBV = 'V'  
!&gt;               the minimal requirement is LWORK &gt;= 5*N+2*N*N. 
!&gt;            4.2. if JOBV = 'J' the minimal requirement is 
!&gt;               LWORK &gt;= 4*N+N*N.
!&gt;            In both cases, the allocated CWORK can accommodate blocked runs
!&gt;            of ZGEQP3, ZGEQRF, ZGELQF, SUNMQR, ZUNMLQ.
!&gt;
!&gt;          If the call to ZGEJSV is a workspace query (indicated by LWORK=-1 or
!&gt;          LRWORK=-1), then on exit CWORK(1) contains the optimal and CWORK(2) contains the
!&gt;          minimal length of CWORK for the job parameters used in the call.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (MAX(7,LRWORK))
!&gt;          On exit,
!&gt;          RWORK(1) = Determines the scaling factor SCALE = RWORK(2) / RWORK(1)
!&gt;                    such that SCALE*SVA(1:N) are the computed singular values
!&gt;                    of A. (See the description of SVA().)
!&gt;          RWORK(2) = See the description of RWORK(1).
!&gt;          RWORK(3) = SCONDA is an estimate for the condition number of
!&gt;                    column equilibrated A. (If JOBA = 'E' or 'G')
!&gt;                    SCONDA is an estimate of SQRT(||(R^* * R)^(-1)||_1).
!&gt;                    It is computed using ZPOCON. It holds
!&gt;                    N^(-1/4) * SCONDA &lt;= ||R^(-1)||_2 &lt;= N^(1/4) * SCONDA
!&gt;                    where R is the triangular factor from the QRF of A.
!&gt;                    However, if R is truncated and the numerical rank is
!&gt;                    determined to be strictly smaller than N, SCONDA is
!&gt;                    returned as -1, thus indicating that the smallest
!&gt;                    singular values might be lost.
!&gt;
!&gt;          If full SVD is needed, the following two condition numbers are
!&gt;          useful for the analysis of the algorithm. They are provided for
!&gt;          a developer/implementer who is familiar with the details of
!&gt;          the method.
!&gt;
!&gt;          RWORK(4) = an estimate of the scaled condition number of the
!&gt;                    triangular factor in the first QR factorization.
!&gt;          RWORK(5) = an estimate of the scaled condition number of the
!&gt;                    triangular factor in the second QR factorization.
!&gt;          The following two parameters are computed if JOBT = 'T'.
!&gt;          They are provided for a developer/implementer who is familiar
!&gt;          with the details of the method.
!&gt;          RWORK(6) = the entropy of A^* * A :: this is the Shannon entropy
!&gt;                    of diag(A^* * A) / Trace(A^* * A) taken as point in the
!&gt;                    probability simplex.
!&gt;          RWORK(7) = the entropy of A * A^*. (See the description of RWORK(6).)
!&gt;          If the call to ZGEJSV is a workspace query (indicated by LWORK=-1 or
!&gt;          LRWORK=-1), then on exit RWORK(1) contains the required length of
!&gt;          RWORK for the job parameters used in the call.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          Length of RWORK to confirm proper allocation of workspace.
!&gt;          LRWORK depends on the job:
!&gt;
!&gt;       1. If only the singular values are requested i.e. if
!&gt;          LSAME(JOBU,'N') .AND. LSAME(JOBV,'N')
!&gt;          then:
!&gt;          1.1. If LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G'),
!&gt;               then: LRWORK = max( 7, 2 * M ).
!&gt;          1.2. Otherwise, LRWORK  = max( 7,  N ).
!&gt;       2. If singular values with the right singular vectors are requested
!&gt;          i.e. if
!&gt;          (LSAME(JOBV,'V').OR.LSAME(JOBV,'J')) .AND.
!&gt;          .NOT.(LSAME(JOBU,'U').OR.LSAME(JOBU,'F'))
!&gt;          then:
!&gt;          2.1. If LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G'),
!&gt;          then LRWORK = max( 7, 2 * M ).
!&gt;          2.2. Otherwise, LRWORK  = max( 7,  N ).
!&gt;       3. If singular values with the left singular vectors are requested, i.e. if
!&gt;          (LSAME(JOBU,'U').OR.LSAME(JOBU,'F')) .AND.
!&gt;          .NOT.(LSAME(JOBV,'V').OR.LSAME(JOBV,'J'))
!&gt;          then:
!&gt;          3.1. If LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G'),
!&gt;          then LRWORK = max( 7, 2 * M ).
!&gt;          3.2. Otherwise, LRWORK  = max( 7,  N ).
!&gt;       4. If singular values with both the left and the right singular vectors
!&gt;          are requested, i.e. if
!&gt;          (LSAME(JOBU,'U').OR.LSAME(JOBU,'F')) .AND.
!&gt;          (LSAME(JOBV,'V').OR.LSAME(JOBV,'J'))
!&gt;          then:
!&gt;          4.1. If LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G'),
!&gt;          then LRWORK = max( 7, 2 * M ).
!&gt;          4.2. Otherwise, LRWORK  = max( 7, N ).
!&gt;
!&gt;          If, on entry, LRWORK = -1 or LWORK=-1, a workspace query is assumed and 
!&gt;          the length of RWORK is returned in RWORK(1). 
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, of dimension at least 4, that further depends 
!&gt;          on the job:
!&gt;
!&gt;          1. If only the singular values are requested then:
!&gt;             If ( LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G') ) 
!&gt;             then the length of IWORK is N+M; otherwise the length of IWORK is N.
!&gt;          2. If the singular values and the right singular vectors are requested then:
!&gt;             If ( LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G') ) 
!&gt;             then the length of IWORK is N+M; otherwise the length of IWORK is N. 
!&gt;          3. If the singular values and the left singular vectors are requested then:
!&gt;             If ( LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G') ) 
!&gt;             then the length of IWORK is N+M; otherwise the length of IWORK is N. 
!&gt;          4. If the singular values with both the left and the right singular vectors
!&gt;             are requested, then:      
!&gt;             4.1. If LSAME(JOBV,'J') the length of IWORK is determined as follows:
!&gt;                  If ( LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G') ) 
!&gt;                  then the length of IWORK is N+M; otherwise the length of IWORK is N. 
!&gt;             4.2. If LSAME(JOBV,'V') the length of IWORK is determined as follows:
!&gt;                  If ( LSAME(JOBT,'T') .OR. LSAME(JOBA,'F') .OR. LSAME(JOBA,'G') ) 
!&gt;                  then the length of IWORK is 2*N+M; otherwise the length of IWORK is 2*N.
!&gt;        
!&gt;          On exit,
!&gt;          IWORK(1) = the numerical rank determined after the initial
!&gt;                     QR factorization with pivoting. See the descriptions
!&gt;                     of JOBA and JOBR.
!&gt;          IWORK(2) = the number of the computed nonzero singular values
!&gt;          IWORK(3) = if nonzero, a warning message:
!&gt;                     If IWORK(3) = 1 then some of the column norms of A
!&gt;                     were denormalized floats. The requested high accuracy
!&gt;                     is not warranted by the data.
!&gt;          IWORK(4) = 1 or -1. If IWORK(4) = 1, then the procedure used A^* to
!&gt;                     do the job as specified by the JOB parameters.
!&gt;          If the call to ZGEJSV is a workspace query (indicated by LWORK = -1 or
!&gt;          LRWORK = -1), then on exit IWORK(1) contains the required length of 
!&gt;          IWORK for the job parameters used in the call.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           &lt; 0:  if INFO = -i, then the i-th argument had an illegal value.
!&gt;           = 0:  successful exit;
!&gt;           &gt; 0:  ZGEJSV  did not converge in the maximal allowed number
!&gt;                 of sweeps. The computed values may be inaccurate.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  ZGEJSV implements a preconditioned Jacobi SVD algorithm. It uses ZGEQP3,
!&gt;  ZGEQRF, and ZGELQF as preprocessors and preconditioners. Optionally, an
!&gt;  additional row pivoting can be used as a preprocessor, which in some
!&gt;  cases results in much higher accuracy. An example is matrix A with the
!&gt;  structure A = D1 * C * D2, where D1, D2 are arbitrarily ill-conditioned
!&gt;  diagonal matrices and C is well-conditioned matrix. In that case, complete
!&gt;  pivoting in the first QR factorizations provides accuracy dependent on the
!&gt;  condition number of C, and independent of D1, D2. Such higher accuracy is
!&gt;  not completely understood theoretically, but it works well in practice.
!&gt;  Further, if A can be written as A = B*D, with well-conditioned B and some
!&gt;  diagonal D, then the high accuracy is guaranteed, both theoretically and
!&gt;  in software, independent of D. For more details see [1], [2].
!&gt;     The computational range for the singular values can be the full range
!&gt;  ( UNDERFLOW,OVERFLOW ), provided that the machine arithmetic and the BLAS
!&gt;  &amp; LAPACK routines called by ZGEJSV are implemented to work in that range.
!&gt;  If that is not the case, then the restriction for safe computation with
!&gt;  the singular values in the range of normalized IEEE numbers is that the
!&gt;  spectral condition number kappa(A)=sigma_max(A)/sigma_min(A) does not
!&gt;  overflow. This code (ZGEJSV) is best used in this restricted range,
!&gt;  meaning that singular values of magnitude below ||A||_2 / DLAMCH('O') are
!&gt;  returned as zeros. See JOBR for details on this.
!&gt;     Further, this implementation is somewhat slower than the one described
!&gt;  in [1,2] due to replacement of some non-LAPACK components, and because
!&gt;  the choice of some tuning parameters in the iterative part (ZGESVJ) is
!&gt;  left to the implementer on a particular machine.
!&gt;     The rank revealing QR factorization (in this code: ZGEQP3) should be
!&gt;  implemented as in [3]. We have a new version of ZGEQP3 under development
!&gt;  that is more robust than the current one in LAPACK, with a cleaner cut in
!&gt;  rank deficient cases. It will be available in the SIGMA library [4].
!&gt;  If M is much larger than N, it is obvious that the initial QRF with
!&gt;  column pivoting can be preprocessed by the QRF without pivoting. That
!&gt;  well known trick is not used in ZGEJSV because in some cases heavy row
!&gt;  weighting can be treated with complete pivoting. The overhead in cases
!&gt;  M much larger than N is then only due to pivoting, but the benefits in
!&gt;  terms of accuracy have prevailed. The implementer/user can incorporate
!&gt;  this extra QRF step easily. The implementer can also improve data movement
!&gt;  (matrix transpose, matrix copy, matrix transposed copy) - this
!&gt;  implementation of ZGEJSV uses only the simplest, naive data movement.
!&gt; </pre> <p><b>Contributor:</b></p>
<p>Zlatko Drmac, Department of Mathematics, Faculty of Science, University of Zagreb (Zagreb, Croatia); drmac@math.hr</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt; [1] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm I.
!&gt;     SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1322-1342.
!&gt;     LAPACK Working note 169.
!&gt; [2] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm II.
!&gt;     SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1343-1362.
!&gt;     LAPACK Working note 170.
!&gt; [3] Z. Drmac and Z. Bujanovic: On the failure of rank-revealing QR
!&gt;     factorization software - a case study.
!&gt;     ACM Trans. Math. Softw. Vol. 35, No 2 (2008), pp. 1-28.
!&gt;     LAPACK Working note 176.
!&gt; [4] Z. Drmac: SIGMA - mathematical software library for accurate SVD, PSV,
!&gt;     QSVD, (H,K)-SVD computations.
!&gt;     Department of Mathematics, University of Zagreb, 2008, 2016.
!&gt; </pre> <p><b>Bugs, examples and comments:</b></p>
<p>Please report all bugs and send interesting examples and/or comments to drmac@math.hr. Thank you.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
