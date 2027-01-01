---
title: "tgsyl(3)"
name: "tgsyl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tgsyl/"
description: "tgsyl – tgsyl: Sylvester equation"
---

<p>tgsyl – tgsyl: Sylvester equation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctgsyl (trans, ijob, m, n, a, lda, b, ldb, c, ldc, d, ldd, e, lde, f, ldf, scale, dif, work, lwork, iwork, info) CTGSYL subroutine dtgsyl (trans, ijob, m, n, a, lda, b, ldb, c, ldc, d, ldd, e, lde, f, ldf, scale, dif, work, lwork, iwork, info) DTGSYL subroutine stgsyl (trans, ijob, m, n, a, lda, b, ldb, c, ldc, d, ldd, e, lde, f, ldf, scale, dif, work, lwork, iwork, info) STGSYL subroutine ztgsyl (trans, ijob, m, n, a, lda, b, ldb, c, ldc, d, ldd, e, lde, f, ldf, scale, dif, work, lwork, iwork, info) ZTGSYL</p> <h2>Function Documentation</h2> <h3>subroutine ctgsyl (character trans, integer ijob, integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( ldd, * ) d, integer ldd, complex, dimension( lde, * ) e, integer lde, complex, dimension( ldf, * ) f, integer ldf, real scale, real dif, complex, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>CTGSYL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTGSYL solves the generalized Sylvester equation:
!&gt;
!&gt;             A * R - L * B = scale * C            (1)
!&gt;             D * R - L * E = scale * F
!&gt;
!&gt; where R and L are unknown m-by-n matrices, (A, D), (B, E) and
!&gt; (C, F) are given matrix pairs of size m-by-m, n-by-n and m-by-n,
!&gt; respectively, with complex entries. A, B, D and E are upper
!&gt; triangular (i.e., (A,D) and (B,E) in generalized Schur form).
!&gt;
!&gt; The solution (R, L) overwrites (C, F). 0 &lt;= SCALE &lt;= 1
!&gt; is an output scaling factor chosen to avoid overflow.
!&gt;
!&gt; In matrix notation (1) is equivalent to solve Zx = scale*b, where Z
!&gt; is defined as
!&gt;
!&gt;        Z = [ kron(In, A)  -kron(B**H, Im) ]        (2)
!&gt;            [ kron(In, D)  -kron(E**H, Im) ],
!&gt;
!&gt; Here Ix is the identity matrix of size x and X**H is the conjugate
!&gt; transpose of X. Kron(X, Y) is the Kronecker product between the
!&gt; matrices X and Y.
!&gt;
!&gt; If TRANS = 'C', y in the conjugate transposed system Z**H *y = scale*b
!&gt; is solved for, which is equivalent to solve for R and L in
!&gt;
!&gt;             A**H * R + D**H * L = scale * C           (3)
!&gt;             R * B**H + L * E**H = scale * -F
!&gt;
!&gt; This case (TRANS = 'C') is used to compute an one-norm-based estimate
!&gt; of Dif[(A,D), (B,E)], the separation between the matrix pairs (A,D)
!&gt; and (B,E), using CLACON.
!&gt;
!&gt; If IJOB &gt;= 1, CTGSYL computes a Frobenius norm-based estimate of
!&gt; Dif[(A,D),(B,E)]. That is, the reciprocal of a lower bound on the
!&gt; reciprocal of the smallest singular value of Z.
!&gt;
!&gt; This is a level-3 BLAS algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': solve the generalized sylvester equation (1).
!&gt;          = 'C': solve the  system (3).
!&gt; </pre>
<p><i>IJOB</i></p>

<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies what kind of functionality to be performed.
!&gt;          =0: solve (1) only.
!&gt;          =1: The functionality of 0 and 3.
!&gt;          =2: The functionality of 0 and 4.
!&gt;          =3: Only an estimate of Dif[(A,D), (B,E)] is computed.
!&gt;              (look ahead strategy is used).
!&gt;          =4: Only an estimate of Dif[(A,D), (B,E)] is computed.
!&gt;              (CGECON on sub-systems is used).
!&gt;          Not referenced if TRANS = 'C'.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The order of the matrices A and D, and the row dimension of
!&gt;          the matrices C, F, R and L.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices B and E, and the column dimension
!&gt;          of the matrices C, F, R and L.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, M)
!&gt;          The upper triangular matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1, M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB, N)
!&gt;          The upper triangular matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1, N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC, N)
!&gt;          On entry, C contains the right-hand-side of the first matrix
!&gt;          equation in (1) or (3).
!&gt;          On exit, if IJOB = 0, 1 or 2, C has been overwritten by
!&gt;          the solution R. If IJOB = 3 or 4 and TRANS = 'N', C holds R,
!&gt;          the solution achieved during the computation of the
!&gt;          Dif-estimate.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1, M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (LDD, M)
!&gt;          The upper triangular matrix D.
!&gt; </pre>
<p><i>LDD</i></p>

