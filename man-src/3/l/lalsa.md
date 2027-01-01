---
title: "lalsa(3)"
name: "lalsa"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lalsa/"
description: "lalsa – lalsa: SVD of coefficient matrix, step in gelsd"
---

<p>lalsa – lalsa: SVD of coefficient matrix, step in gelsd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clalsa (icompq, smlsiz, n, nrhs, b, ldb, bx, ldbx, u, ldu, vt, k, difl, difr, z, poles, givptr, givcol, ldgcol, perm, givnum, c, s, rwork, iwork, info) CLALSA computes the SVD of the coefficient matrix in compact form. Used by sgelsd. subroutine dlalsa (icompq, smlsiz, n, nrhs, b, ldb, bx, ldbx, u, ldu, vt, k, difl, difr, z, poles, givptr, givcol, ldgcol, perm, givnum, c, s, work, iwork, info) DLALSA computes the SVD of the coefficient matrix in compact form. Used by sgelsd. subroutine slalsa (icompq, smlsiz, n, nrhs, b, ldb, bx, ldbx, u, ldu, vt, k, difl, difr, z, poles, givptr, givcol, ldgcol, perm, givnum, c, s, work, iwork, info) SLALSA computes the SVD of the coefficient matrix in compact form. Used by sgelsd. subroutine zlalsa (icompq, smlsiz, n, nrhs, b, ldb, bx, ldbx, u, ldu, vt, k, difl, difr, z, poles, givptr, givcol, ldgcol, perm, givnum, c, s, rwork, iwork, info) ZLALSA computes the SVD of the coefficient matrix in compact form. Used by sgelsd.</p> <h2>Function Documentation</h2> <h3>subroutine clalsa (integer icompq, integer smlsiz, integer n, integer nrhs, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldbx, * ) bx, integer ldbx, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldu, * ) vt, integer, dimension( * ) k, real, dimension( ldu, * ) difl, real, dimension( ldu, * ) difr, real, dimension( ldu, * ) z, real, dimension( ldu, * ) poles, integer, dimension( * ) givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, integer, dimension( ldgcol, * ) perm, real, dimension( ldu, * ) givnum, real, dimension( * ) c, real, dimension( * ) s, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>CLALSA</b> computes the SVD of the coefficient matrix in compact form. Used by sgelsd.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLALSA is an intermediate step in solving the least squares problem
!&gt; by computing the SVD of the coefficient matrix in compact form (The
!&gt; singular vectors are computed as products of simple orthogonal
!&gt; matrices.).
!&gt;
!&gt; If ICOMPQ = 0, CLALSA applies the inverse of the left singular vector
!&gt; matrix of an upper bidiagonal matrix to the right hand side; and if
!&gt; ICOMPQ = 1, CLALSA applies the right singular vector matrix to the
!&gt; right hand side. The singular vector matrices were generated in
!&gt; compact form by CLALSA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether the left or the right singular vector
!&gt;         matrix is involved.
!&gt;         = 0: Left singular vector matrix
!&gt;         = 1: Right singular vector matrix
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         The maximum size of the subproblems at the bottom of the
!&gt;         computation tree.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The row and column dimensions of the upper bidiagonal matrix.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B and BX. NRHS must be at least 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension ( LDB, NRHS )
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem in rows 1 through M.
!&gt;         On output, B contains the solution X in rows 1 through N.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B in the calling subprogram.
!&gt;         LDB must be at least max(1,MAX( M, N ) ).
!&gt; </pre>
<p><i>BX</i></p>

<pre>!&gt;          BX is COMPLEX array, dimension ( LDBX, NRHS )
!&gt;         On exit, the result of applying the left or right singular
!&gt;         vector matrix to B.
!&gt; </pre>
<p><i>LDBX</i></p>

