---
title: "lasd2(3)"
name: "lasd2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasd2/"
description: "lasd2 – lasd2: D&C step: deflation"
---

<p>lasd2 – lasd2: D&amp;C step: deflation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasd2 (nl, nr, sqre, k, d, z, alpha, beta, u, ldu, vt, ldvt, dsigma, u2, ldu2, vt2, ldvt2, idxp, idx, idxc, idxq, coltyp, info) DLASD2 merges the two sets of singular values together into a single sorted set. Used by sbdsdc. subroutine slasd2 (nl, nr, sqre, k, d, z, alpha, beta, u, ldu, vt, ldvt, dsigma, u2, ldu2, vt2, ldvt2, idxp, idx, idxc, idxq, coltyp, info) SLASD2 merges the two sets of singular values together into a single sorted set. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasd2 (integer nl, integer nr, integer sqre, integer k, double precision, dimension( * ) d, double precision, dimension( * ) z, double precision alpha, double precision beta, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldvt, * ) vt, integer ldvt, double precision, dimension( * ) dsigma, double precision, dimension( ldu2, * ) u2, integer ldu2, double precision, dimension( ldvt2, * ) vt2, integer ldvt2, integer, dimension( * ) idxp, integer, dimension( * ) idx, integer, dimension( * ) idxc, integer, dimension( * ) idxq, integer, dimension( * ) coltyp, integer info)</h3>
<p><b>DLASD2</b> merges the two sets of singular values together into a single sorted set. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASD2 merges the two sets of singular values together into a single
!&gt; sorted set.  Then it tries to deflate the size of the problem.
!&gt; There are two ways in which deflation can occur:  when two or more
!&gt; singular values are close together or if there is a tiny entry in the
!&gt; Z vector.  For each such occurrence the order of the related secular
!&gt; equation problem is reduced by one.
!&gt;
!&gt; DLASD2 is called from DLASD1.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NL</i></p>
<pre>!&gt;          NL is INTEGER
!&gt;         The row dimension of the upper block.  NL &gt;= 1.
!&gt; </pre>
<p><i>NR</i></p>

<pre>!&gt;          NR is INTEGER
!&gt;         The row dimension of the lower block.  NR &gt;= 1.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;         = 0: the lower block is an NR-by-NR square matrix.
!&gt;         = 1: the lower block is an NR-by-(NR+1) rectangular matrix.
!&gt;
!&gt;         The bidiagonal matrix has N = NL + NR + 1 rows and
!&gt;         M = N + SQRE &gt;= N columns.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;         Contains the dimension of the non-deflated matrix,
!&gt;         This is the order of the related secular equation. 1 &lt;= K &lt;=N.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension(N)
!&gt;         On entry D contains the singular values of the two submatrices
!&gt;         to be combined.  On exit D contains the trailing (N-K) updated
!&gt;         singular values (those which were deflated) sorted into
!&gt;         increasing order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension(N)
!&gt;         On exit Z contains the updating row vector in the secular
!&gt;         equation.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION
!&gt;         Contains the diagonal element associated with the added row.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION
!&gt;         Contains the off-diagonal element associated with the added
!&gt;         row.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension(LDU,N)
!&gt;         On entry U contains the left singular vectors of two
!&gt;         submatrices in the two square blocks with corners at (1,1),
!&gt;         (NL, NL), and (NL+2, NL+2), (N,N).
!&gt;         On exit U contains the trailing (N-K) updated left singular
!&gt;         vectors (those which were deflated) in its last N-K columns.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;         The leading dimension of the array U.  LDU &gt;= N.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension(LDVT,M)
!&gt;         On entry VT**T contains the right singular vectors of two
!&gt;         submatrices in the two square blocks with corners at (1,1),
!&gt;         (NL+1, NL+1), and (NL+2, NL+2), (M,M).
!&gt;         On exit VT**T contains the trailing (N-K) updated right singular
!&gt;         vectors (those which were deflated) in its last N-K columns.
!&gt;         In case SQRE =1, the last row of VT spans the right null
!&gt;         space.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;         The leading dimension of the array VT.  LDVT &gt;= M.
!&gt; </pre>
<p><i>DSIGMA</i></p>

<pre>!&gt;          DSIGMA is DOUBLE PRECISION array, dimension (N)
!&gt;         Contains a copy of the diagonal elements (K-1 singular values
!&gt;         and one zero) in the secular equation.
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is DOUBLE PRECISION array, dimension(LDU2,N)
!&gt;         Contains a copy of the first K-1 left singular vectors which
!&gt;         will be used by DLASD3 in a matrix multiply (DGEMM) to solve
!&gt;         for the new left singular vectors. U2 is arranged into four
!&gt;         blocks. The first block contains a column with 1 at NL+1 and
!&gt;         zero everywhere else; the second block contains non-zero
!&gt;         entries only at and above NL; the third contains non-zero
!&gt;         entries only below NL+1; and the fourth is dense.
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;         The leading dimension of the array U2.  LDU2 &gt;= N.
!&gt; </pre>
<p><i>VT2</i></p>

