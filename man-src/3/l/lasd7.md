---
title: "lasd7(3)"
name: "lasd7"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasd7/"
description: "lasd7 – lasd7: D&C step: deflation"
---

<p>lasd7 – lasd7: D&amp;C step: deflation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasd7 (icompq, nl, nr, sqre, k, d, z, zw, vf, vfw, vl, vlw, alpha, beta, dsigma, idx, idxp, idxq, perm, givptr, givcol, ldgcol, givnum, ldgnum, c, s, info) DLASD7 merges the two sets of singular values together into a single sorted set. Then it tries to deflate the size of the problem. Used by sbdsdc. subroutine slasd7 (icompq, nl, nr, sqre, k, d, z, zw, vf, vfw, vl, vlw, alpha, beta, dsigma, idx, idxp, idxq, perm, givptr, givcol, ldgcol, givnum, ldgnum, c, s, info) SLASD7 merges the two sets of singular values together into a single sorted set. Then it tries to deflate the size of the problem. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasd7 (integer icompq, integer nl, integer nr, integer sqre, integer k, double precision, dimension( * ) d, double precision, dimension( * ) z, double precision, dimension( * ) zw, double precision, dimension( * ) vf, double precision, dimension( * ) vfw, double precision, dimension( * ) vl, double precision, dimension( * ) vlw, double precision alpha, double precision beta, double precision, dimension( * ) dsigma, integer, dimension( * ) idx, integer, dimension( * ) idxp, integer, dimension( * ) idxq, integer, dimension( * ) perm, integer givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, double precision, dimension( ldgnum, * ) givnum, integer ldgnum, double precision c, double precision s, integer info)</h3>
<p><b>DLASD7</b> merges the two sets of singular values together into a single sorted set. Then it tries to deflate the size of the problem. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASD7 merges the two sets of singular values together into a single
!&gt; sorted set. Then it tries to deflate the size of the problem. There
!&gt; are two ways in which deflation can occur:  when two or more singular
!&gt; values are close together or if there is a tiny entry in the Z
!&gt; vector. For each such occurrence the order of the related
!&gt; secular equation problem is reduced by one.
!&gt;
!&gt; DLASD7 is called from DLASD6.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;          Specifies whether singular vectors are to be computed
!&gt;          in compact form, as follows:
!&gt;          = 0: Compute singular values only.
!&gt;          = 1: Compute singular vectors of upper
!&gt;               bidiagonal matrix in compact form.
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
!&gt;         The bidiagonal matrix has
!&gt;         N = NL + NR + 1 rows and
!&gt;         M = N + SQRE &gt;= N columns.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;         Contains the dimension of the non-deflated matrix, this is
!&gt;         the order of the related secular equation. 1 &lt;= K &lt;=N.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension ( N )
!&gt;         On entry D contains the singular values of the two submatrices
!&gt;         to be combined. On exit D contains the trailing (N-K) updated
!&gt;         singular values (those which were deflated) sorted into
!&gt;         increasing order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( M )
!&gt;         On exit Z contains the updating row vector in the secular
!&gt;         equation.
!&gt; </pre>
<p><i>ZW</i></p>

<pre>!&gt;          ZW is DOUBLE PRECISION array, dimension ( M )
!&gt;         Workspace for Z.
!&gt; </pre>
<p><i>VF</i></p>

<pre>!&gt;          VF is DOUBLE PRECISION array, dimension ( M )
!&gt;         On entry, VF(1:NL+1) contains the first components of all
!&gt;         right singular vectors of the upper block; and VF(NL+2:M)
!&gt;         contains the first components of all right singular vectors
!&gt;         of the lower block. On exit, VF contains the first components
!&gt;         of all right singular vectors of the bidiagonal matrix.
!&gt; </pre>
<p><i>VFW</i></p>

