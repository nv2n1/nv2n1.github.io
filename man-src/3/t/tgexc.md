---
title: "tgexc(3)"
name: "tgexc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tgexc/"
description: "tgexc – tgexc: reorder generalized Schur form"
---

<p>tgexc – tgexc: reorder generalized Schur form</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctgexc (wantq, wantz, n, a, lda, b, ldb, q, ldq, z, ldz, ifst, ilst, info) CTGEXC subroutine dtgexc (wantq, wantz, n, a, lda, b, ldb, q, ldq, z, ldz, ifst, ilst, work, lwork, info) DTGEXC subroutine stgexc (wantq, wantz, n, a, lda, b, ldb, q, ldq, z, ldz, ifst, ilst, work, lwork, info) STGEXC subroutine ztgexc (wantq, wantz, n, a, lda, b, ldb, q, ldq, z, ldz, ifst, ilst, info) ZTGEXC</p> <h2>Function Documentation</h2> <h3>subroutine ctgexc (logical wantq, logical wantz, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( ldz, * ) z, integer ldz, integer ifst, integer ilst, integer info)</h3>
<p><b>CTGEXC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTGEXC reorders the generalized Schur decomposition of a complex
!&gt; matrix pair (A,B), using an unitary equivalence transformation
!&gt; (A, B) := Q * (A, B) * Z**H, so that the diagonal block of (A, B) with
!&gt; row index IFST is moved to row ILST.
!&gt;
!&gt; (A, B) must be in generalized Schur canonical form, that is, A and
!&gt; B are both upper triangular.
!&gt;
!&gt; Optionally, the matrices Q and Z of generalized Schur vectors are
!&gt; updated.
!&gt;
!&gt;        Q(in) * A(in) * Z(in)**H = Q(out) * A(out) * Z(out)**H
!&gt;        Q(in) * B(in) * Z(in)**H = Q(out) * B(out) * Z(out)**H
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
!&gt;          On entry, the upper triangular matrix A in the pair (A, B).
!&gt;          On exit, the updated matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the upper triangular matrix B in the pair (A, B).
!&gt;          On exit, the updated matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ = .TRUE., the unitary matrix Q.
!&gt;          On exit, the updated matrix Q.
!&gt;          If WANTQ = .FALSE., Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= 1;
!&gt;          If WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ,N)
!&gt;          On entry, if WANTZ = .TRUE., the unitary matrix Z.
!&gt;          On exit, the updated matrix Z.
!&gt;          If WANTZ = .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1;
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>IFST</i></p>

<pre>!&gt;          IFST is INTEGER
!&gt; </pre>
<p><i>ILST</i></p>