<pre>!&gt;          LDBX is INTEGER
!&gt;         The leading dimension of BX.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension ( LDU, SMLSIZ ).
!&gt;         On entry, U contains the left singular vector matrices of all
!&gt;         subproblems at the bottom level.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER, LDU = &gt; N.
!&gt;         The leading dimension of arrays U, VT, DIFL, DIFR,
!&gt;         POLES, GIVNUM, and Z.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension ( LDU, SMLSIZ+1 ).
!&gt;         On entry, VT**H contains the right singular vector matrices of
!&gt;         all subproblems at the bottom level.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER array, dimension ( N ).
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is REAL array, dimension ( LDU, NLVL ).
!&gt;         where NLVL = INT(log_2 (N/(SMLSIZ+1))) + 1.
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is REAL array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, DIFL(*, I) and DIFR(*, 2 * I -1) record
!&gt;         distances between singular values on the I-th level and
!&gt;         singular values on the (I -1)-th level, and DIFR(*, 2 * I)
!&gt;         record the normalizing factors of the right singular vectors
!&gt;         matrices of subproblems on I-th level.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( LDU, NLVL ).
!&gt;         On entry, Z(1, I) contains the components of the deflation-
!&gt;         adjusted updating row vector for subproblems on the I-th
!&gt;         level.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is REAL array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, POLES(*, 2 * I -1: 2 * I) contains the new and old
!&gt;         singular values involved in the secular equations on the I-th
!&gt;         level.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array, dimension ( N ).
!&gt;         On entry, GIVPTR( I ) records the number of Givens
!&gt;         rotations performed on the I-th problem on the computation
!&gt;         tree.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension ( LDGCOL, 2 * NLVL ).
!&gt;         On entry, for each I, GIVCOL(*, 2 * I - 1: 2 * I) records the
!&gt;         locations of Givens rotations performed on the I-th level on
!&gt;         the computation tree.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER, LDGCOL = &gt; N.
!&gt;         The leading dimension of arrays GIVCOL and PERM.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( LDGCOL, NLVL ).
!&gt;         On entry, PERM(*, I) records permutations done on the I-th
!&gt;         level of the computation tree.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, GIVNUM(*, 2 *I -1 : 2 * I) records the C- and S-
!&gt;         values of Givens rotations performed on the I-th level on the
!&gt;         computation tree.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension ( N ).
!&gt;         On entry, if the I-th subproblem is not square,
!&gt;         C( I ) contains the C-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension ( N ).
!&gt;         On entry, if the I-th subproblem is not square,
!&gt;         S( I ) contains the S-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension at least
!&gt;         MAX( (SMLSZ+1)*NRHS*3, N*(1+NRHS) + 2*NRHS ).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (3*N)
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
</p> <h3>subroutine dlalsa (integer icompq, integer smlsiz, integer n, integer nrhs, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldbx, * ) bx, integer ldbx, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldu, * ) vt, integer, dimension( * ) k, double precision, dimension( ldu, * ) difl, double precision, dimension( ldu, * ) difr, double precision, dimension( ldu, * ) z, double precision, dimension( ldu, * ) poles, integer, dimension( * ) givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, integer, dimension( ldgcol, * ) perm, double precision, dimension( ldu, * ) givnum, double precision, dimension( * ) c, double precision, dimension( * ) s, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLALSA</b> computes the SVD of the coefficient matrix in compact form. Used by sgelsd.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLALSA is an intermediate step in solving the least squares problem
!&gt; by computing the SVD of the coefficient matrix in compact form (The
!&gt; singular vectors are computed as products of simple orthogonal
!&gt; matrices.).
!&gt;
!&gt; If ICOMPQ = 0, DLALSA applies the inverse of the left singular vector
!&gt; matrix of an upper bidiagonal matrix to the right hand side; and if
!&gt; ICOMPQ = 1, DLALSA applies the right singular vector matrix to the
!&gt; right hand side. The singular vector matrices were generated in
!&gt; compact form by DLALSA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether the left or the right singular vector
!&gt;         matrix is involved.
!&gt;         = 0: Left singular vector matrix
!&gt;         = 1: Right singular vector matrix
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         The maximum size of the subproblems at the bottom of the
!&gt;         computation tree.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The row and column dimensions of the upper bidiagonal matrix.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B and BX. NRHS must be at least 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension ( LDB, NRHS )
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem in rows 1 through M.
!&gt;         On output, B contains the solution X in rows 1 through N.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B in the calling subprogram.
!&gt;         LDB must be at least max(1,MAX( M, N ) ).
!&gt; </pre>
<p><i>BX</i></p>