<pre>!&gt;          LDD is INTEGER
!&gt;          The leading dimension of the array D. LDD &gt;= max(1, M).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (LDE, N)
!&gt;          The upper triangular matrix E.
!&gt; </pre>
<p><i>LDE</i></p>

<pre>!&gt;          LDE is INTEGER
!&gt;          The leading dimension of the array E. LDE &gt;= max(1, N).
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is COMPLEX array, dimension (LDF, N)
!&gt;          On entry, F contains the right-hand-side of the second matrix
!&gt;          equation in (1) or (3).
!&gt;          On exit, if IJOB = 0, 1 or 2, F has been overwritten by
!&gt;          the solution L. If IJOB = 3 or 4 and TRANS = 'N', F holds L,
!&gt;          the solution achieved during the computation of the
!&gt;          Dif-estimate.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the array F. LDF &gt;= max(1, M).
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is REAL
!&gt;          On exit DIF is the reciprocal of a lower bound of the
!&gt;          reciprocal of the Dif-function, i.e. DIF is an upper bound of
!&gt;          Dif[(A,D), (B,E)] = sigma-min(Z), where Z as in (2).
!&gt;          IF IJOB = 0 or TRANS = 'C', DIF is not referenced.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          On exit SCALE is the scaling factor in (1) or (3).
!&gt;          If 0 &lt; SCALE &lt; 1, C and F hold the solutions R and L, resp.,
!&gt;          to a slightly perturbed system but the input matrices A, B,
!&gt;          D and E have not been changed. If SCALE = 0, R and L will
!&gt;          hold the solutions to the homogeneous system with C = F = 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt; = 1.
!&gt;          If IJOB = 1 or 2 and TRANS = 'N', LWORK &gt;= max(1,2*M*N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (M+N+2)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;            =0: successful exit
!&gt;            &lt;0: If INFO = -i, the i-th argument had an illegal value.
!&gt;            &gt;0: (A, D) and (B, E) have common or very close
!&gt;                eigenvalues.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p>
<p>[1] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software for Solving the Generalized Sylvester Equation and Estimating the Separation between Regular Matrix Pairs, Report UMINF - 93.23, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, December 1993, Revised April 1994, Also as LAPACK Working Note 75. To appear in ACM Trans. on Math. Software, Vol 22, No 1, 1996.
<br/> [2] B. Kagstrom, A Perturbation Analysis of the Generalized Sylvester Equation (AR - LB, DR - LE ) = (C, F), SIAM J. Matrix Anal. Appl., 15(4):1045-1060, 1994.
<br/> [3] B. Kagstrom and L. Westin, Generalized Schur Methods with Condition Estimators for Solving the Generalized Sylvester Equation, IEEE Transactions on Automatic Control, Vol. 34, No. 7, July 1989, pp 745-751.</p> <h3>subroutine dtgsyl (character trans, integer ijob, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( ldd, * ) d, integer ldd, double precision, dimension( lde, * ) e, integer lde, double precision, dimension( ldf, * ) f, integer ldf, double precision scale, double precision dif, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DTGSYL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTGSYL solves the generalized Sylvester equation:
!&gt;
!&gt;             A * R - L * B = scale * C                 (1)
!&gt;             D * R - L * E = scale * F
!&gt;
!&gt; where R and L are unknown m-by-n matrices, (A, D), (B, E) and
!&gt; (C, F) are given matrix pairs of size m-by-m, n-by-n and m-by-n,
!&gt; respectively, with real entries. (A, D) and (B, E) must be in
!&gt; generalized (real) Schur canonical form, i.e. A, B are upper quasi
!&gt; triangular and D, E are upper triangular.
!&gt;
!&gt; The solution (R, L) overwrites (C, F). 0 &lt;= SCALE &lt;= 1 is an output
!&gt; scaling factor chosen to avoid overflow.
!&gt;
!&gt; In matrix notation (1) is equivalent to solve  Zx = scale b, where
!&gt; Z is defined as
!&gt;
!&gt;            Z = [ kron(In, A)  -kron(B**T, Im) ]         (2)
!&gt;                [ kron(In, D)  -kron(E**T, Im) ].
!&gt;
!&gt; Here Ik is the identity matrix of size k and X**T is the transpose of
!&gt; X. kron(X, Y) is the Kronecker product between the matrices X and Y.
!&gt;
!&gt; If TRANS = 'T', DTGSYL solves the transposed system Z**T*y = scale*b,
!&gt; which is equivalent to solve for R and L in
!&gt;
!&gt;             A**T * R + D**T * L = scale * C           (3)
!&gt;             R * B**T + L * E**T = scale * -F
!&gt;
!&gt; This case (TRANS = 'T') is used to compute an one-norm-based estimate
!&gt; of Dif[(A,D), (B,E)], the separation between the matrix pairs (A,D)
!&gt; and (B,E), using DLACON.
!&gt;
!&gt; If IJOB &gt;= 1, DTGSYL computes a Frobenius norm-based estimate
!&gt; of Dif[(A,D),(B,E)]. That is, the reciprocal of a lower bound on the
!&gt; reciprocal of the smallest singular value of Z. See [1-2] for more
!&gt; information.
!&gt;
!&gt; This is a level 3 BLAS algorithm.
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
!&gt;          = 1: The functionality of 0 and 3.
!&gt;          = 2: The functionality of 0 and 4.
!&gt;          = 3: Only an estimate of Dif[(A,D), (B,E)] is computed.
!&gt;               (look ahead strategy IJOB  = 1 is used).
!&gt;          = 4: Only an estimate of Dif[(A,D), (B,E)] is computed.
!&gt;               ( DGECON on sub-systems is used ).
!&gt;          Not referenced if TRANS = 'T'.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The order of the matrices A and D, and the row dimension of
!&gt;          the matrices C, F, R and L.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices B and E, and the column dimension
!&gt;          of the matrices C, F, R and L.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, M)
!&gt;          The upper quasi triangular matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1, M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, N)
!&gt;          The upper quasi triangular matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1, N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC, N)
!&gt;          On entry, C contains the right-hand-side of the first matrix
!&gt;          equation in (1) or (3).
!&gt;          On exit, if IJOB = 0, 1 or 2, C has been overwritten by
!&gt;          the solution R. If IJOB = 3 or 4 and TRANS = 'N', C holds R,
!&gt;          the solution achieved during the computation of the
!&gt;          Dif-estimate.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1, M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (LDD, M)
!&gt;          The upper triangular matrix D.
!&gt; </pre>
<p><i>LDD</i></p>

