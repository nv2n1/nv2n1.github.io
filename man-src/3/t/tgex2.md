---
title: "tgex2(3)"
name: "tgex2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tgex2/"
description: "tgex2 – tgex2: reorder generalized Schur form"
---

<p>tgex2 – tgex2: reorder generalized Schur form</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctgex2 (wantq, wantz, n, a, lda, b, ldb, q, ldq, z, ldz, j1, info) CTGEX2 swaps adjacent diagonal blocks in an upper (quasi) triangular matrix pair by an unitary equivalence transformation. subroutine dtgex2 (wantq, wantz, n, a, lda, b, ldb, q, ldq, z, ldz, j1, n1, n2, work, lwork, info) DTGEX2 swaps adjacent diagonal blocks in an upper (quasi) triangular matrix pair by an orthogonal equivalence transformation. subroutine stgex2 (wantq, wantz, n, a, lda, b, ldb, q, ldq, z, ldz, j1, n1, n2, work, lwork, info) STGEX2 swaps adjacent diagonal blocks in an upper (quasi) triangular matrix pair by an orthogonal equivalence transformation. subroutine ztgex2 (wantq, wantz, n, a, lda, b, ldb, q, ldq, z, ldz, j1, info) ZTGEX2 swaps adjacent diagonal blocks in an upper (quasi) triangular matrix pair by an unitary equivalence transformation.</p> <h2>Function Documentation</h2> <h3>subroutine ctgex2 (logical wantq, logical wantz, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( ldz, * ) z, integer ldz, integer j1, integer info)</h3>
<p><b>CTGEX2</b> swaps adjacent diagonal blocks in an upper (quasi) triangular matrix pair by an unitary equivalence transformation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTGEX2 swaps adjacent diagonal 1 by 1 blocks (A11,B11) and (A22,B22)
!&gt; in an upper triangular matrix pair (A, B) by an unitary equivalence
!&gt; transformation.
!&gt;
!&gt; (A, B) must be in generalized Schur canonical form, that is, A and
!&gt; B are both upper triangular.
!&gt;
!&gt; Optionally, the matrices Q and Z of generalized Schur vectors are
!&gt; updated.
!&gt;
!&gt;        Q(in) * A(in) * Z(in)**H = Q(out) * A(out) * Z(out)**H
!&gt;        Q(in) * B(in) * Z(in)**H = Q(out) * B(out) * Z(out)**H
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the matrix A in the pair (A, B).
!&gt;          On exit, the updated matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the matrix B in the pair (A, B).
!&gt;          On exit, the updated matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;          If WANTQ = .TRUE, on entry, the unitary matrix Q. On exit,
!&gt;          the updated matrix Q.
!&gt;          Not referenced if WANTQ = .FALSE..
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= 1;
!&gt;          If WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ,N)
!&gt;          If WANTZ = .TRUE, on entry, the unitary matrix Z. On exit,
!&gt;          the updated matrix Z.
!&gt;          Not referenced if WANTZ = .FALSE..
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1;
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The index to the first block (A11, B11).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           =0:  Successful exit.
!&gt;           =1:  The transformed matrix pair (A, B) would be too far
!&gt;                from generalized Schur form; the problem is ill-
!&gt;                conditioned.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>In the current code both weak and strong stability tests are performed. The user can omit the strong stability test by changing the internal logical parameter WANDS to .FALSE.. See ref. [2] for details.</p>
<p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p>
<p>[1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the Generalized Real Schur Form of a Regular Matrix Pair (A, B), in M.S. Moonen et al (eds), Linear Algebra for Large Scale and Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
<br/> [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified Eigenvalues of a Regular Matrix Pair (A, B) and Condition Estimation: Theory, Algorithms and Software, Report UMINF-94.04, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, 1994. Also as LAPACK Working Note 87. To appear in Numerical Algorithms, 1996.</p> <h3>subroutine dtgex2 (logical wantq, logical wantz, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( ldz, * ) z, integer ldz, integer j1, integer n1, integer n2, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DTGEX2</b> swaps adjacent diagonal blocks in an upper (quasi) triangular matrix pair by an orthogonal equivalence transformation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTGEX2 swaps adjacent diagonal blocks (A11, B11) and (A22, B22)
!&gt; of size 1-by-1 or 2-by-2 in an upper (quasi) triangular matrix pair
!&gt; (A, B) by an orthogonal equivalence transformation.
!&gt;
!&gt; (A, B) must be in generalized real Schur canonical form (as returned
!&gt; by DGGES), i.e. A is block upper triangular with 1-by-1 and 2-by-2
!&gt; diagonal blocks. B is upper triangular.
!&gt;
!&gt; Optionally, the matrices Q and Z of generalized Schur vectors are
!&gt; updated.
!&gt;
!&gt;        Q(in) * A(in) * Z(in)**T = Q(out) * A(out) * Z(out)**T
!&gt;        Q(in) * B(in) * Z(in)**T = Q(out) * B(out) * Z(out)**T
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimensions (LDA,N)
!&gt;          On entry, the matrix A in the pair (A, B).
!&gt;          On exit, the updated matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimensions (LDB,N)
!&gt;          On entry, the matrix B in the pair (A, B).
!&gt;          On exit, the updated matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ = .TRUE., the orthogonal matrix Q.
!&gt;          On exit, the updated matrix Q.
!&gt;          Not referenced if WANTQ = .FALSE..
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= 1.
!&gt;          If WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ,N)
!&gt;          On entry, if WANTZ =.TRUE., the orthogonal matrix Z.
!&gt;          On exit, the updated matrix Z.
!&gt;          Not referenced if WANTZ = .FALSE..
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1.
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The index to the first block (A11, B11). 1 &lt;= J1 &lt;= N.
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          The order of the first block (A11, B11). N1 = 0, 1 or 2.
!&gt; </pre>
<p><i>N2</i></p>

<pre>!&gt;          N2 is INTEGER
!&gt;          The order of the second block (A22, B22). N2 = 0, 1 or 2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)).
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;=  MAX( 1, N*(N2+N1), (N2+N1)*(N2+N1)*2 )
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;            =0: Successful exit
!&gt;            &gt;0: If INFO = 1, the transformed matrix (A, B) would be
!&gt;                too far from generalized Schur form; the blocks are
!&gt;                not swapped and (A, B) and (Q, Z) are unchanged.
!&gt;                The problem of swapping is too ill-conditioned.
!&gt;            &lt;0: If INFO = -16: LWORK is too small. Appropriate value
!&gt;                for LWORK is returned in WORK(1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>In the current code both weak and strong stability tests are performed. The user can omit the strong stability test by changing the internal logical parameter WANDS to .FALSE.. See ref. [2] for details.</p>
<p><b>Contributors:</b></p>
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
!&gt; </pre> <h3>subroutine stgex2 (logical wantq, logical wantz, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldq, * ) q, integer ldq, real, dimension( ldz, * ) z, integer ldz, integer j1, integer n1, integer n2, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>STGEX2</b> swaps adjacent diagonal blocks in an upper (quasi) triangular matrix pair by an orthogonal equivalence transformation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STGEX2 swaps adjacent diagonal blocks (A11, B11) and (A22, B22)
!&gt; of size 1-by-1 or 2-by-2 in an upper (quasi) triangular matrix pair
!&gt; (A, B) by an orthogonal equivalence transformation.
!&gt;
!&gt; (A, B) must be in generalized real Schur canonical form (as returned
!&gt; by SGGES), i.e. A is block upper triangular with 1-by-1 and 2-by-2
!&gt; diagonal blocks. B is upper triangular.
!&gt;
!&gt; Optionally, the matrices Q and Z of generalized Schur vectors are
!&gt; updated.
!&gt;
!&gt;        Q(in) * A(in) * Z(in)**T = Q(out) * A(out) * Z(out)**T
!&gt;        Q(in) * B(in) * Z(in)**T = Q(out) * B(out) * Z(out)**T
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the matrix A in the pair (A, B).
!&gt;          On exit, the updated matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the matrix B in the pair (A, B).
!&gt;          On exit, the updated matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ = .TRUE., the orthogonal matrix Q.
!&gt;          On exit, the updated matrix Q.
!&gt;          Not referenced if WANTQ = .FALSE..
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= 1.
!&gt;          If WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ,N)
!&gt;          On entry, if WANTZ =.TRUE., the orthogonal matrix Z.
!&gt;          On exit, the updated matrix Z.
!&gt;          Not referenced if WANTZ = .FALSE..
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1.
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The index to the first block (A11, B11). 1 &lt;= J1 &lt;= N.
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          The order of the first block (A11, B11). N1 = 0, 1 or 2.
!&gt; </pre>
<p><i>N2</i></p>