<pre>!&gt;          BX is DOUBLE PRECISION array, dimension ( LDBX, NRHS )
!&gt;         On exit, the result of applying the left or right singular
!&gt;         vector matrix to B.
!&gt; </pre>
<p><i>LDBX</i></p>

<pre>!&gt;          LDBX is INTEGER
!&gt;         The leading dimension of BX.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension ( LDU, SMLSIZ ).
!&gt;         On entry, U contains the left singular vector matrices of all
!&gt;         subproblems at the bottom level.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER, LDU = &gt; N.
!&gt;         The leading dimension of arrays U, VT, DIFL, DIFR,
!&gt;         POLES, GIVNUM, and Z.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension ( LDU, SMLSIZ+1 ).
!&gt;         On entry, VT**T contains the right singular vector matrices of
!&gt;         all subproblems at the bottom level.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER array, dimension ( N ).
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is DOUBLE PRECISION array, dimension ( LDU, NLVL ).
!&gt;         where NLVL = INT(log_2 (N/(SMLSIZ+1))) + 1.
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is DOUBLE PRECISION array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, DIFL(*, I) and DIFR(*, 2 * I -1) record
!&gt;         distances between singular values on the I-th level and
!&gt;         singular values on the (I -1)-th level, and DIFR(*, 2 * I)
!&gt;         record the normalizing factors of the right singular vectors
!&gt;         matrices of subproblems on I-th level.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( LDU, NLVL ).
!&gt;         On entry, Z(1, I) contains the components of the deflation-
!&gt;         adjusted updating row vector for subproblems on the I-th
!&gt;         level.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is DOUBLE PRECISION array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, POLES(*, 2 * I -1: 2 * I) contains the new and old
!&gt;         singular values involved in the secular equations on the I-th
!&gt;         level.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array, dimension ( N ).
!&gt;         On entry, GIVPTR( I ) records the number of Givens
!&gt;         rotations performed on the I-th problem on the computation
!&gt;         tree.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension ( LDGCOL, 2 * NLVL ).
!&gt;         On entry, for each I, GIVCOL(*, 2 * I - 1: 2 * I) records the
!&gt;         locations of Givens rotations performed on the I-th level on
!&gt;         the computation tree.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER, LDGCOL = &gt; N.
!&gt;         The leading dimension of arrays GIVCOL and PERM.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( LDGCOL, NLVL ).
!&gt;         On entry, PERM(*, I) records permutations done on the I-th
!&gt;         level of the computation tree.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, GIVNUM(*, 2 *I -1 : 2 * I) records the C- and S-
!&gt;         values of Givens rotations performed on the I-th level on the
!&gt;         computation tree.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension ( N ).
!&gt;         On entry, if the I-th subproblem is not square,
!&gt;         C( I ) contains the C-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension ( N ).
!&gt;         On entry, if the I-th subproblem is not square,
!&gt;         S( I ) contains the S-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (3*N)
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
</p> <h3>subroutine slalsa (integer icompq, integer smlsiz, integer n, integer nrhs, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldbx, * ) bx, integer ldbx, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldu, * ) vt, integer, dimension( * ) k, real, dimension( ldu, * ) difl, real, dimension( ldu, * ) difr, real, dimension( ldu, * ) z, real, dimension( ldu, * ) poles, integer, dimension( * ) givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, integer, dimension( ldgcol, * ) perm, real, dimension( ldu, * ) givnum, real, dimension( * ) c, real, dimension( * ) s, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLALSA</b> computes the SVD of the coefficient matrix in compact form. Used by sgelsd.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLALSA is an intermediate step in solving the least squares problem
!&gt; by computing the SVD of the coefficient matrix in compact form (The
!&gt; singular vectors are computed as products of simple orthogonal
!&gt; matrices.).
!&gt;
!&gt; If ICOMPQ = 0, SLALSA applies the inverse of the left singular vector
!&gt; matrix of an upper bidiagonal matrix to the right hand side; and if
!&gt; ICOMPQ = 1, SLALSA applies the right singular vector matrix to the
!&gt; right hand side. The singular vector matrices were generated in
!&gt; compact form by SLALSA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether the left or the right singular vector
!&gt;         matrix is involved.
!&gt;         = 0: Left singular vector matrix
!&gt;         = 1: Right singular vector matrix
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         The maximum size of the subproblems at the bottom of the
!&gt;         computation tree.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The row and column dimensions of the upper bidiagonal matrix.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B and BX. NRHS must be at least 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension ( LDB, NRHS )
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem in rows 1 through M.
!&gt;         On output, B contains the solution X in rows 1 through N.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B in the calling subprogram.
!&gt;         LDB must be at least max(1,MAX( M, N ) ).
!&gt; </pre>
<p><i>BX</i></p>