<pre>!&gt;          VFW is DOUBLE PRECISION array, dimension ( M )
!&gt;         Workspace for VF.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension ( M )
!&gt;         On entry, VL(1:NL+1) contains the  last components of all
!&gt;         right singular vectors of the upper block; and VL(NL+2:M)
!&gt;         contains the last components of all right singular vectors
!&gt;         of the lower block. On exit, VL contains the last components
!&gt;         of all right singular vectors of the bidiagonal matrix.
!&gt; </pre>
<p><i>VLW</i></p>

<pre>!&gt;          VLW is DOUBLE PRECISION array, dimension ( M )
!&gt;         Workspace for VL.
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
<p><i>DSIGMA</i></p>

<pre>!&gt;          DSIGMA is DOUBLE PRECISION array, dimension ( N )
!&gt;         Contains a copy of the diagonal elements (K-1 singular values
!&gt;         and one zero) in the secular equation.
!&gt; </pre>
<p><i>IDX</i></p>

<pre>!&gt;          IDX is INTEGER array, dimension ( N )
!&gt;         This will contain the permutation used to sort the contents of
!&gt;         D into ascending order.
!&gt; </pre>
<p><i>IDXP</i></p>

<pre>!&gt;          IDXP is INTEGER array, dimension ( N )
!&gt;         This will contain the permutation used to place deflated
!&gt;         values of D at the end of the array. On output IDXP(2:K)
!&gt;         points to the nondeflated D-values and IDXP(K+1:N)
!&gt;         points to the deflated singular values.
!&gt; </pre>
<p><i>IDXQ</i></p>

<pre>!&gt;          IDXQ is INTEGER array, dimension ( N )
!&gt;         This contains the permutation which separately sorts the two
!&gt;         sub-problems in D into ascending order.  Note that entries in
!&gt;         the first half of this permutation must first be moved one
!&gt;         position backward; and entries in the second half
!&gt;         must first have NL+1 added to their values.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( N )
!&gt;         The permutations (from deflation and sorting) to be applied
!&gt;         to each singular block. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER
!&gt;         The number of Givens rotations which took place in this
!&gt;         subproblem. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension ( LDGCOL, 2 )
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER
!&gt;         The leading dimension of GIVCOL, must be at least N.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension ( LDGNUM, 2 )
!&gt;         Each number indicates the C or S value to be used in the
!&gt;         corresponding Givens rotation. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>LDGNUM</i></p>

<pre>!&gt;          LDGNUM is INTEGER
!&gt;         The leading dimension of GIVNUM, must be at least N.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;         = 0:  successful exit.
!&gt;         &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasd7 (integer icompq, integer nl, integer nr, integer sqre, integer k, real, dimension( * ) d, real, dimension( * ) z, real, dimension( * ) zw, real, dimension( * ) vf, real, dimension( * ) vfw, real, dimension( * ) vl, real, dimension( * ) vlw, real alpha, real beta, real, dimension( * ) dsigma, integer, dimension( * ) idx, integer, dimension( * ) idxp, integer, dimension( * ) idxq, integer, dimension( * ) perm, integer givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, real, dimension( ldgnum, * ) givnum, integer ldgnum, real c, real s, integer info)</h3>
<p><b>SLASD7</b> merges the two sets of singular values together into a single sorted set. Then it tries to deflate the size of the problem. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASD7 merges the two sets of singular values together into a single
!&gt; sorted set. Then it tries to deflate the size of the problem. There
!&gt; are two ways in which deflation can occur:  when two or more singular
!&gt; values are close together or if there is a tiny entry in the Z
!&gt; vector. For each such occurrence the order of the related
!&gt; secular equation problem is reduced by one.
!&gt;
!&gt; SLASD7 is called from SLASD6.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;          Specifies whether singular vectors are to be computed
!&gt;          in compact form, as follows:
!&gt;          = 0: Compute singular values only.
!&gt;          = 1: Compute singular vectors of upper
!&gt;               bidiagonal matrix in compact form.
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
!&gt;         The bidiagonal matrix has
!&gt;         N = NL + NR + 1 rows and
!&gt;         M = N + SQRE &gt;= N columns.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;         Contains the dimension of the non-deflated matrix, this is
!&gt;         the order of the related secular equation. 1 &lt;= K &lt;=N.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension ( N )
!&gt;         On entry D contains the singular values of the two submatrices
!&gt;         to be combined. On exit D contains the trailing (N-K) updated
!&gt;         singular values (those which were deflated) sorted into
!&gt;         increasing order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( M )
!&gt;         On exit Z contains the updating row vector in the secular
!&gt;         equation.
!&gt; </pre>
<p><i>ZW</i></p>