<pre>!&gt;          N2 is INTEGER
!&gt;          The order of the second block (A22, B22). N2 = 0, 1 or 2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)).
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;=  MAX( N*(N2+N1), (N2+N1)*(N2+N1)*2 )
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;            =0: Successful exit
!&gt;            &gt;0: If INFO = 1, the transformed matrix (A, B) would be
!&gt;                too far from generalized Schur form; the blocks are
!&gt;                not swapped and (A, B) and (Q, Z) are unchanged.
!&gt;                The problem of swapping is too ill-conditioned.
!&gt;            &lt;0: If INFO = -16: LWORK is too small. Appropriate value
!&gt;                for LWORK is returned in WORK(1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>In the current code both weak and strong stability tests are performed. The user can omit the strong stability test by changing the internal logical parameter WANDS to .FALSE.. See ref. [2] for details.</p>
<p><b>Contributors:</b></p>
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
!&gt; </pre> <h3>subroutine ztgex2 (logical wantq, logical wantz, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( ldz, * ) z, integer ldz, integer j1, integer info)</h3>
<p><b>ZTGEX2</b> swaps adjacent diagonal blocks in an upper (quasi) triangular matrix pair by an unitary equivalence transformation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTGEX2 swaps adjacent diagonal 1 by 1 blocks (A11,B11) and (A22,B22)
!&gt; in an upper triangular matrix pair (A, B) by an unitary equivalence
!&gt; transformation.
!&gt;
!&gt; (A, B) must be in generalized Schur canonical form, that is, A and
!&gt; B are both upper triangular.
!&gt;
!&gt; Optionally, the matrices Q and Z of generalized Schur vectors are
!&gt; updated.
!&gt;
!&gt;        Q(in) * A(in) * Z(in)**H = Q(out) * A(out) * Z(out)**H
!&gt;        Q(in) * B(in) * Z(in)**H = Q(out) * B(out) * Z(out)**H
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimensions (LDA,N)
!&gt;          On entry, the matrix A in the pair (A, B).
!&gt;          On exit, the updated matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimensions (LDB,N)
!&gt;          On entry, the matrix B in the pair (A, B).
!&gt;          On exit, the updated matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;          If WANTQ = .TRUE, on entry, the unitary matrix Q. On exit,
!&gt;          the updated matrix Q.
!&gt;          Not referenced if WANTQ = .FALSE..
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= 1;
!&gt;          If WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ,N)
!&gt;          If WANTZ = .TRUE, on entry, the unitary matrix Z. On exit,
!&gt;          the updated matrix Z.
!&gt;          Not referenced if WANTZ = .FALSE..
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1;
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The index to the first block (A11, B11).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           =0:  Successful exit.
!&gt;           =1:  The transformed matrix pair (A, B) would be too far
!&gt;                from generalized Schur form; the problem is ill-
!&gt;                conditioned.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>In the current code both weak and strong stability tests are performed. The user can omit the strong stability test by changing the internal logical parameter WANDS to .FALSE.. See ref. [2] for details.</p>
<p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p>
<p>[1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the Generalized Real Schur Form of a Regular Matrix Pair (A, B), in M.S. Moonen et al (eds), Linear Algebra for Large Scale and Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
<br/> [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified Eigenvalues of a Regular Matrix Pair (A, B) and Condition Estimation: Theory, Algorithms and Software, Report UMINF-94.04, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, 1994. Also as LAPACK Working Note 87. To appear in Numerical Algorithms, 1996.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