<pre>!&gt;          LDD is INTEGER
!&gt;          The leading dimension of the array D. LDD &gt;= max(1, M).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (LDE, N)
!&gt;          The upper triangular matrix E.
!&gt; </pre>
<p><i>LDE</i></p>

<pre>!&gt;          LDE is INTEGER
!&gt;          The leading dimension of the array E. LDE &gt;= max(1, N).
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is DOUBLE PRECISION array, dimension (LDF, N)
!&gt;          On entry, F contains the right-hand-side of the second matrix
!&gt;          equation in (1) or (3).
!&gt;          On exit, if IJOB = 0, 1 or 2, F has been overwritten by
!&gt;          the solution L. If IJOB = 3 or 4 and TRANS = 'N', F holds L,
!&gt;          the solution achieved during the computation of the
!&gt;          Dif-estimate.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the array F. LDF &gt;= max(1, M).
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is DOUBLE PRECISION
!&gt;          On exit DIF is the reciprocal of a lower bound of the
!&gt;          reciprocal of the Dif-function, i.e. DIF is an upper bound of
!&gt;          Dif[(A,D), (B,E)] = sigma_min(Z), where Z as in (2).
!&gt;          IF IJOB = 0 or TRANS = 'T', DIF is not touched.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          On exit SCALE is the scaling factor in (1) or (3).
!&gt;          If 0 &lt; SCALE &lt; 1, C and F hold the solutions R and L, resp.,
!&gt;          to a slightly perturbed system but the input matrices A, B, D
!&gt;          and E have not been changed. If SCALE = 0, C and F hold the
!&gt;          solutions R and L, respectively, to the homogeneous system
!&gt;          with C = F = 0. Normally, SCALE = 1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt; = 1.
!&gt;          If IJOB = 1 or 2 and TRANS = 'N', LWORK &gt;= max(1,2*M*N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (M+N+6)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;            =0: successful exit
!&gt;            &lt;0: If INFO = -i, the i-th argument had an illegal value.
!&gt;            &gt;0: (A, D) and (B, E) have common or close eigenvalues.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;  [1] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software
!&gt;      for Solving the Generalized Sylvester Equation and Estimating the
!&gt;      Separation between Regular Matrix Pairs, Report UMINF - 93.23,
!&gt;      Department of Computing Science, Umea University, S-901 87 Umea,
!&gt;      Sweden, December 1993, Revised April 1994, Also as LAPACK Working
!&gt;      Note 75.  To appear in ACM Trans. on Math. Software, Vol 22,
!&gt;      No 1, 1996.
!&gt;
!&gt;  [2] B. Kagstrom, A Perturbation Analysis of the Generalized Sylvester
!&gt;      Equation (AR - LB, DR - LE ) = (C, F), SIAM J. Matrix Anal.
!&gt;      Appl., 15(4):1045-1060, 1994
!&gt;
!&gt;  [3] B. Kagstrom and L. Westin, Generalized Schur Methods with
!&gt;      Condition Estimators for Solving the Generalized Sylvester
!&gt;      Equation, IEEE Transactions on Automatic Control, Vol. 34, No. 7,
!&gt;      July 1989, pp 745-751.
!&gt; </pre> <h3>subroutine stgsyl (character trans, integer ijob, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldc, * ) c, integer ldc, real, dimension( ldd, * ) d, integer ldd, real, dimension( lde, * ) e, integer lde, real, dimension( ldf, * ) f, integer ldf, real scale, real dif, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>STGSYL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STGSYL solves the generalized Sylvester equation:
!&gt;
!&gt;             A * R - L * B = scale * C                 (1)
!&gt;             D * R - L * E = scale * F
!&gt;
!&gt; where R and L are unknown m-by-n matrices, (A, D), (B, E) and
!&gt; (C, F) are given matrix pairs of size m-by-m, n-by-n and m-by-n,
!&gt; respectively, with real entries. (A, D) and (B, E) must be in
!&gt; generalized (real) Schur canonical form, i.e. A, B are upper quasi
!&gt; triangular and D, E are upper triangular.
!&gt;
!&gt; The solution (R, L) overwrites (C, F). 0 &lt;= SCALE &lt;= 1 is an output
!&gt; scaling factor chosen to avoid overflow.
!&gt;
!&gt; In matrix notation (1) is equivalent to solve  Zx = scale b, where
!&gt; Z is defined as
!&gt;
!&gt;            Z = [ kron(In, A)  -kron(B**T, Im) ]         (2)
!&gt;                [ kron(In, D)  -kron(E**T, Im) ].
!&gt;
!&gt; Here Ik is the identity matrix of size k and X**T is the transpose of
!&gt; X. kron(X, Y) is the Kronecker product between the matrices X and Y.
!&gt;
!&gt; If TRANS = 'T', STGSYL solves the transposed system Z**T*y = scale*b,
!&gt; which is equivalent to solve for R and L in
!&gt;
!&gt;             A**T * R + D**T * L = scale * C           (3)
!&gt;             R * B**T + L * E**T = scale * -F
!&gt;
!&gt; This case (TRANS = 'T') is used to compute an one-norm-based estimate
!&gt; of Dif[(A,D), (B,E)], the separation between the matrix pairs (A,D)
!&gt; and (B,E), using SLACON.
!&gt;
!&gt; If IJOB &gt;= 1, STGSYL computes a Frobenius norm-based estimate
!&gt; of Dif[(A,D),(B,E)]. That is, the reciprocal of a lower bound on the
!&gt; reciprocal of the smallest singular value of Z. See [1-2] for more
!&gt; information.
!&gt;
!&gt; This is a level 3 BLAS algorithm.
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
!&gt;          = 1: The functionality of 0 and 3.
!&gt;          = 2: The functionality of 0 and 4.
!&gt;          = 3: Only an estimate of Dif[(A,D), (B,E)] is computed.
!&gt;               (look ahead strategy IJOB  = 1 is used).
!&gt;          = 4: Only an estimate of Dif[(A,D), (B,E)] is computed.
!&gt;               ( SGECON on sub-systems is used ).
!&gt;          Not referenced if TRANS = 'T'.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The order of the matrices A and D, and the row dimension of
!&gt;          the matrices C, F, R and L.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices B and E, and the column dimension
!&gt;          of the matrices C, F, R and L.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, M)
!&gt;          The upper quasi triangular matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1, M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, N)
!&gt;          The upper quasi triangular matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1, N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC, N)
!&gt;          On entry, C contains the right-hand-side of the first matrix
!&gt;          equation in (1) or (3).
!&gt;          On exit, if IJOB = 0, 1 or 2, C has been overwritten by
!&gt;          the solution R. If IJOB = 3 or 4 and TRANS = 'N', C holds R,
!&gt;          the solution achieved during the computation of the
!&gt;          Dif-estimate.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1, M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (LDD, M)
!&gt;          The upper triangular matrix D.
!&gt; </pre>
<p><i>LDD</i></p>

