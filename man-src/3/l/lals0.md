---
title: "lals0(3)"
name: "lals0"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lals0/"
description: "lals0 – lals0: back multiplying factors, step in gelsd"
---

<p>lals0 – lals0: back multiplying factors, step in gelsd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clals0 (icompq, nl, nr, sqre, nrhs, b, ldb, bx, ldbx, perm, givptr, givcol, ldgcol, givnum, ldgnum, poles, difl, difr, z, k, c, s, rwork, info) CLALS0 applies back multiplying factors in solving the least squares problem using divide and conquer SVD approach. Used by sgelsd. subroutine dlals0 (icompq, nl, nr, sqre, nrhs, b, ldb, bx, ldbx, perm, givptr, givcol, ldgcol, givnum, ldgnum, poles, difl, difr, z, k, c, s, work, info) DLALS0 applies back multiplying factors in solving the least squares problem using divide and conquer SVD approach. Used by sgelsd. subroutine slals0 (icompq, nl, nr, sqre, nrhs, b, ldb, bx, ldbx, perm, givptr, givcol, ldgcol, givnum, ldgnum, poles, difl, difr, z, k, c, s, work, info) SLALS0 applies back multiplying factors in solving the least squares problem using divide and conquer SVD approach. Used by sgelsd. subroutine zlals0 (icompq, nl, nr, sqre, nrhs, b, ldb, bx, ldbx, perm, givptr, givcol, ldgcol, givnum, ldgnum, poles, difl, difr, z, k, c, s, rwork, info) ZLALS0 applies back multiplying factors in solving the least squares problem using divide and conquer SVD approach. Used by sgelsd.</p> <h2>Function Documentation</h2> <h3>subroutine clals0 (integer icompq, integer nl, integer nr, integer sqre, integer nrhs, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldbx, * ) bx, integer ldbx, integer, dimension( * ) perm, integer givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, real, dimension( ldgnum, * ) givnum, integer ldgnum, real, dimension( ldgnum, * ) poles, real, dimension( * ) difl, real, dimension( ldgnum, * ) difr, real, dimension( * ) z, integer k, real c, real s, real, dimension( * ) rwork, integer info)</h3>
<p><b>CLALS0</b> applies back multiplying factors in solving the least squares problem using divide and conquer SVD approach. Used by sgelsd.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLALS0 applies back the multiplying factors of either the left or the
!&gt; right singular vector matrix of a diagonal matrix appended by a row
!&gt; to the right hand side matrix B in solving the least squares problem
!&gt; using the divide-and-conquer SVD approach.
!&gt;
!&gt; For the left singular vector matrix, three types of orthogonal
!&gt; matrices are involved:
!&gt;
!&gt; (1L) Givens rotations: the number of such rotations is GIVPTR; the
!&gt;      pairs of columns/rows they were applied to are stored in GIVCOL;
!&gt;      and the C- and S-values of these rotations are stored in GIVNUM.
!&gt;
!&gt; (2L) Permutation. The (NL+1)-st row of B is to be moved to the first
!&gt;      row, and for J=2:N, PERM(J)-th row of B is to be moved to the
!&gt;      J-th row.
!&gt;
!&gt; (3L) The left singular vector matrix of the remaining matrix.
!&gt;
!&gt; For the right singular vector matrix, four types of orthogonal
!&gt; matrices are involved:
!&gt;
!&gt; (1R) The right singular vector matrix of the remaining matrix.
!&gt;
!&gt; (2R) If SQRE = 1, one extra Givens rotation to generate the right
!&gt;      null space.
!&gt;
!&gt; (3R) The inverse transformation of (2L).
!&gt;
!&gt; (4R) The inverse transformation of (1L).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether singular vectors are to be computed in
!&gt;         factored form:
!&gt;         = 0: Left singular vector matrix.
!&gt;         = 1: Right singular vector matrix.
!&gt; </pre>
<p><i>NL</i></p>

<pre>!&gt;          NL is INTEGER
!&gt;         The row dimension of the upper block. NL &gt;= 1.
!&gt; </pre>
<p><i>NR</i></p>