<pre>!&gt;          BX is REAL array, dimension ( LDBX, NRHS )
!&gt;         On exit, the result of applying the left or right singular
!&gt;         vector matrix to B.
!&gt; </pre>
<p><i>LDBX</i></p>

<pre>!&gt;          LDBX is INTEGER
!&gt;         The leading dimension of BX.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension ( LDU, SMLSIZ ).
!&gt;         On entry, U contains the left singular vector matrices of all
!&gt;         subproblems at the bottom level.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER, LDU = &gt; N.
!&gt;         The leading dimension of arrays U, VT, DIFL, DIFR,
!&gt;         POLES, GIVNUM, and Z.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension ( LDU, SMLSIZ+1 ).
!&gt;         On entry, VT**T contains the right singular vector matrices of
!&gt;         all subproblems at the bottom level.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER array, dimension ( N ).
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is REAL array, dimension ( LDU, NLVL ).
!&gt;         where NLVL = INT(log_2 (N/(SMLSIZ+1))) + 1.
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is REAL array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, DIFL(*, I) and DIFR(*, 2 * I -1) record
!&gt;         distances between singular values on the I-th level and
!&gt;         singular values on the (I -1)-th level, and DIFR(*, 2 * I)
!&gt;         record the normalizing factors of the right singular vectors
!&gt;         matrices of subproblems on I-th level.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( LDU, NLVL ).
!&gt;         On entry, Z(1, I) contains the components of the deflation-
!&gt;         adjusted updating row vector for subproblems on the I-th
!&gt;         level.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is REAL array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, POLES(*, 2 * I -1: 2 * I) contains the new and old
!&gt;         singular values involved in the secular equations on the I-th
!&gt;         level.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array, dimension ( N ).
!&gt;         On entry, GIVPTR( I ) records the number of Givens
!&gt;         rotations performed on the I-th problem on the computation
!&gt;         tree.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension ( LDGCOL, 2 * NLVL ).
!&gt;         On entry, for each I, GIVCOL(*, 2 * I - 1: 2 * I) records the
!&gt;         locations of Givens rotations performed on the I-th level on
!&gt;         the computation tree.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER, LDGCOL = &gt; N.
!&gt;         The leading dimension of arrays GIVCOL and PERM.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( LDGCOL, NLVL ).
!&gt;         On entry, PERM(*, I) records permutations done on the I-th
!&gt;         level of the computation tree.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, GIVNUM(*, 2 *I -1 : 2 * I) records the C- and S-
!&gt;         values of Givens rotations performed on the I-th level on the
!&gt;         computation tree.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension ( N ).
!&gt;         On entry, if the I-th subproblem is not square,
!&gt;         C( I ) contains the C-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension ( N ).
!&gt;         On entry, if the I-th subproblem is not square,
!&gt;         S( I ) contains the S-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (3*N)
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
</p> <h3>subroutine zlalsa (integer icompq, integer smlsiz, integer n, integer nrhs, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldbx, * ) bx, integer ldbx, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldu, * ) vt, integer, dimension( * ) k, double precision, dimension( ldu, * ) difl, double precision, dimension( ldu, * ) difr, double precision, dimension( ldu, * ) z, double precision, dimension( ldu, * ) poles, integer, dimension( * ) givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, integer, dimension( ldgcol, * ) perm, double precision, dimension( ldu, * ) givnum, double precision, dimension( * ) c, double precision, dimension( * ) s, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>ZLALSA</b> computes the SVD of the coefficient matrix in compact form. Used by sgelsd.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLALSA is an intermediate step in solving the least squares problem
!&gt; by computing the SVD of the coefficient matrix in compact form (The
!&gt; singular vectors are computed as products of simple orthogonal
!&gt; matrices.).
!&gt;
!&gt; If ICOMPQ = 0, ZLALSA applies the inverse of the left singular vector
!&gt; matrix of an upper bidiagonal matrix to the right hand side; and if
!&gt; ICOMPQ = 1, ZLALSA applies the right singular vector matrix to the
!&gt; right hand side. The singular vector matrices were generated in
!&gt; compact form by ZLALSA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether the left or the right singular vector
!&gt;         matrix is involved.
!&gt;         = 0: Left singular vector matrix
!&gt;         = 1: Right singular vector matrix
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         The maximum size of the subproblems at the bottom of the
!&gt;         computation tree.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The row and column dimensions of the upper bidiagonal matrix.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B and BX. NRHS must be at least 1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension ( LDB, NRHS )
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem in rows 1 through M.
!&gt;         On output, B contains the solution X in rows 1 through N.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B in the calling subprogram.
!&gt;         LDB must be at least max(1,MAX( M, N ) ).
!&gt; </pre>
<p><i>BX</i></p>