<pre>!&gt;          VT2 is DOUBLE PRECISION array, dimension(LDVT2,N)
!&gt;         VT2**T contains a copy of the first K right singular vectors
!&gt;         which will be used by DLASD3 in a matrix multiply (DGEMM) to
!&gt;         solve for the new right singular vectors. VT2 is arranged into
!&gt;         three blocks. The first block contains a row that corresponds
!&gt;         to the special 0 diagonal element in SIGMA; the second block
!&gt;         contains non-zeros only at and before NL +1; the third block
!&gt;         contains non-zeros only at and after  NL +2.
!&gt; </pre>
<p><i>LDVT2</i></p>

<pre>!&gt;          LDVT2 is INTEGER
!&gt;         The leading dimension of the array VT2.  LDVT2 &gt;= M.
!&gt; </pre>
<p><i>IDXP</i></p>

<pre>!&gt;          IDXP is INTEGER array, dimension(N)
!&gt;         This will contain the permutation used to place deflated
!&gt;         values of D at the end of the array. On output IDXP(2:K)
!&gt;         points to the nondeflated D-values and IDXP(K+1:N)
!&gt;         points to the deflated singular values.
!&gt; </pre>
<p><i>IDX</i></p>

<pre>!&gt;          IDX is INTEGER array, dimension(N)
!&gt;         This will contain the permutation used to sort the contents of
!&gt;         D into ascending order.
!&gt; </pre>
<p><i>IDXC</i></p>

<pre>!&gt;          IDXC is INTEGER array, dimension(N)
!&gt;         This will contain the permutation used to arrange the columns
!&gt;         of the deflated U matrix into three groups:  the first group
!&gt;         contains non-zero entries only at and above NL, the second
!&gt;         contains non-zero entries only below NL+2, and the third is
!&gt;         dense.
!&gt; </pre>
<p><i>IDXQ</i></p>

<pre>!&gt;          IDXQ is INTEGER array, dimension(N)
!&gt;         This contains the permutation which separately sorts the two
!&gt;         sub-problems in D into ascending order.  Note that entries in
!&gt;         the first hlaf of this permutation must first be moved one
!&gt;         position backward; and entries in the second half
!&gt;         must first have NL+1 added to their values.
!&gt; </pre>
<p><i>COLTYP</i></p>

<pre>!&gt;          COLTYP is INTEGER array, dimension(N)
!&gt;         As workspace, this will contain a label which will indicate
!&gt;         which of the following types a column in the U2 matrix or a
!&gt;         row in the VT2 matrix is:
!&gt;         1 : non-zero in the upper half only
!&gt;         2 : non-zero in the lower half only
!&gt;         3 : dense
!&gt;         4 : deflated
!&gt;
!&gt;         On exit, it is an array of dimension 4, with COLTYP(I) being
!&gt;         the dimension of the I-th type columns.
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
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasd2 (integer nl, integer nr, integer sqre, integer k, real, dimension( * ) d, real, dimension( * ) z, real alpha, real beta, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldvt, * ) vt, integer ldvt, real, dimension( * ) dsigma, real, dimension( ldu2, * ) u2, integer ldu2, real, dimension( ldvt2, * ) vt2, integer ldvt2, integer, dimension( * ) idxp, integer, dimension( * ) idx, integer, dimension( * ) idxc, integer, dimension( * ) idxq, integer, dimension( * ) coltyp, integer info)</h3>
<p><b>SLASD2</b> merges the two sets of singular values together into a single sorted set. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASD2 merges the two sets of singular values together into a single
!&gt; sorted set.  Then it tries to deflate the size of the problem.
!&gt; There are two ways in which deflation can occur:  when two or more
!&gt; singular values are close together or if there is a tiny entry in the
!&gt; Z vector.  For each such occurrence the order of the related secular
!&gt; equation problem is reduced by one.
!&gt;
!&gt; SLASD2 is called from SLASD1.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>NL</i></p>
<pre>!&gt;          NL is INTEGER
!&gt;         The row dimension of the upper block.  NL &gt;= 1.
!&gt; </pre>
<p><i>NR</i></p>