<pre>!&gt;          NR is INTEGER
!&gt;         The row dimension of the lower block. NR &gt;= 1.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;         = 0: the lower block is an NR-by-NR square matrix.
!&gt;         = 1: the lower block is an NR-by-(NR+1) rectangular matrix.
!&gt;
!&gt;         The bidiagonal matrix has row dimension N = NL + NR + 1,
!&gt;         and column dimension M = N + SQRE.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B and BX. NRHS must be at least 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension ( LDB, NRHS )
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem in rows 1 through M. On output, B contains
!&gt;         the solution X in rows 1 through N.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B. LDB must be at least
!&gt;         max(1,MAX( M, N ) ).
!&gt; </pre>
<p><i>BX</i></p>

<pre>!&gt;          BX is COMPLEX array, dimension ( LDBX, NRHS )
!&gt; </pre>
<p><i>LDBX</i></p>

<pre>!&gt;          LDBX is INTEGER
!&gt;         The leading dimension of BX.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( N )
!&gt;         The permutations (from deflation and sorting) applied
!&gt;         to the two blocks.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER
!&gt;         The number of Givens rotations which took place in this
!&gt;         subproblem.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension ( LDGCOL, 2 )
!&gt;         Each pair of numbers indicates a pair of rows/columns
!&gt;         involved in a Givens rotation.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER
!&gt;         The leading dimension of GIVCOL, must be at least N.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension ( LDGNUM, 2 )
!&gt;         Each number indicates the C or S value used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>LDGNUM</i></p>

<pre>!&gt;          LDGNUM is INTEGER
!&gt;         The leading dimension of arrays DIFR, POLES and
!&gt;         GIVNUM, must be at least K.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is REAL array, dimension ( LDGNUM, 2 )
!&gt;         On entry, POLES(1:K, 1) contains the new singular
!&gt;         values obtained from solving the secular equation, and
!&gt;         POLES(1:K, 2) is an array containing the poles in the secular
!&gt;         equation.
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is REAL array, dimension ( K ).
!&gt;         On entry, DIFL(I) is the distance between I-th updated
!&gt;         (undeflated) singular value and the I-th (undeflated) old
!&gt;         singular value.
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is REAL array, dimension ( LDGNUM, 2 ).
!&gt;         On entry, DIFR(I, 1) contains the distances between I-th
!&gt;         updated (undeflated) singular value and the I+1-th
!&gt;         (undeflated) old singular value. And DIFR(I, 2) is the
!&gt;         normalizing factor for the I-th right singular vector.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( K )
!&gt;         Contain the components of the deflation-adjusted updating row
!&gt;         vector.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;         Contains the dimension of the non-deflated matrix,
!&gt;         This is the order of the related secular equation. 1 &lt;= K &lt;=N.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt;         C contains garbage if SQRE =0 and the C-value of a Givens
!&gt;         rotation related to the right null space if SQRE = 1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL
!&gt;         S contains garbage if SQRE =0 and the S-value of a Givens
!&gt;         rotation related to the right null space if SQRE = 1.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension
!&gt;         ( K*(1+NRHS) + 2*NRHS )
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA
<br/>
Osni Marques, LBNL/NERSC, USA
</p> <h3>subroutine dlals0 (integer icompq, integer nl, integer nr, integer sqre, integer nrhs, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldbx, * ) bx, integer ldbx, integer, dimension( * ) perm, integer givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, double precision, dimension( ldgnum, * ) givnum, integer ldgnum, double precision, dimension( ldgnum, * ) poles, double precision, dimension( * ) difl, double precision, dimension( ldgnum, * ) difr, double precision, dimension( * ) z, integer k, double precision c, double precision s, double precision, dimension( * ) work, integer info)</h3>
<p><b>DLALS0</b> applies back multiplying factors in solving the least squares problem using divide and conquer SVD approach. Used by sgelsd.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLALS0 applies back the multiplying factors of either the left or the
!&gt; right singular vector matrix of a diagonal matrix appended by a row
!&gt; to the right hand side matrix B in solving the least squares problem
!&gt; using the divide-and-conquer SVD approach.
!&gt;
!&gt; For the left singular vector matrix, three types of orthogonal
!&gt; matrices are involved:
!&gt;
!&gt; (1L) Givens rotations: the number of such rotations is GIVPTR; the
!&gt;      pairs of columns/rows they were applied to are stored in GIVCOL;
!&gt;      and the C- and S-values of these rotations are stored in GIVNUM.
!&gt;
!&gt; (2L) Permutation. The (NL+1)-st row of B is to be moved to the first
!&gt;      row, and for J=2:N, PERM(J)-th row of B is to be moved to the
!&gt;      J-th row.
!&gt;
!&gt; (3L) The left singular vector matrix of the remaining matrix.
!&gt;
!&gt; For the right singular vector matrix, four types of orthogonal
!&gt; matrices are involved:
!&gt;
!&gt; (1R) The right singular vector matrix of the remaining matrix.
!&gt;
!&gt; (2R) If SQRE = 1, one extra Givens rotation to generate the right
!&gt;      null space.
!&gt;
!&gt; (3R) The inverse transformation of (2L).
!&gt;
!&gt; (4R) The inverse transformation of (1L).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether singular vectors are to be computed in
!&gt;         factored form:
!&gt;         = 0: Left singular vector matrix.
!&gt;         = 1: Right singular vector matrix.
!&gt; </pre>
<p><i>NL</i></p>