<pre>!&gt;          LDD is INTEGER
!&gt;          The leading dimension of the array D. LDD &gt;= max(1, M).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (LDE, N)
!&gt;          The upper triangular matrix E.
!&gt; </pre>
<p><i>LDE</i></p>

<pre>!&gt;          LDE is INTEGER
!&gt;          The leading dimension of the array E. LDE &gt;= max(1, N).
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is REAL array, dimension (LDF, N)
!&gt;          On entry, F contains the right-hand-side of the second matrix
!&gt;          equation in (1) or (3).
!&gt;          On exit, if IJOB = 0, 1 or 2, F has been overwritten by
!&gt;          the solution L. If IJOB = 3 or 4 and TRANS = 'N', F holds L,
!&gt;          the solution achieved during the computation of the
!&gt;          Dif-estimate.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the array F. LDF &gt;= max(1, M).
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is REAL
!&gt;          On exit DIF is the reciprocal of a lower bound of the
!&gt;          reciprocal of the Dif-function, i.e. DIF is an upper bound of
!&gt;          Dif[(A,D), (B,E)] = sigma_min(Z), where Z as in (2).
!&gt;          IF IJOB = 0 or TRANS = 'T', DIF is not touched.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          On exit SCALE is the scaling factor in (1) or (3).
!&gt;          If 0 &lt; SCALE &lt; 1, C and F hold the solutions R and L, resp.,
!&gt;          to a slightly perturbed system but the input matrices A, B, D
!&gt;          and E have not been changed. If SCALE = 0, C and F hold the
!&gt;          solutions R and L, respectively, to the homogeneous system
!&gt;          with C = F = 0. Normally, SCALE = 1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt; = 1.
!&gt;          If IJOB = 1 or 2 and TRANS = 'N', LWORK &gt;= max(1,2*M*N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (M+N+6)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;            =0: successful exit
!&gt;            &lt;0: If INFO = -i, the i-th argument had an illegal value.
!&gt;            &gt;0: (A, D) and (B, E) have common or close eigenvalues.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;  [1] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software
!&gt;      for Solving the Generalized Sylvester Equation and Estimating the
!&gt;      Separation between Regular Matrix Pairs, Report UMINF - 93.23,
!&gt;      Department of Computing Science, Umea University, S-901 87 Umea,
!&gt;      Sweden, December 1993, Revised April 1994, Also as LAPACK Working
!&gt;      Note 75.  To appear in ACM Trans. on Math. Software, Vol 22,
!&gt;      No 1, 1996.
!&gt;
!&gt;  [2] B. Kagstrom, A Perturbation Analysis of the Generalized Sylvester
!&gt;      Equation (AR - LB, DR - LE ) = (C, F), SIAM J. Matrix Anal.
!&gt;      Appl., 15(4):1045-1060, 1994
!&gt;
!&gt;  [3] B. Kagstrom and L. Westin, Generalized Schur Methods with
!&gt;      Condition Estimators for Solving the Generalized Sylvester
!&gt;      Equation, IEEE Transactions on Automatic Control, Vol. 34, No. 7,
!&gt;      July 1989, pp 745-751.
!&gt; </pre> <h3>subroutine ztgsyl (character trans, integer ijob, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( ldd, * ) d, integer ldd, complex*16, dimension( lde, * ) e, integer lde, complex*16, dimension( ldf, * ) f, integer ldf, double precision scale, double precision dif, complex*16, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>ZTGSYL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTGSYL solves the generalized Sylvester equation:
!&gt;
!&gt;             A * R - L * B = scale * C            (1)
!&gt;             D * R - L * E = scale * F
!&gt;
!&gt; where R and L are unknown m-by-n matrices, (A, D), (B, E) and
!&gt; (C, F) are given matrix pairs of size m-by-m, n-by-n and m-by-n,
!&gt; respectively, with complex entries. A, B, D and E are upper
!&gt; triangular (i.e., (A,D) and (B,E) in generalized Schur form).
!&gt;
!&gt; The solution (R, L) overwrites (C, F). 0 &lt;= SCALE &lt;= 1
!&gt; is an output scaling factor chosen to avoid overflow.
!&gt;
!&gt; In matrix notation (1) is equivalent to solve Zx = scale*b, where Z
!&gt; is defined as
!&gt;
!&gt;        Z = [ kron(In, A)  -kron(B**H, Im) ]        (2)
!&gt;            [ kron(In, D)  -kron(E**H, Im) ],
!&gt;
!&gt; Here Ix is the identity matrix of size x and X**H is the conjugate
!&gt; transpose of X. Kron(X, Y) is the Kronecker product between the
!&gt; matrices X and Y.
!&gt;
!&gt; If TRANS = 'C', y in the conjugate transposed system Z**H *y = scale*b
!&gt; is solved for, which is equivalent to solve for R and L in
!&gt;
!&gt;             A**H * R + D**H * L = scale * C           (3)
!&gt;             R * B**H + L * E**H = scale * -F
!&gt;
!&gt; This case (TRANS = 'C') is used to compute an one-norm-based estimate
!&gt; of Dif[(A,D), (B,E)], the separation between the matrix pairs (A,D)
!&gt; and (B,E), using ZLACON.
!&gt;
!&gt; If IJOB &gt;= 1, ZTGSYL computes a Frobenius norm-based estimate of
!&gt; Dif[(A,D),(B,E)]. That is, the reciprocal of a lower bound on the
!&gt; reciprocal of the smallest singular value of Z.
!&gt;
!&gt; This is a level-3 BLAS algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': solve the generalized sylvester equation (1).
!&gt;          = 'C': solve the  system (3).
!&gt; </pre>
<p><i>IJOB</i></p>

<pre>!&gt;          IJOB is INTEGER
!&gt;          Specifies what kind of functionality to be performed.
!&gt;          =0: solve (1) only.
!&gt;          =1: The functionality of 0 and 3.
!&gt;          =2: The functionality of 0 and 4.
!&gt;          =3: Only an estimate of Dif[(A,D), (B,E)] is computed.
!&gt;              (look ahead strategy is used).
!&gt;          =4: Only an estimate of Dif[(A,D), (B,E)] is computed.
!&gt;              (ZGECON on sub-systems is used).
!&gt;          Not referenced if TRANS = 'C'.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The order of the matrices A and D, and the row dimension of
!&gt;          the matrices C, F, R and L.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices B and E, and the column dimension
!&gt;          of the matrices C, F, R and L.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, M)
!&gt;          The upper triangular matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1, M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB, N)
!&gt;          The upper triangular matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1, N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC, N)
!&gt;          On entry, C contains the right-hand-side of the first matrix
!&gt;          equation in (1) or (3).
!&gt;          On exit, if IJOB = 0, 1 or 2, C has been overwritten by
!&gt;          the solution R. If IJOB = 3 or 4 and TRANS = 'N', C holds R,
!&gt;          the solution achieved during the computation of the
!&gt;          Dif-estimate.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1, M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (LDD, M)
!&gt;          The upper triangular matrix D.
!&gt; </pre>
<p><i>LDD</i></p>