<pre>!&gt;          ZW is REAL array, dimension ( M )
!&gt;         Workspace for Z.
!&gt; </pre>
<p><i>VF</i></p>

<pre>!&gt;          VF is REAL array, dimension ( M )
!&gt;         On entry, VF(1:NL+1) contains the first components of all
!&gt;         right singular vectors of the upper block; and VF(NL+2:M)
!&gt;         contains the first components of all right singular vectors
!&gt;         of the lower block. On exit, VF contains the first components
!&gt;         of all right singular vectors of the bidiagonal matrix.
!&gt; </pre>
<p><i>VFW</i></p>

<pre>!&gt;          VFW is REAL array, dimension ( M )
!&gt;         Workspace for VF.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension ( M )
!&gt;         On entry, VL(1:NL+1) contains the  last components of all
!&gt;         right singular vectors of the upper block; and VL(NL+2:M)
!&gt;         contains the last components of all right singular vectors
!&gt;         of the lower block. On exit, VL contains the last components
!&gt;         of all right singular vectors of the bidiagonal matrix.
!&gt; </pre>
<p><i>VLW</i></p>

<pre>!&gt;          VLW is REAL array, dimension ( M )
!&gt;         Workspace for VL.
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
<p><i>DSIGMA</i></p>

<pre>!&gt;          DSIGMA is REAL array, dimension ( N )
!&gt;         Contains a copy of the diagonal elements (K-1 singular values
!&gt;         and one zero) in the secular equation.
!&gt; </pre>
<p><i>IDX</i></p>

<pre>!&gt;          IDX is INTEGER array, dimension ( N )
!&gt;         This will contain the permutation used to sort the contents of
!&gt;         D into ascending order.
!&gt; </pre>
<p><i>IDXP</i></p>

<pre>!&gt;          IDXP is INTEGER array, dimension ( N )
!&gt;         This will contain the permutation used to place deflated
!&gt;         values of D at the end of the array. On output IDXP(2:K)
!&gt;         points to the nondeflated D-values and IDXP(K+1:N)
!&gt;         points to the deflated singular values.
!&gt; </pre>
<p><i>IDXQ</i></p>

<pre>!&gt;          IDXQ is INTEGER array, dimension ( N )
!&gt;         This contains the permutation which separately sorts the two
!&gt;         sub-problems in D into ascending order.  Note that entries in
!&gt;         the first half of this permutation must first be moved one
!&gt;         position backward; and entries in the second half
!&gt;         must first have NL+1 added to their values.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( N )
!&gt;         The permutations (from deflation and sorting) to be applied
!&gt;         to each singular block. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER
!&gt;         The number of Givens rotations which took place in this
!&gt;         subproblem. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension ( LDGCOL, 2 )
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>LDGCOL</i></p>

<pre>!&gt;          LDGCOL is INTEGER
!&gt;         The leading dimension of GIVCOL, must be at least N.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension ( LDGNUM, 2 )
!&gt;         Each number indicates the C or S value to be used in the
!&gt;         corresponding Givens rotation. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>LDGNUM</i></p>

<pre>!&gt;          LDGNUM is INTEGER
!&gt;         The leading dimension of GIVNUM, must be at least N.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;         = 0:  successful exit.
!&gt;         &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