<pre>!&gt;          NL is INTEGER
!&gt;         The row dimension of the upper block. NL &gt;= 1.
!&gt; </pre>
<p><i>NR</i></p>

<pre>!&gt;          NR is INTEGER
!&gt;         The row dimension of the lower block. NR &gt;= 1.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;         = 0: the lower block is an NR-by-NR square matrix.
!&gt;         = 1: the lower block is an NR-by-(NR+1) rectangular matrix.
!&gt;
!&gt;         The bidiagonal matrix has row dimension N = NL + NR + 1,
!&gt;         and column dimension M = N + SQRE.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B and BX. NRHS must be at least 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension ( LDB, NRHS )
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem in rows 1 through M. On output, B contains
!&gt;         the solution X in rows 1 through N.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B. LDB must be at least
!&gt;         max(1,MAX( M, N ) ).
!&gt; </pre>
<p><i>BX</i></p>

<pre>!&gt;          BX is DOUBLE PRECISION array, dimension ( LDBX, NRHS )
!&gt; </pre>
<p><i>LDBX</i></p>

<pre>!&gt;          LDBX is INTEGER
!&gt;         The leading dimension of BX.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( N )
!&gt;         The permutations (from deflation and sorting) applied
!&gt;         to the two blocks.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER
!&gt;         The number of Givens rotations which took place in this
!&gt;         subproblem.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension ( LDGCOL, 2 )
!&gt;         Each pair of numbers indicates a pair of rows/columns
!&gt;         involved in a Givens rotation.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER
!&gt;         The leading dimension of GIVCOL, must be at least N.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension ( LDGNUM, 2 )
!&gt;         Each number indicates the C or S value used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>LDGNUM</i></p>

