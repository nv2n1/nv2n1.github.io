---
title: "tgsy2(3)"
name: "tgsy2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tgsy2/"
description: "tgsy2 – tgsy2: Sylvester equation panel (?)"
---

<p>tgsy2 – tgsy2: Sylvester equation panel (?)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctgsy2 (trans, ijob, m, n, a, lda, b, ldb, c, ldc, d, ldd, e, lde, f, ldf, scale, rdsum, rdscal, info) CTGSY2 solves the generalized Sylvester equation (unblocked algorithm). subroutine dtgsy2 (trans, ijob, m, n, a, lda, b, ldb, c, ldc, d, ldd, e, lde, f, ldf, scale, rdsum, rdscal, iwork, pq, info) DTGSY2 solves the generalized Sylvester equation (unblocked algorithm). subroutine stgsy2 (trans, ijob, m, n, a, lda, b, ldb, c, ldc, d, ldd, e, lde, f, ldf, scale, rdsum, rdscal, iwork, pq, info) STGSY2 solves the generalized Sylvester equation (unblocked algorithm). subroutine ztgsy2 (trans, ijob, m, n, a, lda, b, ldb, c, ldc, d, ldd, e, lde, f, ldf, scale, rdsum, rdscal, info) ZTGSY2 solves the generalized Sylvester equation (unblocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine ctgsy2 (character trans, integer ijob, integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( ldd, * ) d, integer ldd, complex, dimension( lde, * ) e, integer lde, complex, dimension( ldf, * ) f, integer ldf, real scale, real rdsum, real rdscal, integer info)</h3>
<p><b>CTGSY2</b> solves the generalized Sylvester equation (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTGSY2 solves the generalized Sylvester equation
!&gt;
!&gt;             A * R - L * B = scale *  C               (1)
!&gt;             D * R - L * E = scale * F
!&gt;
!&gt; using Level 1 and 2 BLAS, where R and L are unknown M-by-N matrices,
!&gt; (A, D), (B, E) and (C, F) are given matrix pairs of size M-by-M,
!&gt; N-by-N and M-by-N, respectively. A, B, D and E are upper triangular
!&gt; (i.e., (A,D) and (B,E) in generalized Schur form).
!&gt;
!&gt; The solution (R, L) overwrites (C, F). 0 &lt;= SCALE &lt;= 1 is an output
!&gt; scaling factor chosen to avoid overflow.
!&gt;
!&gt; In matrix notation solving equation (1) corresponds to solve
!&gt; Zx = scale * b, where Z is defined as
!&gt;
!&gt;        Z = [ kron(In, A)  -kron(B**H, Im) ]             (2)
!&gt;            [ kron(In, D)  -kron(E**H, Im) ],
!&gt;
!&gt; Ik is the identity matrix of size k and X**H is the transpose of X.
!&gt; kron(X, Y) is the Kronecker product between the matrices X and Y.
!&gt;
!&gt; If TRANS = 'C', y in the conjugate transposed system Z**H*y = scale*b
!&gt; is solved for, which is equivalent to solve for R and L in
!&gt;
!&gt;             A**H * R  + D**H * L   = scale * C           (3)
!&gt;             R  * B**H + L  * E**H  = scale * -F
!&gt;
!&gt; This case is used to compute an estimate of Dif[(A, D), (B, E)] =
!&gt; = sigma_min(Z) using reverse communication with CLACON.
!&gt;
!&gt; CTGSY2 also (IJOB &gt;= 1) contributes to the computation in CTGSYL
!&gt; of an upper bound on the separation between to matrix pairs. Then
!&gt; the input (A, D), (B, E) are sub-pencils of two matrix pairs in
!&gt; CTGSYL.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': solve the generalized Sylvester equation (1).
!&gt;          = 'T': solve the 'transposed' system (3).
!&gt; </pre>
<p><i>IJOB</i></p>

<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies what kind of functionality to be performed.
!&gt;          = 0: solve (1) only.
!&gt;          = 1: A contribution from this subsystem to a Frobenius
!&gt;               norm-based estimate of the separation between two matrix
!&gt;               pairs is computed. (look ahead strategy is used).
!&gt;          = 2: A contribution from this subsystem to a Frobenius
!&gt;               norm-based estimate of the separation between two matrix
!&gt;               pairs is computed. (SGECON on sub-systems is used.)
!&gt;          Not referenced if TRANS = 'T'.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          On entry, M specifies the order of A and D, and the row
!&gt;          dimension of C, F, R and L.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          On entry, N specifies the order of B and E, and the column
!&gt;          dimension of C, F, R and L.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, M)
!&gt;          On entry, A contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the matrix A. LDA &gt;= max(1, M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB, N)
!&gt;          On entry, B contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the matrix B. LDB &gt;= max(1, N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC, N)
!&gt;          On entry, C contains the right-hand-side of the first matrix
!&gt;          equation in (1).
!&gt;          On exit, if IJOB = 0, C has been overwritten by the solution
!&gt;          R.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the matrix C. LDC &gt;= max(1, M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (LDD, M)
!&gt;          On entry, D contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDD</i></p>

<pre>!&gt;          LDD is INTEGER
!&gt;          The leading dimension of the matrix D. LDD &gt;= max(1, M).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (LDE, N)
!&gt;          On entry, E contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDE</i></p>

<pre>!&gt;          LDE is INTEGER
!&gt;          The leading dimension of the matrix E. LDE &gt;= max(1, N).
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is COMPLEX array, dimension (LDF, N)
!&gt;          On entry, F contains the right-hand-side of the second matrix
!&gt;          equation in (1).
!&gt;          On exit, if IJOB = 0, F has been overwritten by the solution
!&gt;          L.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the matrix F. LDF &gt;= max(1, M).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          On exit, 0 &lt;= SCALE &lt;= 1. If 0 &lt; SCALE &lt; 1, the solutions
!&gt;          R and L (C and F on entry) will hold the solutions to a
!&gt;          slightly perturbed system but the input matrices A, B, D and
!&gt;          E have not been changed. If SCALE = 0, R and L will hold the
!&gt;          solutions to the homogeneous system with C = F = 0.
!&gt;          Normally, SCALE = 1.
!&gt; </pre>
<p><i>RDSUM</i></p>

<pre>!&gt;          RDSUM is REAL
!&gt;          On entry, the sum of squares of computed contributions to
!&gt;          the Dif-estimate under computation by CTGSYL, where the
!&gt;          scaling factor RDSCAL (see below) has been factored out.
!&gt;          On exit, the corresponding sum of squares updated with the
!&gt;          contributions from the current sub-system.
!&gt;          If TRANS = 'T' RDSUM is not touched.
!&gt;          NOTE: RDSUM only makes sense when CTGSY2 is called by
!&gt;          CTGSYL.
!&gt; </pre>
<p><i>RDSCAL</i></p>

<pre>!&gt;          RDSCAL is REAL
!&gt;          On entry, scaling factor used to prevent overflow in RDSUM.
!&gt;          On exit, RDSCAL is updated w.r.t. the current contributions
!&gt;          in RDSUM.
!&gt;          If TRANS = 'T', RDSCAL is not touched.
!&gt;          NOTE: RDSCAL only makes sense when CTGSY2 is called by
!&gt;          CTGSYL.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, if INFO is set to
!&gt;            =0: Successful exit
!&gt;            &lt;0: If INFO = -i, input argument number i is illegal.
!&gt;            &gt;0: The matrix pairs (A, D) and (B, E) have common or very
!&gt;                close eigenvalues.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h3>subroutine dtgsy2 (character trans, integer ijob, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( ldd, * ) d, integer ldd, double precision, dimension( lde, * ) e, integer lde, double precision, dimension( ldf, * ) f, integer ldf, double precision scale, double precision rdsum, double precision rdscal, integer, dimension( * ) iwork, integer pq, integer info)</h3>
<p><b>DTGSY2</b> solves the generalized Sylvester equation (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTGSY2 solves the generalized Sylvester equation:
!&gt;
!&gt;             A * R - L * B = scale * C                (1)
!&gt;             D * R - L * E = scale * F,
!&gt;
!&gt; using Level 1 and 2 BLAS. where R and L are unknown M-by-N matrices,
!&gt; (A, D), (B, E) and (C, F) are given matrix pairs of size M-by-M,
!&gt; N-by-N and M-by-N, respectively, with real entries. (A, D) and (B, E)
!&gt; must be in generalized Schur canonical form, i.e. A, B are upper
!&gt; quasi triangular and D, E are upper triangular. The solution (R, L)
!&gt; overwrites (C, F). 0 &lt;= SCALE &lt;= 1 is an output scaling factor
!&gt; chosen to avoid overflow.
!&gt;
!&gt; In matrix notation solving equation (1) corresponds to solve
!&gt; Z*x = scale*b, where Z is defined as
!&gt;
!&gt;        Z = [ kron(In, A)  -kron(B**T, Im) ]             (2)
!&gt;            [ kron(In, D)  -kron(E**T, Im) ],
!&gt;
!&gt; Ik is the identity matrix of size k and X**T is the transpose of X.
!&gt; kron(X, Y) is the Kronecker product between the matrices X and Y.
!&gt; In the process of solving (1), we solve a number of such systems
!&gt; where Dim(In), Dim(In) = 1 or 2.
!&gt;
!&gt; If TRANS = 'T', solve the transposed system Z**T*y = scale*b for y,
!&gt; which is equivalent to solve for R and L in
!&gt;
!&gt;             A**T * R  + D**T * L   = scale * C           (3)
!&gt;             R  * B**T + L  * E**T  = scale * -F
!&gt;
!&gt; This case is used to compute an estimate of Dif[(A, D), (B, E)] =
!&gt; sigma_min(Z) using reverse communication with DLACON.
!&gt;
!&gt; DTGSY2 also (IJOB &gt;= 1) contributes to the computation in DTGSYL
!&gt; of an upper bound on the separation between to matrix pairs. Then
!&gt; the input (A, D), (B, E) are sub-pencils of the matrix pair in
!&gt; DTGSYL. See DTGSYL for details.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': solve the generalized Sylvester equation (1).
!&gt;          = 'T': solve the 'transposed' system (3).
!&gt; </pre>
<p><i>IJOB</i></p>

<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies what kind of functionality to be performed.
!&gt;          = 0: solve (1) only.
!&gt;          = 1: A contribution from this subsystem to a Frobenius
!&gt;               norm-based estimate of the separation between two matrix
!&gt;               pairs is computed. (look ahead strategy is used).
!&gt;          = 2: A contribution from this subsystem to a Frobenius
!&gt;               norm-based estimate of the separation between two matrix
!&gt;               pairs is computed. (DGECON on sub-systems is used.)
!&gt;          Not referenced if TRANS = 'T'.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          On entry, M specifies the order of A and D, and the row
!&gt;          dimension of C, F, R and L.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          On entry, N specifies the order of B and E, and the column
!&gt;          dimension of C, F, R and L.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, M)
!&gt;          On entry, A contains an upper quasi triangular matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the matrix A. LDA &gt;= max(1, M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, N)
!&gt;          On entry, B contains an upper quasi triangular matrix.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the matrix B. LDB &gt;= max(1, N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC, N)
!&gt;          On entry, C contains the right-hand-side of the first matrix
!&gt;          equation in (1).
!&gt;          On exit, if IJOB = 0, C has been overwritten by the
!&gt;          solution R.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the matrix C. LDC &gt;= max(1, M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (LDD, M)
!&gt;          On entry, D contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDD</i></p>

<pre>!&gt;          LDD is INTEGER
!&gt;          The leading dimension of the matrix D. LDD &gt;= max(1, M).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (LDE, N)
!&gt;          On entry, E contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDE</i></p>

<pre>!&gt;          LDE is INTEGER
!&gt;          The leading dimension of the matrix E. LDE &gt;= max(1, N).
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is DOUBLE PRECISION array, dimension (LDF, N)
!&gt;          On entry, F contains the right-hand-side of the second matrix
!&gt;          equation in (1).
!&gt;          On exit, if IJOB = 0, F has been overwritten by the
!&gt;          solution L.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the matrix F. LDF &gt;= max(1, M).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          On exit, 0 &lt;= SCALE &lt;= 1. If 0 &lt; SCALE &lt; 1, the solutions
!&gt;          R and L (C and F on entry) will hold the solutions to a
!&gt;          slightly perturbed system but the input matrices A, B, D and
!&gt;          E have not been changed. If SCALE = 0, R and L will hold the
!&gt;          solutions to the homogeneous system with C = F = 0. Normally,
!&gt;          SCALE = 1.
!&gt; </pre>
<p><i>RDSUM</i></p>

<pre>!&gt;          RDSUM is DOUBLE PRECISION
!&gt;          On entry, the sum of squares of computed contributions to
!&gt;          the Dif-estimate under computation by DTGSYL, where the
!&gt;          scaling factor RDSCAL (see below) has been factored out.
!&gt;          On exit, the corresponding sum of squares updated with the
!&gt;          contributions from the current sub-system.
!&gt;          If TRANS = 'T' RDSUM is not touched.
!&gt;          NOTE: RDSUM only makes sense when DTGSY2 is called by DTGSYL.
!&gt; </pre>
<p><i>RDSCAL</i></p>

<pre>!&gt;          RDSCAL is DOUBLE PRECISION
!&gt;          On entry, scaling factor used to prevent overflow in RDSUM.
!&gt;          On exit, RDSCAL is updated w.r.t. the current contributions
!&gt;          in RDSUM.
!&gt;          If TRANS = 'T', RDSCAL is not touched.
!&gt;          NOTE: RDSCAL only makes sense when DTGSY2 is called by
!&gt;                DTGSYL.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (M+N+2)
!&gt; </pre>
<p><i>PQ</i></p>

<pre>!&gt;          PQ is INTEGER
!&gt;          On exit, the number of subsystems (of size 2-by-2, 4-by-4 and
!&gt;          8-by-8) solved by this routine.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, if INFO is set to
!&gt;            =0: Successful exit
!&gt;            &lt;0: If INFO = -i, the i-th argument had an illegal value.
!&gt;            &gt;0: The matrix pairs (A, D) and (B, E) have common or very
!&gt;                close eigenvalues.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h3>subroutine stgsy2 (character trans, integer ijob, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldc, * ) c, integer ldc, real, dimension( ldd, * ) d, integer ldd, real, dimension( lde, * ) e, integer lde, real, dimension( ldf, * ) f, integer ldf, real scale, real rdsum, real rdscal, integer, dimension( * ) iwork, integer pq, integer info)</h3>
<p><b>STGSY2</b> solves the generalized Sylvester equation (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STGSY2 solves the generalized Sylvester equation:
!&gt;
!&gt;             A * R - L * B = scale * C                (1)
!&gt;             D * R - L * E = scale * F,
!&gt;
!&gt; using Level 1 and 2 BLAS. where R and L are unknown M-by-N matrices,
!&gt; (A, D), (B, E) and (C, F) are given matrix pairs of size M-by-M,
!&gt; N-by-N and M-by-N, respectively, with real entries. (A, D) and (B, E)
!&gt; must be in generalized Schur canonical form, i.e. A, B are upper
!&gt; quasi triangular and D, E are upper triangular. The solution (R, L)
!&gt; overwrites (C, F). 0 &lt;= SCALE &lt;= 1 is an output scaling factor
!&gt; chosen to avoid overflow.
!&gt;
!&gt; In matrix notation solving equation (1) corresponds to solve
!&gt; Z*x = scale*b, where Z is defined as
!&gt;
!&gt;        Z = [ kron(In, A)  -kron(B**T, Im) ]             (2)
!&gt;            [ kron(In, D)  -kron(E**T, Im) ],
!&gt;
!&gt; Ik is the identity matrix of size k and X**T is the transpose of X.
!&gt; kron(X, Y) is the Kronecker product between the matrices X and Y.
!&gt; In the process of solving (1), we solve a number of such systems
!&gt; where Dim(In), Dim(In) = 1 or 2.
!&gt;
!&gt; If TRANS = 'T', solve the transposed system Z**T*y = scale*b for y,
!&gt; which is equivalent to solve for R and L in
!&gt;
!&gt;             A**T * R  + D**T * L   = scale * C           (3)
!&gt;             R  * B**T + L  * E**T  = scale * -F
!&gt;
!&gt; This case is used to compute an estimate of Dif[(A, D), (B, E)] =
!&gt; sigma_min(Z) using reverse communication with SLACON.
!&gt;
!&gt; STGSY2 also (IJOB &gt;= 1) contributes to the computation in STGSYL
!&gt; of an upper bound on the separation between to matrix pairs. Then
!&gt; the input (A, D), (B, E) are sub-pencils of the matrix pair in
!&gt; STGSYL. See STGSYL for details.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': solve the generalized Sylvester equation (1).
!&gt;          = 'T': solve the 'transposed' system (3).
!&gt; </pre>
<p><i>IJOB</i></p>

<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies what kind of functionality to be performed.
!&gt;          = 0: solve (1) only.
!&gt;          = 1: A contribution from this subsystem to a Frobenius
!&gt;               norm-based estimate of the separation between two matrix
!&gt;               pairs is computed. (look ahead strategy is used).
!&gt;          = 2: A contribution from this subsystem to a Frobenius
!&gt;               norm-based estimate of the separation between two matrix
!&gt;               pairs is computed. (SGECON on sub-systems is used.)
!&gt;          Not referenced if TRANS = 'T'.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          On entry, M specifies the order of A and D, and the row
!&gt;          dimension of C, F, R and L.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          On entry, N specifies the order of B and E, and the column
!&gt;          dimension of C, F, R and L.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, M)
!&gt;          On entry, A contains an upper quasi triangular matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the matrix A. LDA &gt;= max(1, M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, N)
!&gt;          On entry, B contains an upper quasi triangular matrix.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the matrix B. LDB &gt;= max(1, N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC, N)
!&gt;          On entry, C contains the right-hand-side of the first matrix
!&gt;          equation in (1).
!&gt;          On exit, if IJOB = 0, C has been overwritten by the
!&gt;          solution R.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the matrix C. LDC &gt;= max(1, M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (LDD, M)
!&gt;          On entry, D contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDD</i></p>

<pre>!&gt;          LDD is INTEGER
!&gt;          The leading dimension of the matrix D. LDD &gt;= max(1, M).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (LDE, N)
!&gt;          On entry, E contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDE</i></p>

<pre>!&gt;          LDE is INTEGER
!&gt;          The leading dimension of the matrix E. LDE &gt;= max(1, N).
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is REAL array, dimension (LDF, N)
!&gt;          On entry, F contains the right-hand-side of the second matrix
!&gt;          equation in (1).
!&gt;          On exit, if IJOB = 0, F has been overwritten by the
!&gt;          solution L.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the matrix F. LDF &gt;= max(1, M).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          On exit, 0 &lt;= SCALE &lt;= 1. If 0 &lt; SCALE &lt; 1, the solutions
!&gt;          R and L (C and F on entry) will hold the solutions to a
!&gt;          slightly perturbed system but the input matrices A, B, D and
!&gt;          E have not been changed. If SCALE = 0, R and L will hold the
!&gt;          solutions to the homogeneous system with C = F = 0. Normally,
!&gt;          SCALE = 1.
!&gt; </pre>
<p><i>RDSUM</i></p>

<pre>!&gt;          RDSUM is REAL
!&gt;          On entry, the sum of squares of computed contributions to
!&gt;          the Dif-estimate under computation by STGSYL, where the
!&gt;          scaling factor RDSCAL (see below) has been factored out.
!&gt;          On exit, the corresponding sum of squares updated with the
!&gt;          contributions from the current sub-system.
!&gt;          If TRANS = 'T' RDSUM is not touched.
!&gt;          NOTE: RDSUM only makes sense when STGSY2 is called by STGSYL.
!&gt; </pre>
<p><i>RDSCAL</i></p>

<pre>!&gt;          RDSCAL is REAL
!&gt;          On entry, scaling factor used to prevent overflow in RDSUM.
!&gt;          On exit, RDSCAL is updated w.r.t. the current contributions
!&gt;          in RDSUM.
!&gt;          If TRANS = 'T', RDSCAL is not touched.
!&gt;          NOTE: RDSCAL only makes sense when STGSY2 is called by
!&gt;                STGSYL.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (M+N+2)
!&gt; </pre>
<p><i>PQ</i></p>

<pre>!&gt;          PQ is INTEGER
!&gt;          On exit, the number of subsystems (of size 2-by-2, 4-by-4 and
!&gt;          8-by-8) solved by this routine.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, if INFO is set to
!&gt;            =0: Successful exit
!&gt;            &lt;0: If INFO = -i, the i-th argument had an illegal value.
!&gt;            &gt;0: The matrix pairs (A, D) and (B, E) have common or very
!&gt;                close eigenvalues.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h3>subroutine ztgsy2 (character trans, integer ijob, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( ldd, * ) d, integer ldd, complex*16, dimension( lde, * ) e, integer lde, complex*16, dimension( ldf, * ) f, integer ldf, double precision scale, double precision rdsum, double precision rdscal, integer info)</h3>
<p><b>ZTGSY2</b> solves the generalized Sylvester equation (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTGSY2 solves the generalized Sylvester equation
!&gt;
!&gt;             A * R - L * B = scale * C               (1)
!&gt;             D * R - L * E = scale * F
!&gt;
!&gt; using Level 1 and 2 BLAS, where R and L are unknown M-by-N matrices,
!&gt; (A, D), (B, E) and (C, F) are given matrix pairs of size M-by-M,
!&gt; N-by-N and M-by-N, respectively. A, B, D and E are upper triangular
!&gt; (i.e., (A,D) and (B,E) in generalized Schur form).
!&gt;
!&gt; The solution (R, L) overwrites (C, F). 0 &lt;= SCALE &lt;= 1 is an output
!&gt; scaling factor chosen to avoid overflow.
!&gt;
!&gt; In matrix notation solving equation (1) corresponds to solve
!&gt; Zx = scale * b, where Z is defined as
!&gt;
!&gt;        Z = [ kron(In, A)  -kron(B**H, Im) ]             (2)
!&gt;            [ kron(In, D)  -kron(E**H, Im) ],
!&gt;
!&gt; Ik is the identity matrix of size k and X**H is the conjugate transpose of X.
!&gt; kron(X, Y) is the Kronecker product between the matrices X and Y.
!&gt;
!&gt; If TRANS = 'C', y in the conjugate transposed system Z**H*y = scale*b
!&gt; is solved for, which is equivalent to solve for R and L in
!&gt;
!&gt;             A**H * R  + D**H * L   = scale * C           (3)
!&gt;             R  * B**H + L  * E**H  = scale * -F
!&gt;
!&gt; This case is used to compute an estimate of Dif[(A, D), (B, E)] =
!&gt; = sigma_min(Z) using reverse communication with ZLACON.
!&gt;
!&gt; ZTGSY2 also (IJOB &gt;= 1) contributes to the computation in ZTGSYL
!&gt; of an upper bound on the separation between to matrix pairs. Then
!&gt; the input (A, D), (B, E) are sub-pencils of two matrix pairs in
!&gt; ZTGSYL.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': solve the generalized Sylvester equation (1).
!&gt;          = 'T': solve the 'transposed' system (3).
!&gt; </pre>
<p><i>IJOB</i></p>

<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies what kind of functionality to be performed.
!&gt;          =0: solve (1) only.
!&gt;          =1: A contribution from this subsystem to a Frobenius
!&gt;              norm-based estimate of the separation between two matrix
!&gt;              pairs is computed. (look ahead strategy is used).
!&gt;          =2: A contribution from this subsystem to a Frobenius
!&gt;              norm-based estimate of the separation between two matrix
!&gt;              pairs is computed. (DGECON on sub-systems is used.)
!&gt;          Not referenced if TRANS = 'T'.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          On entry, M specifies the order of A and D, and the row
!&gt;          dimension of C, F, R and L.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          On entry, N specifies the order of B and E, and the column
!&gt;          dimension of C, F, R and L.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, M)
!&gt;          On entry, A contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the matrix A. LDA &gt;= max(1, M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB, N)
!&gt;          On entry, B contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the matrix B. LDB &gt;= max(1, N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC, N)
!&gt;          On entry, C contains the right-hand-side of the first matrix
!&gt;          equation in (1).
!&gt;          On exit, if IJOB = 0, C has been overwritten by the solution
!&gt;          R.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the matrix C. LDC &gt;= max(1, M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (LDD, M)
!&gt;          On entry, D contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDD</i></p>

<pre>!&gt;          LDD is INTEGER
!&gt;          The leading dimension of the matrix D. LDD &gt;= max(1, M).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (LDE, N)
!&gt;          On entry, E contains an upper triangular matrix.
!&gt; </pre>
<p><i>LDE</i></p>

<pre>!&gt;          LDE is INTEGER
!&gt;          The leading dimension of the matrix E. LDE &gt;= max(1, N).
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is COMPLEX*16 array, dimension (LDF, N)
!&gt;          On entry, F contains the right-hand-side of the second matrix
!&gt;          equation in (1).
!&gt;          On exit, if IJOB = 0, F has been overwritten by the solution
!&gt;          L.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the matrix F. LDF &gt;= max(1, M).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          On exit, 0 &lt;= SCALE &lt;= 1. If 0 &lt; SCALE &lt; 1, the solutions
!&gt;          R and L (C and F on entry) will hold the solutions to a
!&gt;          slightly perturbed system but the input matrices A, B, D and
!&gt;          E have not been changed. If SCALE = 0, R and L will hold the
!&gt;          solutions to the homogeneous system with C = F = 0.
!&gt;          Normally, SCALE = 1.
!&gt; </pre>
<p><i>RDSUM</i></p>

<pre>!&gt;          RDSUM is DOUBLE PRECISION
!&gt;          On entry, the sum of squares of computed contributions to
!&gt;          the Dif-estimate under computation by ZTGSYL, where the
!&gt;          scaling factor RDSCAL (see below) has been factored out.
!&gt;          On exit, the corresponding sum of squares updated with the
!&gt;          contributions from the current sub-system.
!&gt;          If TRANS = 'T' RDSUM is not touched.
!&gt;          NOTE: RDSUM only makes sense when ZTGSY2 is called by
!&gt;          ZTGSYL.
!&gt; </pre>
<p><i>RDSCAL</i></p>

<pre>!&gt;          RDSCAL is DOUBLE PRECISION
!&gt;          On entry, scaling factor used to prevent overflow in RDSUM.
!&gt;          On exit, RDSCAL is updated w.r.t. the current contributions
!&gt;          in RDSUM.
!&gt;          If TRANS = 'T', RDSCAL is not touched.
!&gt;          NOTE: RDSCAL only makes sense when ZTGSY2 is called by
!&gt;          ZTGSYL.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, if INFO is set to
!&gt;            =0: Successful exit
!&gt;            &lt;0: If INFO = -i, input argument number i is illegal.
!&gt;            &gt;0: The matrix pairs (A, D) and (B, E) have common or very
!&gt;                close eigenvalues.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