<pre>!&gt;          BX is COMPLEX*16 array, dimension ( LDBX, NRHS )
!&gt;         On exit, the result of applying the left or right singular
!&gt;         vector matrix to B.
!&gt; </pre>
<p><i>LDBX</i></p>

<pre>!&gt;          LDBX is INTEGER
!&gt;         The leading dimension of BX.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension ( LDU, SMLSIZ ).
!&gt;         On entry, U contains the left singular vector matrices of all
!&gt;         subproblems at the bottom level.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER, LDU = &gt; N.
!&gt;         The leading dimension of arrays U, VT, DIFL, DIFR,
!&gt;         POLES, GIVNUM, and Z.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension ( LDU, SMLSIZ+1 ).
!&gt;         On entry, VT**H contains the right singular vector matrices of
!&gt;         all subproblems at the bottom level.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER array, dimension ( N ).
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is DOUBLE PRECISION array, dimension ( LDU, NLVL ).
!&gt;         where NLVL = INT(log_2 (N/(SMLSIZ+1))) + 1.
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is DOUBLE PRECISION array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, DIFL(*, I) and DIFR(*, 2 * I -1) record
!&gt;         distances between singular values on the I-th level and
!&gt;         singular values on the (I -1)-th level, and DIFR(*, 2 * I)
!&gt;         record the normalizing factors of the right singular vectors
!&gt;         matrices of subproblems on I-th level.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( LDU, NLVL ).
!&gt;         On entry, Z(1, I) contains the components of the deflation-
!&gt;         adjusted updating row vector for subproblems on the I-th
!&gt;         level.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is DOUBLE PRECISION array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, POLES(*, 2 * I -1: 2 * I) contains the new and old
!&gt;         singular values involved in the secular equations on the I-th
!&gt;         level.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array, dimension ( N ).
!&gt;         On entry, GIVPTR( I ) records the number of Givens
!&gt;         rotations performed on the I-th problem on the computation
!&gt;         tree.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension ( LDGCOL, 2 * NLVL ).
!&gt;         On entry, for each I, GIVCOL(*, 2 * I - 1: 2 * I) records the
!&gt;         locations of Givens rotations performed on the I-th level on
!&gt;         the computation tree.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER, LDGCOL = &gt; N.
!&gt;         The leading dimension of arrays GIVCOL and PERM.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( LDGCOL, NLVL ).
!&gt;         On entry, PERM(*, I) records permutations done on the I-th
!&gt;         level of the computation tree.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension ( LDU, 2 * NLVL ).
!&gt;         On entry, GIVNUM(*, 2 *I -1 : 2 * I) records the C- and S-
!&gt;         values of Givens rotations performed on the I-th level on the
!&gt;         computation tree.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension ( N ).
!&gt;         On entry, if the I-th subproblem is not square,
!&gt;         C( I ) contains the C-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension ( N ).
!&gt;         On entry, if the I-th subproblem is not square,
!&gt;         S( I ) contains the S-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension at least
!&gt;         MAX( (SMLSZ+1)*NRHS*3, N*(1+NRHS) + 2*NRHS ).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (3*N)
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