<pre>!&gt;          LDGNUM is INTEGER
!&gt;         The leading dimension of arrays DIFR, POLES and
!&gt;         GIVNUM, must be at least K.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is DOUBLE PRECISION array, dimension ( LDGNUM, 2 )
!&gt;         On entry, POLES(1:K, 1) contains the new singular
!&gt;         values obtained from solving the secular equation, and
!&gt;         POLES(1:K, 2) is an array containing the poles in the secular
!&gt;         equation.
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is DOUBLE PRECISION array, dimension ( K ).
!&gt;         On entry, DIFL(I) is the distance between I-th updated
!&gt;         (undeflated) singular value and the I-th (undeflated) old
!&gt;         singular value.
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is DOUBLE PRECISION array, dimension ( LDGNUM, 2 ).
!&gt;         On entry, DIFR(I, 1) contains the distances between I-th
!&gt;         updated (undeflated) singular value and the I+1-th
!&gt;         (undeflated) old singular value. And DIFR(I, 2) is the
!&gt;         normalizing factor for the I-th right singular vector.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( K )
!&gt;         Contain the components of the deflation-adjusted updating row
!&gt;         vector.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;         Contains the dimension of the non-deflated matrix,
!&gt;         This is the order of the related secular equation. 1 &lt;= K &lt;=N.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt;         C contains garbage if SQRE =0 and the C-value of a Givens
!&gt;         rotation related to the right null space if SQRE = 1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION
!&gt;         S contains garbage if SQRE =0 and the S-value of a Givens
!&gt;         rotation related to the right null space if SQRE = 1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension ( K )
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA
<br/>
Osni Marques, LBNL/NERSC, USA
</p> <h3>subroutine slals0 (integer icompq, integer nl, integer nr, integer sqre, integer nrhs, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldbx, * ) bx, integer ldbx, integer, dimension( * ) perm, integer givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, real, dimension( ldgnum, * ) givnum, integer ldgnum, real, dimension( ldgnum, * ) poles, real, dimension( * ) difl, real, dimension( ldgnum, * ) difr, real, dimension( * ) z, integer k, real c, real s, real, dimension( * ) work, integer info)</h3>
<p><b>SLALS0</b> applies back multiplying factors in solving the least squares problem using divide and conquer SVD approach. Used by sgelsd.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLALS0 applies back the multiplying factors of either the left or the
!&gt; right singular vector matrix of a diagonal matrix appended by a row
!&gt; to the right hand side matrix B in solving the least squares problem
!&gt; using the divide-and-conquer SVD approach.
!&gt;
!&gt; For the left singular vector matrix, three types of orthogonal
!&gt; matrices are involved:
!&gt;
!&gt; (1L) Givens rotations: the number of such rotations is GIVPTR; the
!&gt;      pairs of columns/rows they were applied to are stored in GIVCOL;
!&gt;      and the C- and S-values of these rotations are stored in GIVNUM.
!&gt;
!&gt; (2L) Permutation. The (NL+1)-st row of B is to be moved to the first
!&gt;      row, and for J=2:N, PERM(J)-th row of B is to be moved to the
!&gt;      J-th row.
!&gt;
!&gt; (3L) The left singular vector matrix of the remaining matrix.
!&gt;
!&gt; For the right singular vector matrix, four types of orthogonal
!&gt; matrices are involved:
!&gt;
!&gt; (1R) The right singular vector matrix of the remaining matrix.
!&gt;
!&gt; (2R) If SQRE = 1, one extra Givens rotation to generate the right
!&gt;      null space.
!&gt;
!&gt; (3R) The inverse transformation of (2L).
!&gt;
!&gt; (4R) The inverse transformation of (1L).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether singular vectors are to be computed in
!&gt;         factored form:
!&gt;         = 0: Left singular vector matrix.
!&gt;         = 1: Right singular vector matrix.
!&gt; </pre>
<p><i>NL</i></p>

<pre>!&gt;          NL is INTEGER
!&gt;         The row dimension of the upper block. NL &gt;= 1.
!&gt; </pre>
<p><i>NR</i></p>

<pre>!&gt;          NR is INTEGER
!&gt;         The row dimension of the lower block. NR &gt;= 1.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;         = 0: the lower block is an NR-by-NR square matrix.
!&gt;         = 1: the lower block is an NR-by-(NR+1) rectangular matrix.
!&gt;
!&gt;         The bidiagonal matrix has row dimension N = NL + NR + 1,
!&gt;         and column dimension M = N + SQRE.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B and BX. NRHS must be at least 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension ( LDB, NRHS )
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem in rows 1 through M. On output, B contains
!&gt;         the solution X in rows 1 through N.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B. LDB must be at least
!&gt;         max(1,MAX( M, N ) ).
!&gt; </pre>
<p><i>BX</i></p>