<pre>!&gt;          ILST is INTEGER
!&gt;          Specify the reordering of the diagonal blocks of (A, B).
!&gt;          The block with row index IFST is moved to row ILST, by a
!&gt;          sequence of swapping between adjacent blocks.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           =0:  Successful exit.
!&gt;           &lt;0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;           =1:  The transformed matrix pair (A, B) would be too far
!&gt;                from generalized Schur form; the problem is ill-
!&gt;                conditioned. (A, B) may have been partially reordered,
!&gt;                and ILST points to the first row of the current
!&gt;                position of the block being moved.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p>
<p>[1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the Generalized Real Schur Form of a Regular Matrix Pair (A, B), in M.S. Moonen et al (eds), Linear Algebra for Large Scale and Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
<br/> [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified Eigenvalues of a Regular Matrix Pair (A, B) and Condition Estimation: Theory, Algorithms and Software, Report UMINF - 94.04, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, 1994. Also as LAPACK Working Note 87. To appear in Numerical Algorithms, 1996.
<br/> [3] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software for Solving the Generalized Sylvester Equation and Estimating the Separation between Regular Matrix Pairs, Report UMINF - 93.23, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, December 1993, Revised April 1994, Also as LAPACK working Note 75. To appear in ACM Trans. on Math. Software, Vol 22, No 1, 1996.</p> <h3>subroutine dtgexc (logical wantq, logical wantz, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( ldz, * ) z, integer ldz, integer ifst, integer ilst, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DTGEXC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTGEXC reorders the generalized real Schur decomposition of a real
!&gt; matrix pair (A,B) using an orthogonal equivalence transformation
!&gt;
!&gt;                (A, B) = Q * (A, B) * Z**T,
!&gt;
!&gt; so that the diagonal block of (A, B) with row index IFST is moved
!&gt; to row ILST.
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

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the matrix A in generalized real Schur canonical
!&gt;          form.
!&gt;          On exit, the updated matrix A, again in generalized
!&gt;          real Schur canonical form.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the matrix B in generalized real Schur canonical
!&gt;          form (A,B).
!&gt;          On exit, the updated matrix B, again in generalized
!&gt;          real Schur canonical form (A,B).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ = .TRUE., the orthogonal matrix Q.
!&gt;          On exit, the updated matrix Q.
!&gt;          If WANTQ = .FALSE., Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= 1.
!&gt;          If WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ,N)
!&gt;          On entry, if WANTZ = .TRUE., the orthogonal matrix Z.
!&gt;          On exit, the updated matrix Z.
!&gt;          If WANTZ = .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1.
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>IFST</i></p>

<pre>!&gt;          IFST is INTEGER
!&gt; </pre>
<p><i>ILST</i></p>

<pre>!&gt;          ILST is INTEGER
!&gt;          Specify the reordering of the diagonal blocks of (A, B).
!&gt;          The block with row index IFST is moved to row ILST, by a
!&gt;          sequence of swapping between adjacent blocks.
!&gt;          On exit, if IFST pointed on entry to the second row of
!&gt;          a 2-by-2 block, it is changed to point to the first row;
!&gt;          ILST always points to the first row of the block in its
!&gt;          final position (which may differ from its input value by
!&gt;          +1 or -1). 1 &lt;= IFST, ILST &lt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1 when N &lt;= 1, otherwise LWORK &gt;= 4*N + 16.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           =0:  successful exit.
!&gt;           &lt;0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;           =1:  The transformed matrix pair (A, B) would be too far
!&gt;                from generalized Schur form; the problem is ill-
!&gt;                conditioned. (A, B) may have been partially reordered,
!&gt;                and ILST points to the first row of the current
!&gt;                position of the block being moved.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;  [1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the
!&gt;      Generalized Real Schur Form of a Regular Matrix Pair (A, B), in
!&gt;      M.S. Moonen et al (eds), Linear Algebra for Large Scale and
!&gt;      Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
!&gt; </pre> <h3>subroutine stgexc (logical wantq, logical wantz, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldq, * ) q, integer ldq, real, dimension( ldz, * ) z, integer ldz, integer ifst, integer ilst, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>STGEXC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STGEXC reorders the generalized real Schur decomposition of a real
!&gt; matrix pair (A,B) using an orthogonal equivalence transformation
!&gt;
!&gt;                (A, B) = Q * (A, B) * Z**T,
!&gt;
!&gt; so that the diagonal block of (A, B) with row index IFST is moved
!&gt; to row ILST.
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
!&gt;          On entry, the matrix A in generalized real Schur canonical
!&gt;          form.
!&gt;          On exit, the updated matrix A, again in generalized
!&gt;          real Schur canonical form.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the matrix B in generalized real Schur canonical
!&gt;          form (A,B).
!&gt;          On exit, the updated matrix B, again in generalized
!&gt;          real Schur canonical form (A,B).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ = .TRUE., the orthogonal matrix Q.
!&gt;          On exit, the updated matrix Q.
!&gt;          If WANTQ = .FALSE., Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= 1.
!&gt;          If WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ,N)
!&gt;          On entry, if WANTZ = .TRUE., the orthogonal matrix Z.
!&gt;          On exit, the updated matrix Z.
!&gt;          If WANTZ = .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1.
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>IFST</i></p>

<pre>!&gt;          IFST is INTEGER
!&gt; </pre>
<p><i>ILST</i></p>

<pre>!&gt;          ILST is INTEGER
!&gt;          Specify the reordering of the diagonal blocks of (A, B).
!&gt;          The block with row index IFST is moved to row ILST, by a
!&gt;          sequence of swapping between adjacent blocks.
!&gt;          On exit, if IFST pointed on entry to the second row of
!&gt;          a 2-by-2 block, it is changed to point to the first row;
!&gt;          ILST always points to the first row of the block in its
!&gt;          final position (which may differ from its input value by
!&gt;          +1 or -1). 1 &lt;= IFST, ILST &lt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1 when N &lt;= 1, otherwise LWORK &gt;= 4*N + 16.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           =0:  successful exit.
!&gt;           &lt;0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;           =1:  The transformed matrix pair (A, B) would be too far
!&gt;                from generalized Schur form; the problem is ill-
!&gt;                conditioned. (A, B) may have been partially reordered,
!&gt;                and ILST points to the first row of the current
!&gt;                position of the block being moved.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;  [1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the
!&gt;      Generalized Real Schur Form of a Regular Matrix Pair (A, B), in
!&gt;      M.S. Moonen et al (eds), Linear Algebra for Large Scale and
!&gt;      Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
!&gt; </pre> <h3>subroutine ztgexc (logical wantq, logical wantz, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( ldz, * ) z, integer ldz, integer ifst, integer ilst, integer info)</h3>
<p><b>ZTGEXC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTGEXC reorders the generalized Schur decomposition of a complex
!&gt; matrix pair (A,B), using an unitary equivalence transformation
!&gt; (A, B) := Q * (A, B) * Z**H, so that the diagonal block of (A, B) with
!&gt; row index IFST is moved to row ILST.
!&gt;
!&gt; (A, B) must be in generalized Schur canonical form, that is, A and
!&gt; B are both upper triangular.
!&gt;
!&gt; Optionally, the matrices Q and Z of generalized Schur vectors are
!&gt; updated.
!&gt;
!&gt;        Q(in) * A(in) * Z(in)**H = Q(out) * A(out) * Z(out)**H
!&gt;        Q(in) * B(in) * Z(in)**H = Q(out) * B(out) * Z(out)**H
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

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the upper triangular matrix A in the pair (A, B).
!&gt;          On exit, the updated matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the upper triangular matrix B in the pair (A, B).
!&gt;          On exit, the updated matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ = .TRUE., the unitary matrix Q.
!&gt;          On exit, the updated matrix Q.
!&gt;          If WANTQ = .FALSE., Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= 1;
!&gt;          If WANTQ = .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ,N)
!&gt;          On entry, if WANTZ = .TRUE., the unitary matrix Z.
!&gt;          On exit, the updated matrix Z.
!&gt;          If WANTZ = .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1;
!&gt;          If WANTZ = .TRUE., LDZ &gt;= N.
!&gt; </pre>
<p><i>IFST</i></p>

<pre>!&gt;          IFST is INTEGER
!&gt; </pre>
<p><i>ILST</i></p>

<pre>!&gt;          ILST is INTEGER
!&gt;          Specify the reordering of the diagonal blocks of (A, B).
!&gt;          The block with row index IFST is moved to row ILST, by a
!&gt;          sequence of swapping between adjacent blocks.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           =0:  Successful exit.
!&gt;           &lt;0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;           =1:  The transformed matrix pair (A, B) would be too far
!&gt;                from generalized Schur form; the problem is ill-
!&gt;                conditioned. (A, B) may have been partially reordered,
!&gt;                and ILST points to the first row of the current
!&gt;                position of the block being moved.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p>
<p>[1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the Generalized Real Schur Form of a Regular Matrix Pair (A, B), in M.S. Moonen et al (eds), Linear Algebra for Large Scale and Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
<br/> [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified Eigenvalues of a Regular Matrix Pair (A, B) and Condition Estimation: Theory, Algorithms and Software, Report UMINF - 94.04, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, 1994. Also as LAPACK Working Note 87. To appear in Numerical Algorithms, 1996.
<br/> [3] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software for Solving the Generalized Sylvester Equation and Estimating the Separation between Regular Matrix Pairs, Report UMINF - 93.23, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, December 1993, Revised April 1994, Also as LAPACK working Note 75. To appear in ACM Trans. on Math. Software, Vol 22, No 1, 1996.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