<pre>!&gt;          LDD is INTEGER
!&gt;          The leading dimension of the array D. LDD &gt;= max(1, M).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (LDE, N)
!&gt;          The upper triangular matrix E.
!&gt; </pre>
<p><i>LDE</i></p>

<pre>!&gt;          LDE is INTEGER
!&gt;          The leading dimension of the array E. LDE &gt;= max(1, N).
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is COMPLEX*16 array, dimension (LDF, N)
!&gt;          On entry, F contains the right-hand-side of the second matrix
!&gt;          equation in (1) or (3).
!&gt;          On exit, if IJOB = 0, 1 or 2, F has been overwritten by
!&gt;          the solution L. If IJOB = 3 or 4 and TRANS = 'N', F holds L,
!&gt;          the solution achieved during the computation of the
!&gt;          Dif-estimate.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the array F. LDF &gt;= max(1, M).
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is DOUBLE PRECISION
!&gt;          On exit DIF is the reciprocal of a lower bound of the
!&gt;          reciprocal of the Dif-function, i.e. DIF is an upper bound of
!&gt;          Dif[(A,D), (B,E)] = sigma-min(Z), where Z as in (2).
!&gt;          IF IJOB = 0 or TRANS = 'C', DIF is not referenced.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          On exit SCALE is the scaling factor in (1) or (3).
!&gt;          If 0 &lt; SCALE &lt; 1, C and F hold the solutions R and L, resp.,
!&gt;          to a slightly perturbed system but the input matrices A, B,
!&gt;          D and E have not been changed. If SCALE = 0, R and L will
!&gt;          hold the solutions to the homogeneous system with C = F = 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt; = 1.
!&gt;          If IJOB = 1 or 2 and TRANS = 'N', LWORK &gt;= max(1,2*M*N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (M+N+2)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;            =0: successful exit
!&gt;            &lt;0: If INFO = -i, the i-th argument had an illegal value.
!&gt;            &gt;0: (A, D) and (B, E) have common or very close
!&gt;                eigenvalues.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p>
<p>[1] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software for Solving the Generalized Sylvester Equation and Estimating the Separation between Regular Matrix Pairs, Report UMINF - 93.23, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, December 1993, Revised April 1994, Also as LAPACK Working Note 75. To appear in ACM Trans. on Math. Software, Vol 22, No 1, 1996.
<br/> [2] B. Kagstrom, A Perturbation Analysis of the Generalized Sylvester Equation (AR - LB, DR - LE ) = (C, F), SIAM J. Matrix Anal. Appl., 15(4):1045-1060, 1994.
<br/> [3] B. Kagstrom and L. Westin, Generalized Schur Methods with Condition Estimators for Solving the Generalized Sylvester Equation, IEEE Transactions on Automatic Control, Vol. 34, No. 7, July 1989, pp 745-751.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