<pre>!&gt;          BX is REAL array, dimension ( LDBX, NRHS )
!&gt; </pre>
<p><i>LDBX</i></p>

<pre>!&gt;          LDBX is INTEGER
!&gt;         The leading dimension of BX.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( N )
!&gt;         The permutations (from deflation and sorting) applied
!&gt;         to the two blocks.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER
!&gt;         The number of Givens rotations which took place in this
!&gt;         subproblem.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension ( LDGCOL, 2 )
!&gt;         Each pair of numbers indicates a pair of rows/columns
!&gt;         involved in a Givens rotation.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER
!&gt;         The leading dimension of GIVCOL, must be at least N.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension ( LDGNUM, 2 )
!&gt;         Each number indicates the C or S value used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>LDGNUM</i></p>

<pre>!&gt;          LDGNUM is INTEGER
!&gt;         The leading dimension of arrays DIFR, POLES and
!&gt;         GIVNUM, must be at least K.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is REAL array, dimension ( LDGNUM, 2 )
!&gt;         On entry, POLES(1:K, 1) contains the new singular
!&gt;         values obtained from solving the secular equation, and
!&gt;         POLES(1:K, 2) is an array containing the poles in the secular
!&gt;         equation.
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is REAL array, dimension ( K ).
!&gt;         On entry, DIFL(I) is the distance between I-th updated
!&gt;         (undeflated) singular value and the I-th (undeflated) old
!&gt;         singular value.
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is REAL array, dimension ( LDGNUM, 2 ).
!&gt;         On entry, DIFR(I, 1) contains the distances between I-th
!&gt;         updated (undeflated) singular value and the I+1-th
!&gt;         (undeflated) old singular value. And DIFR(I, 2) is the
!&gt;         normalizing factor for the I-th right singular vector.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( K )
!&gt;         Contain the components of the deflation-adjusted updating row
!&gt;         vector.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;         Contains the dimension of the non-deflated matrix,
!&gt;         This is the order of the related secular equation. 1 &lt;= K &lt;=N.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt;         C contains garbage if SQRE =0 and the C-value of a Givens
!&gt;         rotation related to the right null space if SQRE = 1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL
!&gt;         S contains garbage if SQRE =0 and the S-value of a Givens
!&gt;         rotation related to the right null space if SQRE = 1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension ( K )
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA
<br/>
Osni Marques, LBNL/NERSC, USA
</p> <h3>subroutine zlals0 (integer icompq, integer nl, integer nr, integer sqre, integer nrhs, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldbx, * ) bx, integer ldbx, integer, dimension( * ) perm, integer givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, double precision, dimension( ldgnum, * ) givnum, integer ldgnum, double precision, dimension( ldgnum, * ) poles, double precision, dimension( * ) difl, double precision, dimension( ldgnum, * ) difr, double precision, dimension( * ) z, integer k, double precision c, double precision s, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZLALS0</b> applies back multiplying factors in solving the least squares problem using divide and conquer SVD approach. Used by sgelsd.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLALS0 applies back the multiplying factors of either the left or the
!&gt; right singular vector matrix of a diagonal matrix appended by a row
!&gt; to the right hand side matrix B in solving the least squares problem
!&gt; using the divide-and-conquer SVD approach.
!&gt;
!&gt; For the left singular vector matrix, three types of orthogonal
!&gt; matrices are involved:
!&gt;
!&gt; (1L) Givens rotations: the number of such rotations is GIVPTR; the
!&gt;      pairs of columns/rows they were applied to are stored in GIVCOL;
!&gt;      and the C- and S-values of these rotations are stored in GIVNUM.
!&gt;
!&gt; (2L) Permutation. The (NL+1)-st row of B is to be moved to the first
!&gt;      row, and for J=2:N, PERM(J)-th row of B is to be moved to the
!&gt;      J-th row.
!&gt;
!&gt; (3L) The left singular vector matrix of the remaining matrix.
!&gt;
!&gt; For the right singular vector matrix, four types of orthogonal
!&gt; matrices are involved:
!&gt;
!&gt; (1R) The right singular vector matrix of the remaining matrix.
!&gt;
!&gt; (2R) If SQRE = 1, one extra Givens rotation to generate the right
!&gt;      null space.
!&gt;
!&gt; (3R) The inverse transformation of (2L).
!&gt;
!&gt; (4R) The inverse transformation of (1L).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether singular vectors are to be computed in
!&gt;         factored form:
!&gt;         = 0: Left singular vector matrix.
!&gt;         = 1: Right singular vector matrix.
!&gt; </pre>
<p><i>NL</i></p>

