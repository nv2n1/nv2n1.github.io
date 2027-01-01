---
title: "tgsen(3)"
name: "tgsen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tgsen/"
description: "tgsen – tgsen: reorder generalized Schur form"
---

<p>tgsen – tgsen: reorder generalized Schur form</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctgsen (ijob, wantq, wantz, select, n, a, lda, b, ldb, alpha, beta, q, ldq, z, ldz, m, pl, pr, dif, work, lwork, iwork, liwork, info) CTGSEN subroutine dtgsen (ijob, wantq, wantz, select, n, a, lda, b, ldb, alphar, alphai, beta, q, ldq, z, ldz, m, pl, pr, dif, work, lwork, iwork, liwork, info) DTGSEN subroutine stgsen (ijob, wantq, wantz, select, n, a, lda, b, ldb, alphar, alphai, beta, q, ldq, z, ldz, m, pl, pr, dif, work, lwork, iwork, liwork, info) STGSEN subroutine ztgsen (ijob, wantq, wantz, select, n, a, lda, b, ldb, alpha, beta, q, ldq, z, ldz, m, pl, pr, dif, work, lwork, iwork, liwork, info) ZTGSEN</p> <h2>Function Documentation</h2> <h3>subroutine ctgsen (integer ijob, logical wantq, logical wantz, logical, dimension( * ) select, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) alpha, complex, dimension( * ) beta, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( ldz, * ) z, integer ldz, integer m, real pl, real pr, real, dimension( * ) dif, complex, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>CTGSEN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTGSEN reorders the generalized Schur decomposition of a complex
!&gt; matrix pair (A, B) (in terms of an unitary equivalence trans-
!&gt; formation Q**H * (A, B) * Z), so that a selected cluster of eigenvalues
!&gt; appears in the leading diagonal blocks of the pair (A,B). The leading
!&gt; columns of Q and Z form unitary bases of the corresponding left and
!&gt; right eigenspaces (deflating subspaces). (A, B) must be in
!&gt; generalized Schur canonical form, that is, A and B are both upper
!&gt; triangular.
!&gt;
!&gt; CTGSEN also computes the generalized eigenvalues
!&gt;
!&gt;          w(j)= ALPHA(j) / BETA(j)
!&gt;
!&gt; of the reordered matrix pair (A, B).
!&gt;
!&gt; Optionally, the routine computes estimates of reciprocal condition
!&gt; numbers for eigenvalues and eigenspaces. These are Difu[(A11,B11),
!&gt; (A22,B22)] and Difl[(A11,B11), (A22,B22)], i.e. the separation(s)
!&gt; between the matrix pairs (A11, B11) and (A22,B22) that correspond to
!&gt; the selected cluster and the eigenvalues outside the cluster, resp.,
!&gt; and norms of  onto left and right eigenspaces w.r.t.
!&gt; the selected cluster in the (1,1)-block.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IJOB</i></p>
<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies whether condition numbers are required for the
!&gt;          cluster of eigenvalues (PL and PR) or the deflating subspaces
!&gt;          (Difu and Difl):
!&gt;           =0: Only reorder w.r.t. SELECT. No extras.
!&gt;           =1: Reciprocal of norms of  onto left and right
!&gt;               eigenspaces w.r.t. the selected cluster (PL and PR).
!&gt;           =2: Upper bounds on Difu and Difl. F-norm-based estimate
!&gt;               (DIF(1:2)).
!&gt;           =3: Estimate of Difu and Difl. 1-norm-based estimate
!&gt;               (DIF(1:2)).
!&gt;               About 5 times as expensive as IJOB = 2.
!&gt;           =4: Compute PL, PR and DIF (i.e. 0, 1 and 2 above): Economic
!&gt;               version to get it all.
!&gt;           =5: Compute PL, PR and DIF (i.e. 0, 1 and 3 above)
!&gt; </pre>
<p><i>WANTQ</i></p>

<pre>!&gt;          WANTQ is LOGICAL
!&gt;          .TRUE. : update the left transformation matrix Q;
!&gt;          .FALSE.: do not update Q.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          .TRUE. : update the right transformation matrix Z;
!&gt;          .FALSE.: do not update Z.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          SELECT specifies the eigenvalues in the selected cluster. To
!&gt;          select an eigenvalue w(j), SELECT(j) must be set to
!&gt;          .TRUE..
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension(LDA,N)
!&gt;          On entry, the upper triangular matrix A, in generalized
!&gt;          Schur canonical form.
!&gt;          On exit, A is overwritten by the reordered matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension(LDB,N)
!&gt;          On entry, the upper triangular matrix B, in generalized
!&gt;          Schur canonical form.
!&gt;          On exit, B is overwritten by the reordered matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX array, dimension (N)
!&gt;
!&gt;          The diagonal elements of A and B, respectively,
!&gt;          when the pair (A,B) has been reduced to generalized Schur
!&gt;          form.  ALPHA(i)/BETA(i) i=1,...,N are the generalized
!&gt;          eigenvalues.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ = .TRUE., Q is an N-by-N matrix.
!&gt;          On exit, Q has been postmultiplied by the left unitary
!&gt;          transformation matrix which reorder (A, B); The leading M
!&gt;          columns of Q form orthonormal bases for the specified pair of
!&gt;          left eigenspaces (deflating subspaces).
!&gt;          If WANTQ = .FALSE., Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= 1.
!&gt;          If WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ,N)
!&gt;          On entry, if WANTZ = .TRUE., Z is an N-by-N matrix.
!&gt;          On exit, Z has been postmultiplied by the left unitary
!&gt;          transformation matrix which reorder (A, B); The leading M
!&gt;          columns of Z form orthonormal bases for the specified pair of
!&gt;          left eigenspaces (deflating subspaces).
!&gt;          If WANTZ = .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1.
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the specified pair of left and right
!&gt;          eigenspaces, (deflating subspaces) 0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>PL</i></p>

<pre>!&gt;          PL is REAL
!&gt; </pre>
<p><i>PR</i></p>

