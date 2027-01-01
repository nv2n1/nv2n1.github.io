---
title: "lasd6(3)"
name: "lasd6"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasd6/"
description: "lasd6 – lasd6: D&C step: merge subproblems"
---

<p>lasd6 – lasd6: D&amp;C step: merge subproblems</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasd6 (icompq, nl, nr, sqre, d, vf, vl, alpha, beta, idxq, perm, givptr, givcol, ldgcol, givnum, ldgnum, poles, difl, difr, z, k, c, s, work, iwork, info) DLASD6 computes the SVD of an updated upper bidiagonal matrix obtained by merging two smaller ones by appending a row. Used by sbdsdc. subroutine slasd6 (icompq, nl, nr, sqre, d, vf, vl, alpha, beta, idxq, perm, givptr, givcol, ldgcol, givnum, ldgnum, poles, difl, difr, z, k, c, s, work, iwork, info) SLASD6 computes the SVD of an updated upper bidiagonal matrix obtained by merging two smaller ones by appending a row. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasd6 (integer icompq, integer nl, integer nr, integer sqre, double precision, dimension( * ) d, double precision, dimension( * ) vf, double precision, dimension( * ) vl, double precision alpha, double precision beta, integer, dimension( * ) idxq, integer, dimension( * ) perm, integer givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, double precision, dimension( ldgnum, * ) givnum, integer ldgnum, double precision, dimension( ldgnum, * ) poles, double precision, dimension( * ) difl, double precision, dimension( * ) difr, double precision, dimension( * ) z, integer k, double precision c, double precision s, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLASD6</b> computes the SVD of an updated upper bidiagonal matrix obtained by merging two smaller ones by appending a row. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASD6 computes the SVD of an updated upper bidiagonal matrix B
!&gt; obtained by merging two smaller ones by appending a row. This
!&gt; routine is used only for the problem which requires all singular
!&gt; values and optionally singular vector matrices in factored form.
!&gt; B is an N-by-M matrix with N = NL + NR + 1 and M = N + SQRE.
!&gt; A related subroutine, DLASD1, handles the case in which all singular
!&gt; values and singular vectors of the bidiagonal matrix are desired.
!&gt;
!&gt; DLASD6 computes the SVD as follows:
!&gt;
!&gt;               ( D1(in)    0    0       0 )
!&gt;   B = U(in) * (   Z1**T   a   Z2**T    b ) * VT(in)
!&gt;               (   0       0   D2(in)   0 )
!&gt;
!&gt;     = U(out) * ( D(out) 0) * VT(out)
!&gt;
!&gt; where Z**T = (Z1**T a Z2**T b) = u**T VT**T, and u is a vector of dimension M
!&gt; with ALPHA and BETA in the NL+1 and NL+2 th entries and zeros
!&gt; elsewhere; and the entry b is empty if SQRE = 0.
!&gt;
!&gt; The singular values of B can be computed using D1, D2, the first
!&gt; components of all the right singular vectors of the lower block, and
!&gt; the last components of all the right singular vectors of the upper
!&gt; block. These components are stored and updated in VF and VL,
!&gt; respectively, in DLASD6. Hence U and VT are not explicitly
!&gt; referenced.
!&gt;
!&gt; The singular values are stored in D. The algorithm consists of two
!&gt; stages:
!&gt;
!&gt;       The first stage consists of deflating the size of the problem
!&gt;       when there are multiple singular values or if there is a zero
!&gt;       in the Z vector. For each such occurrence the dimension of the
!&gt;       secular equation problem is reduced by one. This stage is
!&gt;       performed by the routine DLASD7.
!&gt;
!&gt;       The second stage consists of calculating the updated
!&gt;       singular values. This is done by finding the roots of the
!&gt;       secular equation via the routine DLASD4 (as called by DLASD8).
!&gt;       This routine also updates VF and VL and computes the distances
!&gt;       between the updated singular values and the old singular
!&gt;       values.
!&gt;
!&gt; DLASD6 is called from DLASDA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether singular vectors are to be computed in
!&gt;         factored form:
!&gt;         = 0: Compute singular values only.
!&gt;         = 1: Compute singular vectors in factored form as well.
!&gt; </pre>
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
!&gt;         The bidiagonal matrix has row dimension N = NL + NR + 1,
!&gt;         and column dimension M = N + SQRE.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension ( NL+NR+1 ).
!&gt;         On entry D(1:NL,1:NL) contains the singular values of the
!&gt;         upper block, and D(NL+2:N) contains the singular values
!&gt;         of the lower block. On exit D(1:N) contains the singular
!&gt;         values of the modified matrix.
!&gt; </pre>
<p><i>VF</i></p>

<pre>!&gt;          VF is DOUBLE PRECISION array, dimension ( M )
!&gt;         On entry, VF(1:NL+1) contains the first components of all
!&gt;         right singular vectors of the upper block; and VF(NL+2:M)
!&gt;         contains the first components of all right singular vectors
!&gt;         of the lower block. On exit, VF contains the first components
!&gt;         of all right singular vectors of the bidiagonal matrix.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension ( M )
!&gt;         On entry, VL(1:NL+1) contains the  last components of all
!&gt;         right singular vectors of the upper block; and VL(NL+2:M)
!&gt;         contains the last components of all right singular vectors of
!&gt;         the lower block. On exit, VL contains the last components of
!&gt;         all right singular vectors of the bidiagonal matrix.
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
<p><i>IDXQ</i></p>

<pre>!&gt;          IDXQ is INTEGER array, dimension ( N )
!&gt;         This contains the permutation which will reintegrate the
!&gt;         subproblem just solved back into sorted order, i.e.
!&gt;         D( IDXQ( I = 1, N ) ) will be in ascending order.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( N )
!&gt;         The permutations (from deflation and sorting) to be applied
!&gt;         to each block. Not referenced if ICOMPQ = 0.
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
!&gt;         leading dimension of GIVCOL, must be at least N.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension ( LDGNUM, 2 )
!&gt;         Each number indicates the C or S value to be used in the
!&gt;         corresponding Givens rotation. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>LDGNUM</i></p>

<pre>!&gt;          LDGNUM is INTEGER
!&gt;         The leading dimension of GIVNUM and POLES, must be at least N.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is DOUBLE PRECISION array, dimension ( LDGNUM, 2 )
!&gt;         On exit, POLES(1,*) is an array containing the new singular
!&gt;         values obtained from solving the secular equation, and
!&gt;         POLES(2,*) is an array containing the poles in the secular
!&gt;         equation. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is DOUBLE PRECISION array, dimension ( N )
!&gt;         On exit, DIFL(I) is the distance between I-th updated
!&gt;         (undeflated) singular value and the I-th (undeflated) old
!&gt;         singular value.
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is DOUBLE PRECISION array,
!&gt;                   dimension ( LDDIFR, 2 ) if ICOMPQ = 1 and
!&gt;                   dimension ( K ) if ICOMPQ = 0.
!&gt;          On exit, DIFR(I,1) = D(I) - DSIGMA(I+1), DIFR(K,1) is not
!&gt;          defined and will not be referenced.
!&gt;
!&gt;          If ICOMPQ = 1, DIFR(1:K,2) is an array containing the
!&gt;          normalizing factors for the right singular vector matrix.
!&gt;
!&gt;         See DLASD8 for details on DIFL and DIFR.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( M )
!&gt;         The first elements of this array contain the components
!&gt;         of the deflation-adjusted updating row vector.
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension ( 4 * M )
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension ( 3 * N )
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
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasd6 (integer icompq, integer nl, integer nr, integer sqre, real, dimension( * ) d, real, dimension( * ) vf, real, dimension( * ) vl, real alpha, real beta, integer, dimension( * ) idxq, integer, dimension( * ) perm, integer givptr, integer, dimension( ldgcol, * ) givcol, integer ldgcol, real, dimension( ldgnum, * ) givnum, integer ldgnum, real, dimension( ldgnum, * ) poles, real, dimension( * ) difl, real, dimension( * ) difr, real, dimension( * ) z, integer k, real c, real s, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLASD6</b> computes the SVD of an updated upper bidiagonal matrix obtained by merging two smaller ones by appending a row. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASD6 computes the SVD of an updated upper bidiagonal matrix B
!&gt; obtained by merging two smaller ones by appending a row. This
!&gt; routine is used only for the problem which requires all singular
!&gt; values and optionally singular vector matrices in factored form.
!&gt; B is an N-by-M matrix with N = NL + NR + 1 and M = N + SQRE.
!&gt; A related subroutine, SLASD1, handles the case in which all singular
!&gt; values and singular vectors of the bidiagonal matrix are desired.
!&gt;
!&gt; SLASD6 computes the SVD as follows:
!&gt;
!&gt;               ( D1(in)    0    0       0 )
!&gt;   B = U(in) * (   Z1**T   a   Z2**T    b ) * VT(in)
!&gt;               (   0       0   D2(in)   0 )
!&gt;
!&gt;     = U(out) * ( D(out) 0) * VT(out)
!&gt;
!&gt; where Z**T = (Z1**T a Z2**T b) = u**T VT**T, and u is a vector of dimension M
!&gt; with ALPHA and BETA in the NL+1 and NL+2 th entries and zeros
!&gt; elsewhere; and the entry b is empty if SQRE = 0.
!&gt;
!&gt; The singular values of B can be computed using D1, D2, the first
!&gt; components of all the right singular vectors of the lower block, and
!&gt; the last components of all the right singular vectors of the upper
!&gt; block. These components are stored and updated in VF and VL,
!&gt; respectively, in SLASD6. Hence U and VT are not explicitly
!&gt; referenced.
!&gt;
!&gt; The singular values are stored in D. The algorithm consists of two
!&gt; stages:
!&gt;
!&gt;       The first stage consists of deflating the size of the problem
!&gt;       when there are multiple singular values or if there is a zero
!&gt;       in the Z vector. For each such occurrence the dimension of the
!&gt;       secular equation problem is reduced by one. This stage is
!&gt;       performed by the routine SLASD7.
!&gt;
!&gt;       The second stage consists of calculating the updated
!&gt;       singular values. This is done by finding the roots of the
!&gt;       secular equation via the routine SLASD4 (as called by SLASD8).
!&gt;       This routine also updates VF and VL and computes the distances
!&gt;       between the updated singular values and the old singular
!&gt;       values.
!&gt;
!&gt; SLASD6 is called from SLASDA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;         Specifies whether singular vectors are to be computed in
!&gt;         factored form:
!&gt;         = 0: Compute singular values only.
!&gt;         = 1: Compute singular vectors in factored form as well.
!&gt; </pre>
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
!&gt;         The bidiagonal matrix has row dimension N = NL + NR + 1,
!&gt;         and column dimension M = N + SQRE.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (NL+NR+1).
!&gt;         On entry D(1:NL,1:NL) contains the singular values of the
!&gt;         upper block, and D(NL+2:N) contains the singular values
!&gt;         of the lower block. On exit D(1:N) contains the singular
!&gt;         values of the modified matrix.
!&gt; </pre>
<p><i>VF</i></p>

<pre>!&gt;          VF is REAL array, dimension (M)
!&gt;         On entry, VF(1:NL+1) contains the first components of all
!&gt;         right singular vectors of the upper block; and VF(NL+2:M)
!&gt;         contains the first components of all right singular vectors
!&gt;         of the lower block. On exit, VF contains the first components
!&gt;         of all right singular vectors of the bidiagonal matrix.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension (M)
!&gt;         On entry, VL(1:NL+1) contains the  last components of all
!&gt;         right singular vectors of the upper block; and VL(NL+2:M)
!&gt;         contains the last components of all right singular vectors of
!&gt;         the lower block. On exit, VL contains the last components of
!&gt;         all right singular vectors of the bidiagonal matrix.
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
<p><i>IDXQ</i></p>

<pre>!&gt;          IDXQ is INTEGER array, dimension (N)
!&gt;         This contains the permutation which will reintegrate the
!&gt;         subproblem just solved back into sorted order, i.e.
!&gt;         D( IDXQ( I = 1, N ) ) will be in ascending order.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension ( N )
!&gt;         The permutations (from deflation and sorting) to be applied
!&gt;         to each block. Not referenced if ICOMPQ = 0.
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
!&gt;         leading dimension of GIVCOL, must be at least N.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension ( LDGNUM, 2 )
!&gt;         Each number indicates the C or S value to be used in the
!&gt;         corresponding Givens rotation. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>LDGNUM</i></p>

<pre>!&gt;          LDGNUM is INTEGER
!&gt;         The leading dimension of GIVNUM and POLES, must be at least N.
!&gt; </pre>
<p><i>POLES</i></p>

<pre>!&gt;          POLES is REAL array, dimension ( LDGNUM, 2 )
!&gt;         On exit, POLES(1,*) is an array containing the new singular
!&gt;         values obtained from solving the secular equation, and
!&gt;         POLES(2,*) is an array containing the poles in the secular
!&gt;         equation. Not referenced if ICOMPQ = 0.
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is REAL array, dimension ( N )
!&gt;         On exit, DIFL(I) is the distance between I-th updated
!&gt;         (undeflated) singular value and the I-th (undeflated) old
!&gt;         singular value.
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is REAL array,
!&gt;                   dimension ( LDDIFR, 2 ) if ICOMPQ = 1 and
!&gt;                   dimension ( K ) if ICOMPQ = 0.
!&gt;          On exit, DIFR(I,1) = D(I) - DSIGMA(I+1), DIFR(K,1) is not
!&gt;          defined and will not be referenced.
!&gt;
!&gt;          If ICOMPQ = 1, DIFR(1:K,2) is an array containing the
!&gt;          normalizing factors for the right singular vector matrix.
!&gt;
!&gt;         See SLASD8 for details on DIFL and DIFR.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( M )
!&gt;         The first elements of this array contain the components
!&gt;         of the deflation-adjusted updating row vector.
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

<pre>!&gt;          WORK is REAL array, dimension ( 4 * M )
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension ( 3 * N )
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