<pre>!&gt;          NL is INTEGER
!&gt;         The row dimension of the upper block. NL &gt;= 1.
!&gt; </pre>
<p><i>NR</i></p>

<pre>!&gt;          NR is INTEGER
!&gt;         The row dimension of the lower block. NR &gt;= 1.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;         = 0: the lower block is an NR-by-NR square matrix.
!&gt;         = 1: the lower block is an NR-by-(NR+1) rectangular matrix.
!&gt;
!&gt;         The bidiagonal matrix has row dimension N = NL + NR + 1,
!&gt;         and column dimension M = N + SQRE.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B and BX. NRHS must be at least 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension ( LDB, NRHS )
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem in rows 1 through M. On output, B contains
!&gt;         the solution X in rows 1 through N.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B. LDB must be at least
!&gt;         max(1,MAX( M, N ) ).
!&gt; </pre>
<p><i>BX</i></p>

<pre>!&gt;          BX is COMPLEX*16 array, dimension ( LDBX, NRHS )
!&gt; </pre>
<p><i>LDBX</i></p>

<pre>!&gt;          LDBX is INTEGER
!&gt;         The leading dimension of BX.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( N )
!&gt;         The permutations (from deflation and sorting) applied
!&gt;         to the two blocks.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER
!&gt;         The number of Givens rotations which took place in this
!&gt;         subproblem.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension ( LDGCOL, 2 )
!&gt;         Each pair of numbers indicates a pair of rows/columns
!&gt;         involved in a Givens rotation.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER
!&gt;         The leading dimension of GIVCOL, must be at least N.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension ( LDGNUM, 2 )
!&gt;         Each number indicates the C or S value used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>LDGNUM</i></p>

<pre>!&gt;          LDGNUM is INTEGER
!&gt;         The leading dimension of arrays DIFR, POLES and
!&gt;         GIVNUM, must be at least K.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is DOUBLE PRECISION array, dimension ( LDGNUM, 2 )
!&gt;         On entry, POLES(1:K, 1) contains the new singular
!&gt;         values obtained from solving the secular equation, and
!&gt;         POLES(1:K, 2) is an array containing the poles in the secular
!&gt;         equation.
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is DOUBLE PRECISION array, dimension ( K ).
!&gt;         On entry, DIFL(I) is the distance between I-th updated
!&gt;         (undeflated) singular value and the I-th (undeflated) old
!&gt;         singular value.
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is DOUBLE PRECISION array, dimension ( LDGNUM, 2 ).
!&gt;         On entry, DIFR(I, 1) contains the distances between I-th
!&gt;         updated (undeflated) singular value and the I+1-th
!&gt;         (undeflated) old singular value. And DIFR(I, 2) is the
!&gt;         normalizing factor for the I-th right singular vector.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( K )
!&gt;         Contain the components of the deflation-adjusted updating row
!&gt;         vector.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;         Contains the dimension of the non-deflated matrix,
!&gt;         This is the order of the related secular equation. 1 &lt;= K &lt;=N.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt;         C contains garbage if SQRE =0 and the C-value of a Givens
!&gt;         rotation related to the right null space if SQRE = 1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION
!&gt;         S contains garbage if SQRE =0 and the S-value of a Givens
!&gt;         rotation related to the right null space if SQRE = 1.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension
!&gt;         ( K*(1+NRHS) + 2*NRHS )
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA
<br/>
Osni Marques, LBNL/NERSC, USA
</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