<pre>!&gt;          PR is REAL
!&gt;
!&gt;          If IJOB = 1, 4 or 5, PL, PR are lower bounds on the
!&gt;          reciprocal  of the norm of  onto left and right
!&gt;          eigenspace with respect to the selected cluster.
!&gt;          0 &lt; PL, PR &lt;= 1.
!&gt;          If M = 0 or M = N, PL = PR  = 1.
!&gt;          If IJOB = 0, 2 or 3 PL, PR are not referenced.
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is REAL array, dimension (2).
!&gt;          If IJOB &gt;= 2, DIF(1:2) store the estimates of Difu and Difl.
!&gt;          If IJOB = 2 or 4, DIF(1:2) are F-norm-based upper bounds on
!&gt;          Difu and Difl. If IJOB = 3 or 5, DIF(1:2) are 1-norm-based
!&gt;          estimates of Difu and Difl, computed using reversed
!&gt;          communication with CLACN2.
!&gt;          If M = 0 or N, DIF(1:2) = F-norm([A, B]).
!&gt;          If IJOB = 0 or 1, DIF is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;=  1
!&gt;          If IJOB = 1, 2 or 4, LWORK &gt;=  2*M*(N-M)
!&gt;          If IJOB = 3 or 5, LWORK &gt;=  4*M*(N-M)
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK. LIWORK &gt;= 1.
!&gt;          If IJOB = 1, 2 or 4, LIWORK &gt;=  N+2;
!&gt;          If IJOB = 3 or 5, LIWORK &gt;= MAX(N+2, 2*M*(N-M));
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;            =0: Successful exit.
!&gt;            &lt;0: If INFO = -i, the i-th argument had an illegal value.
!&gt;            =1: Reordering of (A, B) failed because the transformed
!&gt;                matrix pair (A, B) would be too far from generalized
!&gt;                Schur form; the problem is very ill-conditioned.
!&gt;                (A, B) may have been partially reordered.
!&gt;                If requested, 0 is returned in DIF(*), PL and PR.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  CTGSEN first collects the selected eigenvalues by computing unitary
!&gt;  U and W that move them to the top left corner of (A, B). In other
!&gt;  words, the selected eigenvalues are the eigenvalues of (A11, B11) in
!&gt;
!&gt;              U**H*(A, B)*W = (A11 A12) (B11 B12) n1
!&gt;                              ( 0  A22),( 0  B22) n2
!&gt;                                n1  n2    n1  n2
!&gt;
!&gt;  where N = n1+n2 and U**H means the conjugate transpose of U. The first
!&gt;  n1 columns of U and W span the specified pair of left and right
!&gt;  eigenspaces (deflating subspaces) of (A, B).
!&gt;
!&gt;  If (A, B) has been obtained from the generalized real Schur
!&gt;  decomposition of a matrix pair (C, D) = Q*(A, B)*Z', then the
!&gt;  reordered generalized Schur form of (C, D) is given by
!&gt;
!&gt;           (C, D) = (Q*U)*(U**H *(A, B)*W)*(Z*W)**H,
!&gt;
!&gt;  and the first n1 columns of Q*U and Z*W span the corresponding
!&gt;  deflating subspaces of (C, D) (Q and Z store Q*U and Z*W, resp.).
!&gt;
!&gt;  Note that if the selected eigenvalue is sufficiently ill-conditioned,
!&gt;  then its value may differ significantly from its value before
!&gt;  reordering.
!&gt;
!&gt;  The reciprocal condition numbers of the left and right eigenspaces
!&gt;  spanned by the first n1 columns of U and W (or Q*U and Z*W) may
!&gt;  be returned in DIF(1:2), corresponding to Difu and Difl, resp.
!&gt;
!&gt;  The Difu and Difl are defined as:
!&gt;
!&gt;       Difu[(A11, B11), (A22, B22)] = sigma-min( Zu )
!&gt;  and
!&gt;       Difl[(A11, B11), (A22, B22)] = Difu[(A22, B22), (A11, B11)],
!&gt;
!&gt;  where sigma-min(Zu) is the smallest singular value of the
!&gt;  (2*n1*n2)-by-(2*n1*n2) matrix
!&gt;
!&gt;       Zu = [ kron(In2, A11)  -kron(A22**H, In1) ]
!&gt;            [ kron(In2, B11)  -kron(B22**H, In1) ].
!&gt;
!&gt;  Here, Inx is the identity matrix of size nx and A22**H is the
!&gt;  conjugate transpose of A22. kron(X, Y) is the Kronecker product between
!&gt;  the matrices X and Y.
!&gt;
!&gt;  When DIF(2) is small, small changes in (A, B) can cause large changes
!&gt;  in the deflating subspace. An approximate (asymptotic) bound on the
!&gt;  maximum angular error in the computed deflating subspaces is
!&gt;
!&gt;       EPS * norm((A, B)) / DIF(2),
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal norm of the projectors on the left and right
!&gt;  eigenspaces associated with (A11, B11) may be returned in PL and PR.
!&gt;  They are computed as follows. First we compute L and R so that
!&gt;  P*(A, B)*Q is block diagonal, where
!&gt;
!&gt;       P = ( I -L ) n1           Q = ( I R ) n1
!&gt;           ( 0  I ) n2    and        ( 0 I ) n2
!&gt;             n1 n2                    n1 n2
!&gt;
!&gt;  and (L, R) is the solution to the generalized Sylvester equation
!&gt;
!&gt;       A11*R - L*A22 = -A12
!&gt;       B11*R - L*B22 = -B12
!&gt;
!&gt;  Then PL = (F-norm(L)**2+1)**(-1/2) and PR = (F-norm(R)**2+1)**(-1/2).
!&gt;  An approximate (asymptotic) bound on the average absolute error of
!&gt;  the selected eigenvalues is
!&gt;
!&gt;       EPS * norm((A, B)) / PL.
!&gt;
!&gt;  There are also global error bounds which valid for perturbations up
!&gt;  to a certain restriction:  A lower bound (x) on the smallest
!&gt;  F-norm(E,F) for which an eigenvalue of (A11, B11) may move and
!&gt;  coalesce with an eigenvalue of (A22, B22) under perturbation (E,F),
!&gt;  (i.e. (A + E, B + F), is
!&gt;
!&gt;   x = min(Difu,Difl)/((1/(PL*PL)+1/(PR*PR))**(1/2)+2*max(1/PL,1/PR)).
!&gt;
!&gt;  An approximate bound on x can be computed from DIF(1:2), PL and PR.
!&gt;
!&gt;  If y = ( F-norm(E,F) / x) &lt;= 1, the angles between the perturbed
!&gt;  (L', R') and unperturbed (L, R) left and right deflating subspaces
!&gt;  associated with the selected cluster in the (1,1)-blocks can be
!&gt;  bounded as
!&gt;
!&gt;   max-angle(L, L') &lt;= arctan( y * PL / (1 - y * (1 - PL * PL)**(1/2))
!&gt;   max-angle(R, R') &lt;= arctan( y * PR / (1 - y * (1 - PR * PR)**(1/2))
!&gt;
!&gt;  See LAPACK User's Guide section 4.11 or the following references
!&gt;  for more information.
!&gt;
!&gt;  Note that if the default method for computing the Frobenius-norm-
!&gt;  based estimate DIF is not wanted (see CLATDF), then the parameter
!&gt;  IDIFJB (see below) should be changed from 3 to 4 (routine CLATDF
!&gt;  (IJOB = 2 will be used)). See CTGSYL for more details.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p>
<p>[1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the Generalized Real Schur Form of a Regular Matrix Pair (A, B), in M.S. Moonen et al (eds), Linear Algebra for Large Scale and Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
<br/> [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified Eigenvalues of a Regular Matrix Pair (A, B) and Condition Estimation: Theory, Algorithms and Software, Report UMINF - 94.04, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, 1994. Also as LAPACK Working Note 87. To appear in Numerical Algorithms, 1996.
<br/> [3] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software for Solving the Generalized Sylvester Equation and Estimating the Separation between Regular Matrix Pairs, Report UMINF - 93.23, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, December 1993, Revised April 1994, Also as LAPACK working Note 75. To appear in ACM Trans. on Math. Software, Vol 22, No 1, 1996.</p> <h3>subroutine dtgsen (integer ijob, logical wantq, logical wantz, logical, dimension( * ) select, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) alphar, double precision, dimension( * ) alphai, double precision, dimension( * ) beta, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( ldz, * ) z, integer ldz, integer m, double precision pl, double precision pr, double precision, dimension( * ) dif, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>DTGSEN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTGSEN reorders the generalized real Schur decomposition of a real
!&gt; matrix pair (A, B) (in terms of an orthonormal equivalence trans-
!&gt; formation Q**T * (A, B) * Z), so that a selected cluster of eigenvalues
!&gt; appears in the leading diagonal blocks of the upper quasi-triangular
!&gt; matrix A and the upper triangular B. The leading columns of Q and
!&gt; Z form orthonormal bases of the corresponding left and right eigen-
!&gt; spaces (deflating subspaces). (A, B) must be in generalized real
!&gt; Schur canonical form (as returned by DGGES), i.e. A is block upper
!&gt; triangular with 1-by-1 and 2-by-2 diagonal blocks. B is upper
!&gt; triangular.
!&gt;
!&gt; DTGSEN also computes the generalized eigenvalues
!&gt;
!&gt;             w(j) = (ALPHAR(j) + i*ALPHAI(j))/BETA(j)
!&gt;
!&gt; of the reordered matrix pair (A, B).
!&gt;
!&gt; Optionally, DTGSEN computes the estimates of reciprocal condition
!&gt; numbers for eigenvalues and eigenspaces. These are Difu[(A11,B11),
!&gt; (A22,B22)] and Difl[(A11,B11), (A22,B22)], i.e. the separation(s)
!&gt; between the matrix pairs (A11, B11) and (A22,B22) that correspond to
!&gt; the selected cluster and the eigenvalues outside the cluster, resp.,
!&gt; and norms of  onto left and right eigenspaces w.r.t.
!&gt; the selected cluster in the (1,1)-block.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IJOB</i></p>
<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies whether condition numbers are required for the
!&gt;          cluster of eigenvalues (PL and PR) or the deflating subspaces
!&gt;          (Difu and Difl):
!&gt;           =0: Only reorder w.r.t. SELECT. No extras.
!&gt;           =1: Reciprocal of norms of  onto left and right
!&gt;               eigenspaces w.r.t. the selected cluster (PL and PR).
!&gt;           =2: Upper bounds on Difu and Difl. F-norm-based estimate
!&gt;               (DIF(1:2)).
!&gt;           =3: Estimate of Difu and Difl. 1-norm-based estimate
!&gt;               (DIF(1:2)).
!&gt;               About 5 times as expensive as IJOB = 2.
!&gt;           =4: Compute PL, PR and DIF (i.e. 0, 1 and 2 above): Economic
!&gt;               version to get it all.
!&gt;           =5: Compute PL, PR and DIF (i.e. 0, 1 and 3 above)
!&gt; </pre>
<p><i>WANTQ</i></p>

<pre>!&gt;          WANTQ is LOGICAL
!&gt;          .TRUE. : update the left transformation matrix Q;
!&gt;          .FALSE.: do not update Q.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          .TRUE. : update the right transformation matrix Z;
!&gt;          .FALSE.: do not update Z.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          SELECT specifies the eigenvalues in the selected cluster.
!&gt;          To select a real eigenvalue w(j), SELECT(j) must be set to
!&gt;          .TRUE.. To select a complex conjugate pair of eigenvalues
!&gt;          w(j) and w(j+1), corresponding to a 2-by-2 diagonal block,
!&gt;          either SELECT(j) or SELECT(j+1) or both must be set to
!&gt;          .TRUE.; a complex conjugate pair of eigenvalues must be
!&gt;          either both included in the cluster or both excluded.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension(LDA,N)
!&gt;          On entry, the upper quasi-triangular matrix A, with (A, B) in
!&gt;          generalized real Schur canonical form.
!&gt;          On exit, A is overwritten by the reordered matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension(LDB,N)
!&gt;          On entry, the upper triangular matrix B, with (A, B) in
!&gt;          generalized real Schur canonical form.
!&gt;          On exit, B is overwritten by the reordered matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ALPHAR</i></p>

<pre>!&gt;          ALPHAR is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>ALPHAI</i></p>

<pre>!&gt;          ALPHAI is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION array, dimension (N)
!&gt;
!&gt;          On exit, (ALPHAR(j) + ALPHAI(j)*i)/BETA(j), j=1,...,N, will
!&gt;          be the generalized eigenvalues.  ALPHAR(j) + ALPHAI(j)*i
!&gt;          and BETA(j),j=1,...,N  are the diagonals of the complex Schur
!&gt;          form (S,T) that would result if the 2-by-2 diagonal blocks of
!&gt;          the real generalized Schur form of (A,B) were further reduced
!&gt;          to triangular form using complex unitary transformations.
!&gt;          If ALPHAI(j) is zero, then the j-th eigenvalue is real; if
!&gt;          positive, then the j-th and (j+1)-st eigenvalues are a
!&gt;          complex conjugate pair, with ALPHAI(j+1) negative.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ = .TRUE., Q is an N-by-N matrix.
!&gt;          On exit, Q has been postmultiplied by the left orthogonal
!&gt;          transformation matrix which reorder (A, B); The leading M
!&gt;          columns of Q form orthonormal bases for the specified pair of
!&gt;          left eigenspaces (deflating subspaces).
!&gt;          If WANTQ = .FALSE., Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1;
!&gt;          and if WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ,N)
!&gt;          On entry, if WANTZ = .TRUE., Z is an N-by-N matrix.
!&gt;          On exit, Z has been postmultiplied by the left orthogonal
!&gt;          transformation matrix which reorder (A, B); The leading M
!&gt;          columns of Z form orthonormal bases for the specified pair of
!&gt;          left eigenspaces (deflating subspaces).
!&gt;          If WANTZ = .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1;
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the specified pair of left and right eigen-
!&gt;          spaces (deflating subspaces). 0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>PL</i></p>

<pre>!&gt;          PL is DOUBLE PRECISION
!&gt; </pre>
<p><i>PR</i></p>

<pre>!&gt;          PR is DOUBLE PRECISION
!&gt;
!&gt;          If IJOB = 1, 4 or 5, PL, PR are lower bounds on the
!&gt;          reciprocal of the norm of  onto left and right
!&gt;          eigenspaces with respect to the selected cluster.
!&gt;          0 &lt; PL, PR &lt;= 1.
!&gt;          If M = 0 or M = N, PL = PR  = 1.
!&gt;          If IJOB = 0, 2 or 3, PL and PR are not referenced.
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is DOUBLE PRECISION array, dimension (2).
!&gt;          If IJOB &gt;= 2, DIF(1:2) store the estimates of Difu and Difl.
!&gt;          If IJOB = 2 or 4, DIF(1:2) are F-norm-based upper bounds on
!&gt;          Difu and Difl. If IJOB = 3 or 5, DIF(1:2) are 1-norm-based
!&gt;          estimates of Difu and Difl.
!&gt;          If M = 0 or N, DIF(1:2) = F-norm([A, B]).
!&gt;          If IJOB = 0 or 1, DIF is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;=  4*N+16.
!&gt;          If IJOB = 1, 2 or 4, LWORK &gt;= MAX(4*N+16, 2*M*(N-M)).
!&gt;          If IJOB = 3 or 5, LWORK &gt;= MAX(4*N+16, 4*M*(N-M)).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK. LIWORK &gt;= 1.
!&gt;          If IJOB = 1, 2 or 4, LIWORK &gt;=  N+6.
!&gt;          If IJOB = 3 or 5, LIWORK &gt;= MAX(2*M*(N-M), N+6).
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;            =0: Successful exit.
!&gt;            &lt;0: If INFO = -i, the i-th argument had an illegal value.
!&gt;            =1: Reordering of (A, B) failed because the transformed
!&gt;                matrix pair (A, B) would be too far from generalized
!&gt;                Schur form; the problem is very ill-conditioned.
!&gt;                (A, B) may have been partially reordered.
!&gt;                If requested, 0 is returned in DIF(*), PL and PR.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  DTGSEN first collects the selected eigenvalues by computing
!&gt;  orthogonal U and W that move them to the top left corner of (A, B).
!&gt;  In other words, the selected eigenvalues are the eigenvalues of
!&gt;  (A11, B11) in:
!&gt;
!&gt;              U**T*(A, B)*W = (A11 A12) (B11 B12) n1
!&gt;                              ( 0  A22),( 0  B22) n2
!&gt;                                n1  n2    n1  n2
!&gt;
!&gt;  where N = n1+n2 and U**T means the transpose of U. The first n1 columns
!&gt;  of U and W span the specified pair of left and right eigenspaces
!&gt;  (deflating subspaces) of (A, B).
!&gt;
!&gt;  If (A, B) has been obtained from the generalized real Schur
!&gt;  decomposition of a matrix pair (C, D) = Q*(A, B)*Z**T, then the
!&gt;  reordered generalized real Schur form of (C, D) is given by
!&gt;
!&gt;           (C, D) = (Q*U)*(U**T*(A, B)*W)*(Z*W)**T,
!&gt;
!&gt;  and the first n1 columns of Q*U and Z*W span the corresponding
!&gt;  deflating subspaces of (C, D) (Q and Z store Q*U and Z*W, resp.).
!&gt;
!&gt;  Note that if the selected eigenvalue is sufficiently ill-conditioned,
!&gt;  then its value may differ significantly from its value before
!&gt;  reordering.
!&gt;
!&gt;  The reciprocal condition numbers of the left and right eigenspaces
!&gt;  spanned by the first n1 columns of U and W (or Q*U and Z*W) may
!&gt;  be returned in DIF(1:2), corresponding to Difu and Difl, resp.
!&gt;
!&gt;  The Difu and Difl are defined as:
!&gt;
!&gt;       Difu[(A11, B11), (A22, B22)] = sigma-min( Zu )
!&gt;  and
!&gt;       Difl[(A11, B11), (A22, B22)] = Difu[(A22, B22), (A11, B11)],
!&gt;
!&gt;  where sigma-min(Zu) is the smallest singular value of the
!&gt;  (2*n1*n2)-by-(2*n1*n2) matrix
!&gt;
!&gt;       Zu = [ kron(In2, A11)  -kron(A22**T, In1) ]
!&gt;            [ kron(In2, B11)  -kron(B22**T, In1) ].
!&gt;
!&gt;  Here, Inx is the identity matrix of size nx and A22**T is the
!&gt;  transpose of A22. kron(X, Y) is the Kronecker product between
!&gt;  the matrices X and Y.
!&gt;
!&gt;  When DIF(2) is small, small changes in (A, B) can cause large changes
!&gt;  in the deflating subspace. An approximate (asymptotic) bound on the
!&gt;  maximum angular error in the computed deflating subspaces is
!&gt;
!&gt;       EPS * norm((A, B)) / DIF(2),
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal norm of the projectors on the left and right
!&gt;  eigenspaces associated with (A11, B11) may be returned in PL and PR.
!&gt;  They are computed as follows. First we compute L and R so that
!&gt;  P*(A, B)*Q is block diagonal, where
!&gt;
!&gt;       P = ( I -L ) n1           Q = ( I R ) n1
!&gt;           ( 0  I ) n2    and        ( 0 I ) n2
!&gt;             n1 n2                    n1 n2
!&gt;
!&gt;  and (L, R) is the solution to the generalized Sylvester equation
!&gt;
!&gt;       A11*R - L*A22 = -A12
!&gt;       B11*R - L*B22 = -B12
!&gt;
!&gt;  Then PL = (F-norm(L)**2+1)**(-1/2) and PR = (F-norm(R)**2+1)**(-1/2).
!&gt;  An approximate (asymptotic) bound on the average absolute error of
!&gt;  the selected eigenvalues is
!&gt;
!&gt;       EPS * norm((A, B)) / PL.
!&gt;
!&gt;  There are also global error bounds which valid for perturbations up
!&gt;  to a certain restriction:  A lower bound (x) on the smallest
!&gt;  F-norm(E,F) for which an eigenvalue of (A11, B11) may move and
!&gt;  coalesce with an eigenvalue of (A22, B22) under perturbation (E,F),
!&gt;  (i.e. (A + E, B + F), is
!&gt;
!&gt;   x = min(Difu,Difl)/((1/(PL*PL)+1/(PR*PR))**(1/2)+2*max(1/PL,1/PR)).
!&gt;
!&gt;  An approximate bound on x can be computed from DIF(1:2), PL and PR.
!&gt;
!&gt;  If y = ( F-norm(E,F) / x) &lt;= 1, the angles between the perturbed
!&gt;  (L', R') and unperturbed (L, R) left and right deflating subspaces
!&gt;  associated with the selected cluster in the (1,1)-blocks can be
!&gt;  bounded as
!&gt;
!&gt;   max-angle(L, L') &lt;= arctan( y * PL / (1 - y * (1 - PL * PL)**(1/2))
!&gt;   max-angle(R, R') &lt;= arctan( y * PR / (1 - y * (1 - PR * PR)**(1/2))
!&gt;
!&gt;  See LAPACK User's Guide section 4.11 or the following references
!&gt;  for more information.
!&gt;
!&gt;  Note that if the default method for computing the Frobenius-norm-
!&gt;  based estimate DIF is not wanted (see DLATDF), then the parameter
!&gt;  IDIFJB (see below) should be changed from 3 to 4 (routine DLATDF
!&gt;  (IJOB = 2 will be used)). See DTGSYL for more details.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;  [1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the
!&gt;      Generalized Real Schur Form of a Regular Matrix Pair (A, B), in
!&gt;      M.S. Moonen et al (eds), Linear Algebra for Large Scale and
!&gt;      Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
!&gt;
!&gt;  [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified
!&gt;      Eigenvalues of a Regular Matrix Pair (A, B) and Condition
!&gt;      Estimation: Theory, Algorithms and Software,
!&gt;      Report UMINF - 94.04, Department of Computing Science, Umea
!&gt;      University, S-901 87 Umea, Sweden, 1994. Also as LAPACK Working
!&gt;      Note 87. To appear in Numerical Algorithms, 1996.
!&gt;
!&gt;  [3] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software
!&gt;      for Solving the Generalized Sylvester Equation and Estimating the
!&gt;      Separation between Regular Matrix Pairs, Report UMINF - 93.23,
!&gt;      Department of Computing Science, Umea University, S-901 87 Umea,
!&gt;      Sweden, December 1993, Revised April 1994, Also as LAPACK Working
!&gt;      Note 75. To appear in ACM Trans. on Math. Software, Vol 22, No 1,
!&gt;      1996.
!&gt; </pre> <h3>subroutine stgsen (integer ijob, logical wantq, logical wantz, logical, dimension( * ) select, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) alphar, real, dimension( * ) alphai, real, dimension( * ) beta, real, dimension( ldq, * ) q, integer ldq, real, dimension( ldz, * ) z, integer ldz, integer m, real pl, real pr, real, dimension( * ) dif, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>STGSEN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STGSEN reorders the generalized real Schur decomposition of a real
!&gt; matrix pair (A, B) (in terms of an orthonormal equivalence trans-
!&gt; formation Q**T * (A, B) * Z), so that a selected cluster of eigenvalues
!&gt; appears in the leading diagonal blocks of the upper quasi-triangular
!&gt; matrix A and the upper triangular B. The leading columns of Q and
!&gt; Z form orthonormal bases of the corresponding left and right eigen-
!&gt; spaces (deflating subspaces). (A, B) must be in generalized real
!&gt; Schur canonical form (as returned by SGGES), i.e. A is block upper
!&gt; triangular with 1-by-1 and 2-by-2 diagonal blocks. B is upper
!&gt; triangular.
!&gt;
!&gt; STGSEN also computes the generalized eigenvalues
!&gt;
!&gt;             w(j) = (ALPHAR(j) + i*ALPHAI(j))/BETA(j)
!&gt;
!&gt; of the reordered matrix pair (A, B).
!&gt;
!&gt; Optionally, STGSEN computes the estimates of reciprocal condition
!&gt; numbers for eigenvalues and eigenspaces. These are Difu[(A11,B11),
!&gt; (A22,B22)] and Difl[(A11,B11), (A22,B22)], i.e. the separation(s)
!&gt; between the matrix pairs (A11, B11) and (A22,B22) that correspond to
!&gt; the selected cluster and the eigenvalues outside the cluster, resp.,
!&gt; and norms of  onto left and right eigenspaces w.r.t.
!&gt; the selected cluster in the (1,1)-block.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IJOB</i></p>
<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies whether condition numbers are required for the
!&gt;          cluster of eigenvalues (PL and PR) or the deflating subspaces
!&gt;          (Difu and Difl):
!&gt;           =0: Only reorder w.r.t. SELECT. No extras.
!&gt;           =1: Reciprocal of norms of  onto left and right
!&gt;               eigenspaces w.r.t. the selected cluster (PL and PR).
!&gt;           =2: Upper bounds on Difu and Difl. F-norm-based estimate
!&gt;               (DIF(1:2)).
!&gt;           =3: Estimate of Difu and Difl. 1-norm-based estimate
!&gt;               (DIF(1:2)).
!&gt;               About 5 times as expensive as IJOB = 2.
!&gt;           =4: Compute PL, PR and DIF (i.e. 0, 1 and 2 above): Economic
!&gt;               version to get it all.
!&gt;           =5: Compute PL, PR and DIF (i.e. 0, 1 and 3 above)
!&gt; </pre>
<p><i>WANTQ</i></p>

<pre>!&gt;          WANTQ is LOGICAL
!&gt;          .TRUE. : update the left transformation matrix Q;
!&gt;          .FALSE.: do not update Q.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          .TRUE. : update the right transformation matrix Z;
!&gt;          .FALSE.: do not update Z.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          SELECT specifies the eigenvalues in the selected cluster.
!&gt;          To select a real eigenvalue w(j), SELECT(j) must be set to
!&gt;          .TRUE.. To select a complex conjugate pair of eigenvalues
!&gt;          w(j) and w(j+1), corresponding to a 2-by-2 diagonal block,
!&gt;          either SELECT(j) or SELECT(j+1) or both must be set to
!&gt;          .TRUE.; a complex conjugate pair of eigenvalues must be
!&gt;          either both included in the cluster or both excluded.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension(LDA,N)
!&gt;          On entry, the upper quasi-triangular matrix A, with (A, B) in
!&gt;          generalized real Schur canonical form.
!&gt;          On exit, A is overwritten by the reordered matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension(LDB,N)
!&gt;          On entry, the upper triangular matrix B, with (A, B) in
!&gt;          generalized real Schur canonical form.
!&gt;          On exit, B is overwritten by the reordered matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ALPHAR</i></p>

<pre>!&gt;          ALPHAR is REAL array, dimension (N)
!&gt; </pre>
<p><i>ALPHAI</i></p>

<pre>!&gt;          ALPHAI is REAL array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL array, dimension (N)
!&gt;
!&gt;          On exit, (ALPHAR(j) + ALPHAI(j)*i)/BETA(j), j=1,...,N, will
!&gt;          be the generalized eigenvalues.  ALPHAR(j) + ALPHAI(j)*i
!&gt;          and BETA(j),j=1,...,N  are the diagonals of the complex Schur
!&gt;          form (S,T) that would result if the 2-by-2 diagonal blocks of
!&gt;          the real generalized Schur form of (A,B) were further reduced
!&gt;          to triangular form using complex unitary transformations.
!&gt;          If ALPHAI(j) is zero, then the j-th eigenvalue is real; if
!&gt;          positive, then the j-th and (j+1)-st eigenvalues are a
!&gt;          complex conjugate pair, with ALPHAI(j+1) negative.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ = .TRUE., Q is an N-by-N matrix.
!&gt;          On exit, Q has been postmultiplied by the left orthogonal
!&gt;          transformation matrix which reorder (A, B); The leading M
!&gt;          columns of Q form orthonormal bases for the specified pair of
!&gt;          left eigenspaces (deflating subspaces).
!&gt;          If WANTQ = .FALSE., Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1;
!&gt;          and if WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ,N)
!&gt;          On entry, if WANTZ = .TRUE., Z is an N-by-N matrix.
!&gt;          On exit, Z has been postmultiplied by the left orthogonal
!&gt;          transformation matrix which reorder (A, B); The leading M
!&gt;          columns of Z form orthonormal bases for the specified pair of
!&gt;          left eigenspaces (deflating subspaces).
!&gt;          If WANTZ = .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1;
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the specified pair of left and right eigen-
!&gt;          spaces (deflating subspaces). 0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>PL</i></p>

<pre>!&gt;          PL is REAL
!&gt; </pre>
<p><i>PR</i></p>

<pre>!&gt;          PR is REAL
!&gt;
!&gt;          If IJOB = 1, 4 or 5, PL, PR are lower bounds on the
!&gt;          reciprocal of the norm of  onto left and right
!&gt;          eigenspaces with respect to the selected cluster.
!&gt;          0 &lt; PL, PR &lt;= 1.
!&gt;          If M = 0 or M = N, PL = PR  = 1.
!&gt;          If IJOB = 0, 2 or 3, PL and PR are not referenced.
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is REAL array, dimension (2).
!&gt;          If IJOB &gt;= 2, DIF(1:2) store the estimates of Difu and Difl.
!&gt;          If IJOB = 2 or 4, DIF(1:2) are F-norm-based upper bounds on
!&gt;          Difu and Difl. If IJOB = 3 or 5, DIF(1:2) are 1-norm-based
!&gt;          estimates of Difu and Difl.
!&gt;          If M = 0 or N, DIF(1:2) = F-norm([A, B]).
!&gt;          If IJOB = 0 or 1, DIF is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;=  4*N+16.
!&gt;          If IJOB = 1, 2 or 4, LWORK &gt;= MAX(4*N+16, 2*M*(N-M)).
!&gt;          If IJOB = 3 or 5, LWORK &gt;= MAX(4*N+16, 4*M*(N-M)).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK. LIWORK &gt;= 1.
!&gt;          If IJOB = 1, 2 or 4, LIWORK &gt;=  N+6.
!&gt;          If IJOB = 3 or 5, LIWORK &gt;= MAX(2*M*(N-M), N+6).
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;            =0: Successful exit.
!&gt;            &lt;0: If INFO = -i, the i-th argument had an illegal value.
!&gt;            =1: Reordering of (A, B) failed because the transformed
!&gt;                matrix pair (A, B) would be too far from generalized
!&gt;                Schur form; the problem is very ill-conditioned.
!&gt;                (A, B) may have been partially reordered.
!&gt;                If requested, 0 is returned in DIF(*), PL and PR.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  STGSEN first collects the selected eigenvalues by computing
!&gt;  orthogonal U and W that move them to the top left corner of (A, B).
!&gt;  In other words, the selected eigenvalues are the eigenvalues of
!&gt;  (A11, B11) in:
!&gt;
!&gt;              U**T*(A, B)*W = (A11 A12) (B11 B12) n1
!&gt;                              ( 0  A22),( 0  B22) n2
!&gt;                                n1  n2    n1  n2
!&gt;
!&gt;  where N = n1+n2 and U**T means the transpose of U. The first n1 columns
!&gt;  of U and W span the specified pair of left and right eigenspaces
!&gt;  (deflating subspaces) of (A, B).
!&gt;
!&gt;  If (A, B) has been obtained from the generalized real Schur
!&gt;  decomposition of a matrix pair (C, D) = Q*(A, B)*Z**T, then the
!&gt;  reordered generalized real Schur form of (C, D) is given by
!&gt;
!&gt;           (C, D) = (Q*U)*(U**T*(A, B)*W)*(Z*W)**T,
!&gt;
!&gt;  and the first n1 columns of Q*U and Z*W span the corresponding
!&gt;  deflating subspaces of (C, D) (Q and Z store Q*U and Z*W, resp.).
!&gt;
!&gt;  Note that if the selected eigenvalue is sufficiently ill-conditioned,
!&gt;  then its value may differ significantly from its value before
!&gt;  reordering.
!&gt;
!&gt;  The reciprocal condition numbers of the left and right eigenspaces
!&gt;  spanned by the first n1 columns of U and W (or Q*U and Z*W) may
!&gt;  be returned in DIF(1:2), corresponding to Difu and Difl, resp.
!&gt;
!&gt;  The Difu and Difl are defined as:
!&gt;
!&gt;       Difu[(A11, B11), (A22, B22)] = sigma-min( Zu )
!&gt;  and
!&gt;       Difl[(A11, B11), (A22, B22)] = Difu[(A22, B22), (A11, B11)],
!&gt;
!&gt;  where sigma-min(Zu) is the smallest singular value of the
!&gt;  (2*n1*n2)-by-(2*n1*n2) matrix
!&gt;
!&gt;       Zu = [ kron(In2, A11)  -kron(A22**T, In1) ]
!&gt;            [ kron(In2, B11)  -kron(B22**T, In1) ].
!&gt;
!&gt;  Here, Inx is the identity matrix of size nx and A22**T is the
!&gt;  transpose of A22. kron(X, Y) is the Kronecker product between
!&gt;  the matrices X and Y.
!&gt;
!&gt;  When DIF(2) is small, small changes in (A, B) can cause large changes
!&gt;  in the deflating subspace. An approximate (asymptotic) bound on the
!&gt;  maximum angular error in the computed deflating subspaces is
!&gt;
!&gt;       EPS * norm((A, B)) / DIF(2),
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal norm of the projectors on the left and right
!&gt;  eigenspaces associated with (A11, B11) may be returned in PL and PR.
!&gt;  They are computed as follows. First we compute L and R so that
!&gt;  P*(A, B)*Q is block diagonal, where
!&gt;
!&gt;       P = ( I -L ) n1           Q = ( I R ) n1
!&gt;           ( 0  I ) n2    and        ( 0 I ) n2
!&gt;             n1 n2                    n1 n2
!&gt;
!&gt;  and (L, R) is the solution to the generalized Sylvester equation
!&gt;
!&gt;       A11*R - L*A22 = -A12
!&gt;       B11*R - L*B22 = -B12
!&gt;
!&gt;  Then PL = (F-norm(L)**2+1)**(-1/2) and PR = (F-norm(R)**2+1)**(-1/2).
!&gt;  An approximate (asymptotic) bound on the average absolute error of
!&gt;  the selected eigenvalues is
!&gt;
!&gt;       EPS * norm((A, B)) / PL.
!&gt;
!&gt;  There are also global error bounds which valid for perturbations up
!&gt;  to a certain restriction:  A lower bound (x) on the smallest
!&gt;  F-norm(E,F) for which an eigenvalue of (A11, B11) may move and
!&gt;  coalesce with an eigenvalue of (A22, B22) under perturbation (E,F),
!&gt;  (i.e. (A + E, B + F), is
!&gt;
!&gt;   x = min(Difu,Difl)/((1/(PL*PL)+1/(PR*PR))**(1/2)+2*max(1/PL,1/PR)).
!&gt;
!&gt;  An approximate bound on x can be computed from DIF(1:2), PL and PR.
!&gt;
!&gt;  If y = ( F-norm(E,F) / x) &lt;= 1, the angles between the perturbed
!&gt;  (L', R') and unperturbed (L, R) left and right deflating subspaces
!&gt;  associated with the selected cluster in the (1,1)-blocks can be
!&gt;  bounded as
!&gt;
!&gt;   max-angle(L, L') &lt;= arctan( y * PL / (1 - y * (1 - PL * PL)**(1/2))
!&gt;   max-angle(R, R') &lt;= arctan( y * PR / (1 - y * (1 - PR * PR)**(1/2))
!&gt;
!&gt;  See LAPACK User's Guide section 4.11 or the following references
!&gt;  for more information.
!&gt;
!&gt;  Note that if the default method for computing the Frobenius-norm-
!&gt;  based estimate DIF is not wanted (see SLATDF), then the parameter
!&gt;  IDIFJB (see below) should be changed from 3 to 4 (routine SLATDF
!&gt;  (IJOB = 2 will be used)). See STGSYL for more details.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;  [1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the
!&gt;      Generalized Real Schur Form of a Regular Matrix Pair (A, B), in
!&gt;      M.S. Moonen et al (eds), Linear Algebra for Large Scale and
!&gt;      Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
!&gt;
!&gt;  [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified
!&gt;      Eigenvalues of a Regular Matrix Pair (A, B) and Condition
!&gt;      Estimation: Theory, Algorithms and Software,
!&gt;      Report UMINF - 94.04, Department of Computing Science, Umea
!&gt;      University, S-901 87 Umea, Sweden, 1994. Also as LAPACK Working
!&gt;      Note 87. To appear in Numerical Algorithms, 1996.
!&gt;
!&gt;  [3] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software
!&gt;      for Solving the Generalized Sylvester Equation and Estimating the
!&gt;      Separation between Regular Matrix Pairs, Report UMINF - 93.23,
!&gt;      Department of Computing Science, Umea University, S-901 87 Umea,
!&gt;      Sweden, December 1993, Revised April 1994, Also as LAPACK Working
!&gt;      Note 75. To appear in ACM Trans. on Math. Software, Vol 22, No 1,
!&gt;      1996.
!&gt; </pre> <h3>subroutine ztgsen (integer ijob, logical wantq, logical wantz, logical, dimension( * ) select, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) alpha, complex*16, dimension( * ) beta, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( ldz, * ) z, integer ldz, integer m, double precision pl, double precision pr, double precision, dimension( * ) dif, complex*16, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>ZTGSEN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTGSEN reorders the generalized Schur decomposition of a complex
!&gt; matrix pair (A, B) (in terms of an unitary equivalence trans-
!&gt; formation Q**H * (A, B) * Z), so that a selected cluster of eigenvalues
!&gt; appears in the leading diagonal blocks of the pair (A,B). The leading
!&gt; columns of Q and Z form unitary bases of the corresponding left and
!&gt; right eigenspaces (deflating subspaces). (A, B) must be in
!&gt; generalized Schur canonical form, that is, A and B are both upper
!&gt; triangular.
!&gt;
!&gt; ZTGSEN also computes the generalized eigenvalues
!&gt;
!&gt;          w(j)= ALPHA(j) / BETA(j)
!&gt;
!&gt; of the reordered matrix pair (A, B).
!&gt;
!&gt; Optionally, the routine computes estimates of reciprocal condition
!&gt; numbers for eigenvalues and eigenspaces. These are Difu[(A11,B11),
!&gt; (A22,B22)] and Difl[(A11,B11), (A22,B22)], i.e. the separation(s)
!&gt; between the matrix pairs (A11, B11) and (A22,B22) that correspond to
!&gt; the selected cluster and the eigenvalues outside the cluster, resp.,
!&gt; and norms of  onto left and right eigenspaces w.r.t.
!&gt; the selected cluster in the (1,1)-block.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IJOB</i></p>
<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies whether condition numbers are required for the
!&gt;          cluster of eigenvalues (PL and PR) or the deflating subspaces
!&gt;          (Difu and Difl):
!&gt;           =0: Only reorder w.r.t. SELECT. No extras.
!&gt;           =1: Reciprocal of norms of  onto left and right
!&gt;               eigenspaces w.r.t. the selected cluster (PL and PR).
!&gt;           =2: Upper bounds on Difu and Difl. F-norm-based estimate
!&gt;               (DIF(1:2)).
!&gt;           =3: Estimate of Difu and Difl. 1-norm-based estimate
!&gt;               (DIF(1:2)).
!&gt;               About 5 times as expensive as IJOB = 2.
!&gt;           =4: Compute PL, PR and DIF (i.e. 0, 1 and 2 above): Economic
!&gt;               version to get it all.
!&gt;           =5: Compute PL, PR and DIF (i.e. 0, 1 and 3 above)
!&gt; </pre>
<p><i>WANTQ</i></p>

<pre>!&gt;          WANTQ is LOGICAL
!&gt;          .TRUE. : update the left transformation matrix Q;
!&gt;          .FALSE.: do not update Q.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          .TRUE. : update the right transformation matrix Z;
!&gt;          .FALSE.: do not update Z.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          SELECT specifies the eigenvalues in the selected cluster. To
!&gt;          select an eigenvalue w(j), SELECT(j) must be set to
!&gt;          .TRUE..
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension(LDA,N)
!&gt;          On entry, the upper triangular matrix A, in generalized
!&gt;          Schur canonical form.
!&gt;          On exit, A is overwritten by the reordered matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension(LDB,N)
!&gt;          On entry, the upper triangular matrix B, in generalized
!&gt;          Schur canonical form.
!&gt;          On exit, B is overwritten by the reordered matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16 array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16 array, dimension (N)
!&gt;
!&gt;          The diagonal elements of A and B, respectively,
!&gt;          when the pair (A,B) has been reduced to generalized Schur
!&gt;          form.  ALPHA(i)/BETA(i) i=1,...,N are the generalized
!&gt;          eigenvalues.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ = .TRUE., Q is an N-by-N matrix.
!&gt;          On exit, Q has been postmultiplied by the left unitary
!&gt;          transformation matrix which reorder (A, B); The leading M
!&gt;          columns of Q form orthonormal bases for the specified pair of
!&gt;          left eigenspaces (deflating subspaces).
!&gt;          If WANTQ = .FALSE., Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= 1.
!&gt;          If WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ,N)
!&gt;          On entry, if WANTZ = .TRUE., Z is an N-by-N matrix.
!&gt;          On exit, Z has been postmultiplied by the left unitary
!&gt;          transformation matrix which reorder (A, B); The leading M
!&gt;          columns of Z form orthonormal bases for the specified pair of
!&gt;          left eigenspaces (deflating subspaces).
!&gt;          If WANTZ = .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1.
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the specified pair of left and right
!&gt;          eigenspaces, (deflating subspaces) 0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>PL</i></p>

<pre>!&gt;          PL is DOUBLE PRECISION
!&gt; </pre>
<p><i>PR</i></p>

<pre>!&gt;          PR is DOUBLE PRECISION
!&gt;
!&gt;          If IJOB = 1, 4 or 5, PL, PR are lower bounds on the
!&gt;          reciprocal  of the norm of  onto left and right
!&gt;          eigenspace with respect to the selected cluster.
!&gt;          0 &lt; PL, PR &lt;= 1.
!&gt;          If M = 0 or M = N, PL = PR  = 1.
!&gt;          If IJOB = 0, 2 or 3 PL, PR are not referenced.
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is DOUBLE PRECISION array, dimension (2).
!&gt;          If IJOB &gt;= 2, DIF(1:2) store the estimates of Difu and Difl.
!&gt;          If IJOB = 2 or 4, DIF(1:2) are F-norm-based upper bounds on
!&gt;          Difu and Difl. If IJOB = 3 or 5, DIF(1:2) are 1-norm-based
!&gt;          estimates of Difu and Difl, computed using reversed
!&gt;          communication with ZLACN2.
!&gt;          If M = 0 or N, DIF(1:2) = F-norm([A, B]).
!&gt;          If IJOB = 0 or 1, DIF is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;=  1
!&gt;          If IJOB = 1, 2 or 4, LWORK &gt;=  2*M*(N-M)
!&gt;          If IJOB = 3 or 5, LWORK &gt;=  4*M*(N-M)
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK. LIWORK &gt;= 1.
!&gt;          If IJOB = 1, 2 or 4, LIWORK &gt;=  N+2;
!&gt;          If IJOB = 3 or 5, LIWORK &gt;= MAX(N+2, 2*M*(N-M));
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;            =0: Successful exit.
!&gt;            &lt;0: If INFO = -i, the i-th argument had an illegal value.
!&gt;            =1: Reordering of (A, B) failed because the transformed
!&gt;                matrix pair (A, B) would be too far from generalized
!&gt;                Schur form; the problem is very ill-conditioned.
!&gt;                (A, B) may have been partially reordered.
!&gt;                If requested, 0 is returned in DIF(*), PL and PR.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  ZTGSEN first collects the selected eigenvalues by computing unitary
!&gt;  U and W that move them to the top left corner of (A, B). In other
!&gt;  words, the selected eigenvalues are the eigenvalues of (A11, B11) in
!&gt;
!&gt;              U**H*(A, B)*W = (A11 A12) (B11 B12) n1
!&gt;                              ( 0  A22),( 0  B22) n2
!&gt;                                n1  n2    n1  n2
!&gt;
!&gt;  where N = n1+n2 and U**H means the conjugate transpose of U. The first
!&gt;  n1 columns of U and W span the specified pair of left and right
!&gt;  eigenspaces (deflating subspaces) of (A, B).
!&gt;
!&gt;  If (A, B) has been obtained from the generalized real Schur
!&gt;  decomposition of a matrix pair (C, D) = Q*(A, B)*Z**H, then the
!&gt;  reordered generalized Schur form of (C, D) is given by
!&gt;
!&gt;           (C, D) = (Q*U)*(U**H *(A, B)*W)*(Z*W)**H,
!&gt;
!&gt;  and the first n1 columns of Q*U and Z*W span the corresponding
!&gt;  deflating subspaces of (C, D) (Q and Z store Q*U and Z*W, resp.).
!&gt;
!&gt;  Note that if the selected eigenvalue is sufficiently ill-conditioned,
!&gt;  then its value may differ significantly from its value before
!&gt;  reordering.
!&gt;
!&gt;  The reciprocal condition numbers of the left and right eigenspaces
!&gt;  spanned by the first n1 columns of U and W (or Q*U and Z*W) may
!&gt;  be returned in DIF(1:2), corresponding to Difu and Difl, resp.
!&gt;
!&gt;  The Difu and Difl are defined as:
!&gt;
!&gt;       Difu[(A11, B11), (A22, B22)] = sigma-min( Zu )
!&gt;  and
!&gt;       Difl[(A11, B11), (A22, B22)] = Difu[(A22, B22), (A11, B11)],
!&gt;
!&gt;  where sigma-min(Zu) is the smallest singular value of the
!&gt;  (2*n1*n2)-by-(2*n1*n2) matrix
!&gt;
!&gt;       Zu = [ kron(In2, A11)  -kron(A22**H, In1) ]
!&gt;            [ kron(In2, B11)  -kron(B22**H, In1) ].
!&gt;
!&gt;  Here, Inx is the identity matrix of size nx and A22**H is the
!&gt;  conjugate transpose of A22. kron(X, Y) is the Kronecker product between
!&gt;  the matrices X and Y.
!&gt;
!&gt;  When DIF(2) is small, small changes in (A, B) can cause large changes
!&gt;  in the deflating subspace. An approximate (asymptotic) bound on the
!&gt;  maximum angular error in the computed deflating subspaces is
!&gt;
!&gt;       EPS * norm((A, B)) / DIF(2),
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal norm of the projectors on the left and right
!&gt;  eigenspaces associated with (A11, B11) may be returned in PL and PR.
!&gt;  They are computed as follows. First we compute L and R so that
!&gt;  P*(A, B)*Q is block diagonal, where
!&gt;
!&gt;       P = ( I -L ) n1           Q = ( I R ) n1
!&gt;           ( 0  I ) n2    and        ( 0 I ) n2
!&gt;             n1 n2                    n1 n2
!&gt;
!&gt;  and (L, R) is the solution to the generalized Sylvester equation
!&gt;
!&gt;       A11*R - L*A22 = -A12
!&gt;       B11*R - L*B22 = -B12
!&gt;
!&gt;  Then PL = (F-norm(L)**2+1)**(-1/2) and PR = (F-norm(R)**2+1)**(-1/2).
!&gt;  An approximate (asymptotic) bound on the average absolute error of
!&gt;  the selected eigenvalues is
!&gt;
!&gt;       EPS * norm((A, B)) / PL.
!&gt;
!&gt;  There are also global error bounds which valid for perturbations up
!&gt;  to a certain restriction:  A lower bound (x) on the smallest
!&gt;  F-norm(E,F) for which an eigenvalue of (A11, B11) may move and
!&gt;  coalesce with an eigenvalue of (A22, B22) under perturbation (E,F),
!&gt;  (i.e. (A + E, B + F), is
!&gt;
!&gt;   x = min(Difu,Difl)/((1/(PL*PL)+1/(PR*PR))**(1/2)+2*max(1/PL,1/PR)).
!&gt;
!&gt;  An approximate bound on x can be computed from DIF(1:2), PL and PR.
!&gt;
!&gt;  If y = ( F-norm(E,F) / x) &lt;= 1, the angles between the perturbed
!&gt;  (L', R') and unperturbed (L, R) left and right deflating subspaces
!&gt;  associated with the selected cluster in the (1,1)-blocks can be
!&gt;  bounded as
!&gt;
!&gt;   max-angle(L, L') &lt;= arctan( y * PL / (1 - y * (1 - PL * PL)**(1/2))
!&gt;   max-angle(R, R') &lt;= arctan( y * PR / (1 - y * (1 - PR * PR)**(1/2))
!&gt;
!&gt;  See LAPACK User's Guide section 4.11 or the following references
!&gt;  for more information.
!&gt;
!&gt;  Note that if the default method for computing the Frobenius-norm-
!&gt;  based estimate DIF is not wanted (see ZLATDF), then the parameter
!&gt;  IDIFJB (see below) should be changed from 3 to 4 (routine ZLATDF
!&gt;  (IJOB = 2 will be used)). See ZTGSYL for more details.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p>
<p>[1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the Generalized Real Schur Form of a Regular Matrix Pair (A, B), in M.S. Moonen et al (eds), Linear Algebra for Large Scale and Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
<br/> [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified Eigenvalues of a Regular Matrix Pair (A, B) and Condition Estimation: Theory, Algorithms and Software, Report UMINF - 94.04, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, 1994. Also as LAPACK Working Note 87. To appear in Numerical Algorithms, 1996.
<br/> [3] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software for Solving the Generalized Sylvester Equation and Estimating the Separation between Regular Matrix Pairs, Report UMINF - 93.23, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, December 1993, Revised April 1994, Also as LAPACK working Note 75. To appear in ACM Trans. on Math. Software, Vol 22, No 1, 1996.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
