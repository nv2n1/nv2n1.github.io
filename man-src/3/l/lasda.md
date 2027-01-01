---
title: "lasda(3)"
name: "lasda"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasda/"
description: "lasda – lasda: D&C step: top level solver"
---

<p>lasda – lasda: D&amp;C step: top level solver</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasda (icompq, smlsiz, n, sqre, d, e, u, ldu, vt, k, difl, difr, z, poles, givptr, givcol, ldgcol, perm, givnum, c, s, work, iwork, info) DLASDA computes the singular value decomposition (SVD) of a real upper bidiagonal matrix with diagonal d and off-diagonal e. Used by sbdsdc. subroutine slasda (icompq, smlsiz, n, sqre, d, e, u, ldu, vt, k, difl, difr, z, poles, givptr, givcol, ldgcol, perm, givnum, c, s, work, iwork, info) SLASDA computes the singular value decomposition (SVD) of a real upper bidiagonal matrix with diagonal d and off-diagonal e. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasda (integer icompq, integer smlsiz, integer n, integer sqre, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldu, * ) vt, integer, dimension( * ) k, double precision, dimension( ldu, * ) difl, double precision, dimension( ldu, * ) difr, double precision, dimension( ldu, * ) z, double precision, dimension( ldu, * ) poles, integer, dimension( * ) givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, integer, dimension( ldgcol, * ) perm, double precision, dimension( ldu, * ) givnum, double precision, dimension( * ) c, double precision, dimension( * ) s, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLASDA</b> computes the singular value decomposition (SVD) of a real upper bidiagonal matrix with diagonal d and off-diagonal e. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Using a divide and conquer approach, DLASDA computes the singular
!&gt; value decomposition (SVD) of a real upper bidiagonal N-by-M matrix
!&gt; B with diagonal D and offdiagonal E, where M = N + SQRE. The
!&gt; algorithm computes the singular values in the SVD B = U * S * VT.
!&gt; The orthogonal matrices U and VT are optionally computed in
!&gt; compact form.
!&gt;
!&gt; A related subroutine, DLASD0, computes the singular values and
!&gt; the singular vectors in explicit form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether singular vectors are to be computed
!&gt;         in compact form, as follows
!&gt;         = 0: Compute singular values only.
!&gt;         = 1: Compute singular vectors of upper bidiagonal
!&gt;              matrix in compact form.
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         The maximum size of the subproblems at the bottom of the
!&gt;         computation tree.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The row dimension of the upper bidiagonal matrix. This is
!&gt;         also the dimension of the main diagonal array D.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;         Specifies the column dimension of the bidiagonal matrix.
!&gt;         = 0: The bidiagonal matrix has column dimension M = N;
!&gt;         = 1: The bidiagonal matrix has column dimension M = N + 1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension ( N )
!&gt;         On entry D contains the main diagonal of the bidiagonal
!&gt;         matrix. On exit D, if INFO = 0, contains its singular values.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension ( M-1 )
!&gt;         Contains the subdiagonal entries of the bidiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array,
!&gt;         dimension ( LDU, SMLSIZ ) if ICOMPQ = 1, and not referenced
!&gt;         if ICOMPQ = 0. If ICOMPQ = 1, on exit, U contains the left
!&gt;         singular vector matrices of all subproblems at the bottom
!&gt;         level.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER, LDU = &gt; N.
!&gt;         The leading dimension of arrays U, VT, DIFL, DIFR, POLES,
!&gt;         GIVNUM, and Z.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array,
!&gt;         dimension ( LDU, SMLSIZ+1 ) if ICOMPQ = 1, and not referenced
!&gt;         if ICOMPQ = 0. If ICOMPQ = 1, on exit, VT**T contains the right
!&gt;         singular vector matrices of all subproblems at the bottom
!&gt;         level.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER array,
!&gt;         dimension ( N ) if ICOMPQ = 1 and dimension 1 if ICOMPQ = 0.
!&gt;         If ICOMPQ = 1, on exit, K(I) is the dimension of the I-th
!&gt;         secular equation on the computation tree.
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is DOUBLE PRECISION array, dimension ( LDU, NLVL ),
!&gt;         where NLVL = floor(log_2 (N/SMLSIZ))).
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is DOUBLE PRECISION array,
!&gt;                  dimension ( LDU, 2 * NLVL ) if ICOMPQ = 1 and
!&gt;                  dimension ( N ) if ICOMPQ = 0.
!&gt;         If ICOMPQ = 1, on exit, DIFL(1:N, I) and DIFR(1:N, 2 * I - 1)
!&gt;         record distances between singular values on the I-th
!&gt;         level and singular values on the (I -1)-th level, and
!&gt;         DIFR(1:N, 2 * I ) contains the normalizing factors for
!&gt;         the right singular vector matrix. See DLASD8 for details.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array,
!&gt;                  dimension ( LDU, NLVL ) if ICOMPQ = 1 and
!&gt;                  dimension ( N ) if ICOMPQ = 0.
!&gt;         The first K elements of Z(1, I) contain the components of
!&gt;         the deflation-adjusted updating row vector for subproblems
!&gt;         on the I-th level.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is DOUBLE PRECISION array,
!&gt;         dimension ( LDU, 2 * NLVL ) if ICOMPQ = 1, and not referenced
!&gt;         if ICOMPQ = 0. If ICOMPQ = 1, on exit, POLES(1, 2*I - 1) and
!&gt;         POLES(1, 2*I) contain  the new and old singular values
!&gt;         involved in the secular equations on the I-th level.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array,
!&gt;         dimension ( N ) if ICOMPQ = 1, and not referenced if
!&gt;         ICOMPQ = 0. If ICOMPQ = 1, on exit, GIVPTR( I ) records
!&gt;         the number of Givens rotations performed on the I-th
!&gt;         problem on the computation tree.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array,
!&gt;         dimension ( LDGCOL, 2 * NLVL ) if ICOMPQ = 1, and not
!&gt;         referenced if ICOMPQ = 0. If ICOMPQ = 1, on exit, for each I,
!&gt;         GIVCOL(1, 2 *I - 1) and GIVCOL(1, 2 *I) record the locations
!&gt;         of Givens rotations performed on the I-th level on the
!&gt;         computation tree.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER, LDGCOL = &gt; N.
!&gt;         The leading dimension of arrays GIVCOL and PERM.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array,
!&gt;         dimension ( LDGCOL, NLVL ) if ICOMPQ = 1, and not referenced
!&gt;         if ICOMPQ = 0. If ICOMPQ = 1, on exit, PERM(1, I) records
!&gt;         permutations done on the I-th level of the computation tree.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array,
!&gt;         dimension ( LDU,  2 * NLVL ) if ICOMPQ = 1, and not
!&gt;         referenced if ICOMPQ = 0. If ICOMPQ = 1, on exit, for each I,
!&gt;         GIVNUM(1, 2 *I - 1) and GIVNUM(1, 2 *I) record the C- and S-
!&gt;         values of Givens rotations performed on the I-th level on
!&gt;         the computation tree.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array,
!&gt;         dimension ( N ) if ICOMPQ = 1, and dimension 1 if ICOMPQ = 0.
!&gt;         If ICOMPQ = 1 and the I-th subproblem is not square, on exit,
!&gt;         C( I ) contains the C-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension ( N ) if
!&gt;         ICOMPQ = 1, and dimension 1 if ICOMPQ = 0. If ICOMPQ = 1
!&gt;         and the I-th subproblem is not square, on exit, S( I )
!&gt;         contains the S-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension
!&gt;         (6 * N + (SMLSIZ + 1)*(SMLSIZ + 1)).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (7*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, a singular value did not converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasda (integer icompq, integer smlsiz, integer n, integer sqre, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldu, * ) vt, integer, dimension( * ) k, real, dimension( ldu, * ) difl, real, dimension( ldu, * ) difr, real, dimension( ldu, * ) z, real, dimension( ldu, * ) poles, integer, dimension( * ) givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, integer, dimension( ldgcol, * ) perm, real, dimension( ldu, * ) givnum, real, dimension( * ) c, real, dimension( * ) s, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLASDA</b> computes the singular value decomposition (SVD) of a real upper bidiagonal matrix with diagonal d and off-diagonal e. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Using a divide and conquer approach, SLASDA computes the singular
!&gt; value decomposition (SVD) of a real upper bidiagonal N-by-M matrix
!&gt; B with diagonal D and offdiagonal E, where M = N + SQRE. The
!&gt; algorithm computes the singular values in the SVD B = U * S * VT.
!&gt; The orthogonal matrices U and VT are optionally computed in
!&gt; compact form.
!&gt;
!&gt; A related subroutine, SLASD0, computes the singular values and
!&gt; the singular vectors in explicit form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether singular vectors are to be computed
!&gt;         in compact form, as follows
!&gt;         = 0: Compute singular values only.
!&gt;         = 1: Compute singular vectors of upper bidiagonal
!&gt;              matrix in compact form.
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         The maximum size of the subproblems at the bottom of the
!&gt;         computation tree.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The row dimension of the upper bidiagonal matrix. This is
!&gt;         also the dimension of the main diagonal array D.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;         Specifies the column dimension of the bidiagonal matrix.
!&gt;         = 0: The bidiagonal matrix has column dimension M = N;
!&gt;         = 1: The bidiagonal matrix has column dimension M = N + 1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension ( N )
!&gt;         On entry D contains the main diagonal of the bidiagonal
!&gt;         matrix. On exit D, if INFO = 0, contains its singular values.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension ( M-1 )
!&gt;         Contains the subdiagonal entries of the bidiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array,
!&gt;         dimension ( LDU, SMLSIZ ) if ICOMPQ = 1, and not referenced
!&gt;         if ICOMPQ = 0. If ICOMPQ = 1, on exit, U contains the left
!&gt;         singular vector matrices of all subproblems at the bottom
!&gt;         level.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER, LDU = &gt; N.
!&gt;         The leading dimension of arrays U, VT, DIFL, DIFR, POLES,
!&gt;         GIVNUM, and Z.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array,
!&gt;         dimension ( LDU, SMLSIZ+1 ) if ICOMPQ = 1, and not referenced
!&gt;         if ICOMPQ = 0. If ICOMPQ = 1, on exit, VT**T contains the right
!&gt;         singular vector matrices of all subproblems at the bottom
!&gt;         level.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER array, dimension ( N )
!&gt;         if ICOMPQ = 1 and dimension 1 if ICOMPQ = 0.
!&gt;         If ICOMPQ = 1, on exit, K(I) is the dimension of the I-th
!&gt;         secular equation on the computation tree.
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is REAL array, dimension ( LDU, NLVL ),
!&gt;         where NLVL = floor(log_2 (N/SMLSIZ))).
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is REAL array,
!&gt;                  dimension ( LDU, 2 * NLVL ) if ICOMPQ = 1 and
!&gt;                  dimension ( N ) if ICOMPQ = 0.
!&gt;         If ICOMPQ = 1, on exit, DIFL(1:N, I) and DIFR(1:N, 2 * I - 1)
!&gt;         record distances between singular values on the I-th
!&gt;         level and singular values on the (I -1)-th level, and
!&gt;         DIFR(1:N, 2 * I ) contains the normalizing factors for
!&gt;         the right singular vector matrix. See SLASD8 for details.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array,
!&gt;                  dimension ( LDU, NLVL ) if ICOMPQ = 1 and
!&gt;                  dimension ( N ) if ICOMPQ = 0.
!&gt;         The first K elements of Z(1, I) contain the components of
!&gt;         the deflation-adjusted updating row vector for subproblems
!&gt;         on the I-th level.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is REAL array,
!&gt;         dimension ( LDU, 2 * NLVL ) if ICOMPQ = 1, and not referenced
!&gt;         if ICOMPQ = 0. If ICOMPQ = 1, on exit, POLES(1, 2*I - 1) and
!&gt;         POLES(1, 2*I) contain  the new and old singular values
!&gt;         involved in the secular equations on the I-th level.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array,
!&gt;         dimension ( N ) if ICOMPQ = 1, and not referenced if
!&gt;         ICOMPQ = 0. If ICOMPQ = 1, on exit, GIVPTR( I ) records
!&gt;         the number of Givens rotations performed on the I-th
!&gt;         problem on the computation tree.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array,
!&gt;         dimension ( LDGCOL, 2 * NLVL ) if ICOMPQ = 1, and not
!&gt;         referenced if ICOMPQ = 0. If ICOMPQ = 1, on exit, for each I,
!&gt;         GIVCOL(1, 2 *I - 1) and GIVCOL(1, 2 *I) record the locations
!&gt;         of Givens rotations performed on the I-th level on the
!&gt;         computation tree.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER, LDGCOL = &gt; N.
!&gt;         The leading dimension of arrays GIVCOL and PERM.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( LDGCOL, NLVL )
!&gt;         if ICOMPQ = 1, and not referenced
!&gt;         if ICOMPQ = 0. If ICOMPQ = 1, on exit, PERM(1, I) records
!&gt;         permutations done on the I-th level of the computation tree.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array,
!&gt;         dimension ( LDU,  2 * NLVL ) if ICOMPQ = 1, and not
!&gt;         referenced if ICOMPQ = 0. If ICOMPQ = 1, on exit, for each I,
!&gt;         GIVNUM(1, 2 *I - 1) and GIVNUM(1, 2 *I) record the C- and S-
!&gt;         values of Givens rotations performed on the I-th level on
!&gt;         the computation tree.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array,
!&gt;         dimension ( N ) if ICOMPQ = 1, and dimension 1 if ICOMPQ = 0.
!&gt;         If ICOMPQ = 1 and the I-th subproblem is not square, on exit,
!&gt;         C( I ) contains the C-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension ( N ) if
!&gt;         ICOMPQ = 1, and dimension 1 if ICOMPQ = 0. If ICOMPQ = 1
!&gt;         and the I-th subproblem is not square, on exit, S( I )
!&gt;         contains the S-value of a Givens rotation related to
!&gt;         the right null space of the I-th subproblem.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension
!&gt;         (6 * N + (SMLSIZ + 1)*(SMLSIZ + 1)).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (7*N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, a singular value did not converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