<pre>!&gt;          NR is INTEGER
!&gt;         The row dimension of the lower block.  NR &gt;= 1.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;         = 0: the lower block is an NR-by-NR square matrix.
!&gt;         = 1: the lower block is an NR-by-(NR+1) rectangular matrix.
!&gt;
!&gt;         The bidiagonal matrix has N = NL + NR + 1 rows and
!&gt;         M = N + SQRE &gt;= N columns.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;         Contains the dimension of the non-deflated matrix,
!&gt;         This is the order of the related secular equation. 1 &lt;= K &lt;=N.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry D contains the singular values of the two submatrices
!&gt;         to be combined.  On exit D contains the trailing (N-K) updated
!&gt;         singular values (those which were deflated) sorted into
!&gt;         increasing order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (N)
!&gt;         On exit Z contains the updating row vector in the secular
!&gt;         equation.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;         Contains the diagonal element associated with the added row.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL
!&gt;         Contains the off-diagonal element associated with the added
!&gt;         row.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU,N)
!&gt;         On entry U contains the left singular vectors of two
!&gt;         submatrices in the two square blocks with corners at (1,1),
!&gt;         (NL, NL), and (NL+2, NL+2), (N,N).
!&gt;         On exit U contains the trailing (N-K) updated left singular
!&gt;         vectors (those which were deflated) in its last N-K columns.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;         The leading dimension of the array U.  LDU &gt;= N.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension (LDVT,M)
!&gt;         On entry VT**T contains the right singular vectors of two
!&gt;         submatrices in the two square blocks with corners at (1,1),
!&gt;         (NL+1, NL+1), and (NL+2, NL+2), (M,M).
!&gt;         On exit VT**T contains the trailing (N-K) updated right singular
!&gt;         vectors (those which were deflated) in its last N-K columns.
!&gt;         In case SQRE =1, the last row of VT spans the right null
!&gt;         space.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;         The leading dimension of the array VT.  LDVT &gt;= M.
!&gt; </pre>
<p><i>DSIGMA</i></p>

<pre>!&gt;          DSIGMA is REAL array, dimension (N)
!&gt;         Contains a copy of the diagonal elements (K-1 singular values
!&gt;         and one zero) in the secular equation.
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is REAL array, dimension (LDU2,N)
!&gt;         Contains a copy of the first K-1 left singular vectors which
!&gt;         will be used by SLASD3 in a matrix multiply (SGEMM) to solve
!&gt;         for the new left singular vectors. U2 is arranged into four
!&gt;         blocks. The first block contains a column with 1 at NL+1 and
!&gt;         zero everywhere else; the second block contains non-zero
!&gt;         entries only at and above NL; the third contains non-zero
!&gt;         entries only below NL+1; and the fourth is dense.
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;         The leading dimension of the array U2.  LDU2 &gt;= N.
!&gt; </pre>
<p><i>VT2</i></p>

<pre>!&gt;          VT2 is REAL array, dimension (LDVT2,N)
!&gt;         VT2**T contains a copy of the first K right singular vectors
!&gt;         which will be used by SLASD3 in a matrix multiply (SGEMM) to
!&gt;         solve for the new right singular vectors. VT2 is arranged into
!&gt;         three blocks. The first block contains a row that corresponds
!&gt;         to the special 0 diagonal element in SIGMA; the second block
!&gt;         contains non-zeros only at and before NL +1; the third block
!&gt;         contains non-zeros only at and after  NL +2.
!&gt; </pre>
<p><i>LDVT2</i></p>

<pre>!&gt;          LDVT2 is INTEGER
!&gt;         The leading dimension of the array VT2.  LDVT2 &gt;= M.
!&gt; </pre>
<p><i>IDXP</i></p>

<pre>!&gt;          IDXP is INTEGER array, dimension (N)
!&gt;         This will contain the permutation used to place deflated
!&gt;         values of D at the end of the array. On output IDXP(2:K)
!&gt;         points to the nondeflated D-values and IDXP(K+1:N)
!&gt;         points to the deflated singular values.
!&gt; </pre>
<p><i>IDX</i></p>

<pre>!&gt;          IDX is INTEGER array, dimension (N)
!&gt;         This will contain the permutation used to sort the contents of
!&gt;         D into ascending order.
!&gt; </pre>
<p><i>IDXC</i></p>

<pre>!&gt;          IDXC is INTEGER array, dimension (N)
!&gt;         This will contain the permutation used to arrange the columns
!&gt;         of the deflated U matrix into three groups:  the first group
!&gt;         contains non-zero entries only at and above NL, the second
!&gt;         contains non-zero entries only below NL+2, and the third is
!&gt;         dense.
!&gt; </pre>
<p><i>IDXQ</i></p>

<pre>!&gt;          IDXQ is INTEGER array, dimension (N)
!&gt;         This contains the permutation which separately sorts the two
!&gt;         sub-problems in D into ascending order.  Note that entries in
!&gt;         the first hlaf of this permutation must first be moved one
!&gt;         position backward; and entries in the second half
!&gt;         must first have NL+1 added to their values.
!&gt; </pre>
<p><i>COLTYP</i></p>

<pre>!&gt;          COLTYP is INTEGER array, dimension (N)
!&gt;         As workspace, this will contain a label which will indicate
!&gt;         which of the following types a column in the U2 matrix or a
!&gt;         row in the VT2 matrix is:
!&gt;         1 : non-zero in the upper half only
!&gt;         2 : non-zero in the lower half only
!&gt;         3 : dense
!&gt;         4 : deflated
!&gt;
!&gt;         On exit, it is an array of dimension 4, with COLTYP(I) being
!&gt;         the dimension of the I-th type columns.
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
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
