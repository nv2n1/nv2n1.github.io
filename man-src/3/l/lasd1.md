---
title: "lasd1(3)"
name: "lasd1"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasd1/"
description: "lasd1 – lasd1: D&C step: merge subproblems"
---

<p>lasd1 – lasd1: D&amp;C step: merge subproblems</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasd1 (nl, nr, sqre, d, alpha, beta, u, ldu, vt, ldvt, idxq, iwork, work, info) DLASD1 computes the SVD of an upper bidiagonal matrix B of the specified size. Used by sbdsdc. subroutine slasd1 (nl, nr, sqre, d, alpha, beta, u, ldu, vt, ldvt, idxq, iwork, work, info) SLASD1 computes the SVD of an upper bidiagonal matrix B of the specified size. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasd1 (integer nl, integer nr, integer sqre, double precision, dimension( * ) d, double precision alpha, double precision beta, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldvt, * ) vt, integer ldvt, integer, dimension( * ) idxq, integer, dimension( * ) iwork, double precision, dimension( * ) work, integer info)</h3>
<p><b>DLASD1</b> computes the SVD of an upper bidiagonal matrix B of the specified size. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASD1 computes the SVD of an upper bidiagonal N-by-M matrix B,
!&gt; where N = NL + NR + 1 and M = N + SQRE. DLASD1 is called from DLASD0.
!&gt;
!&gt; A related subroutine DLASD7 handles the case in which the singular
!&gt; values (and the singular vectors in factored form) are desired.
!&gt;
!&gt; DLASD1 computes the SVD as follows:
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
!&gt; The left singular vectors of the original matrix are stored in U, and
!&gt; the transpose of the right singular vectors are stored in VT, and the
!&gt; singular values are in D.  The algorithm consists of three stages:
!&gt;
!&gt;    The first stage consists of deflating the size of the problem
!&gt;    when there are multiple singular values or when there are zeros in
!&gt;    the Z vector.  For each such occurrence the dimension of the
!&gt;    secular equation problem is reduced by one.  This stage is
!&gt;    performed by the routine DLASD2.
!&gt;
!&gt;    The second stage consists of calculating the updated
!&gt;    singular values. This is done by finding the square roots of the
!&gt;    roots of the secular equation via the routine DLASD4 (as called
!&gt;    by DLASD3). This routine also calculates the singular vectors of
!&gt;    the current problem.
!&gt;
!&gt;    The final stage consists of computing the updated singular vectors
!&gt;    directly using the updated singular values.  The singular vectors
!&gt;    for the current problem are multiplied with the singular vectors
!&gt;    from the overall problem.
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
!&gt;         The bidiagonal matrix has row dimension N = NL + NR + 1,
!&gt;         and column dimension M = N + SQRE.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array,
!&gt;                        dimension (N = NL+NR+1).
!&gt;         On entry D(1:NL,1:NL) contains the singular values of the
!&gt;         upper block; and D(NL+2:N) contains the singular values of
!&gt;         the lower block. On exit D(1:N) contains the singular values
!&gt;         of the modified matrix.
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
!&gt;         On entry U(1:NL, 1:NL) contains the left singular vectors of
!&gt;         the upper block; U(NL+2:N, NL+2:N) contains the left singular
!&gt;         vectors of the lower block. On exit U contains the left
!&gt;         singular vectors of the bidiagonal matrix.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;         The leading dimension of the array U.  LDU &gt;= max( 1, N ).
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension(LDVT,M)
!&gt;         where M = N + SQRE.
!&gt;         On entry VT(1:NL+1, 1:NL+1)**T contains the right singular
!&gt;         vectors of the upper block; VT(NL+2:M, NL+2:M)**T contains
!&gt;         the right singular vectors of the lower block. On exit
!&gt;         VT**T contains the right singular vectors of the
!&gt;         bidiagonal matrix.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;         The leading dimension of the array VT.  LDVT &gt;= max( 1, M ).
!&gt; </pre>
<p><i>IDXQ</i></p>

<pre>!&gt;          IDXQ is INTEGER array, dimension(N)
!&gt;         This contains the permutation which will reintegrate the
!&gt;         subproblem just solved back into sorted order, i.e.
!&gt;         D( IDXQ( I = 1, N ) ) will be in ascending order.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension( 4 * N )
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension( 3*M**2 + 2*M )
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
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasd1 (integer nl, integer nr, integer sqre, real, dimension( * ) d, real alpha, real beta, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldvt, * ) vt, integer ldvt, integer, dimension( * ) idxq, integer, dimension( * ) iwork, real, dimension( * ) work, integer info)</h3>
<p><b>SLASD1</b> computes the SVD of an upper bidiagonal matrix B of the specified size. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASD1 computes the SVD of an upper bidiagonal N-by-M matrix B,
!&gt; where N = NL + NR + 1 and M = N + SQRE. SLASD1 is called from SLASD0.
!&gt;
!&gt; A related subroutine SLASD7 handles the case in which the singular
!&gt; values (and the singular vectors in factored form) are desired.
!&gt;
!&gt; SLASD1 computes the SVD as follows:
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
!&gt; The left singular vectors of the original matrix are stored in U, and
!&gt; the transpose of the right singular vectors are stored in VT, and the
!&gt; singular values are in D.  The algorithm consists of three stages:
!&gt;
!&gt;    The first stage consists of deflating the size of the problem
!&gt;    when there are multiple singular values or when there are zeros in
!&gt;    the Z vector.  For each such occurrence the dimension of the
!&gt;    secular equation problem is reduced by one.  This stage is
!&gt;    performed by the routine SLASD2.
!&gt;
!&gt;    The second stage consists of calculating the updated
!&gt;    singular values. This is done by finding the square roots of the
!&gt;    roots of the secular equation via the routine SLASD4 (as called
!&gt;    by SLASD3). This routine also calculates the singular vectors of
!&gt;    the current problem.
!&gt;
!&gt;    The final stage consists of computing the updated singular vectors
!&gt;    directly using the updated singular values.  The singular vectors
!&gt;    for the current problem are multiplied with the singular vectors
!&gt;    from the overall problem.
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
!&gt;         The bidiagonal matrix has row dimension N = NL + NR + 1,
!&gt;         and column dimension M = N + SQRE.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (NL+NR+1).
!&gt;         N = NL+NR+1
!&gt;         On entry D(1:NL,1:NL) contains the singular values of the
!&gt;         upper block; and D(NL+2:N) contains the singular values of
!&gt;         the lower block. On exit D(1:N) contains the singular values
!&gt;         of the modified matrix.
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
!&gt;         On entry U(1:NL, 1:NL) contains the left singular vectors of
!&gt;         the upper block; U(NL+2:N, NL+2:N) contains the left singular
!&gt;         vectors of the lower block. On exit U contains the left
!&gt;         singular vectors of the bidiagonal matrix.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;         The leading dimension of the array U.  LDU &gt;= max( 1, N ).
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension (LDVT,M)
!&gt;         where M = N + SQRE.
!&gt;         On entry VT(1:NL+1, 1:NL+1)**T contains the right singular
!&gt;         vectors of the upper block; VT(NL+2:M, NL+2:M)**T contains
!&gt;         the right singular vectors of the lower block. On exit
!&gt;         VT**T contains the right singular vectors of the
!&gt;         bidiagonal matrix.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;         The leading dimension of the array VT.  LDVT &gt;= max( 1, M ).
!&gt; </pre>
<p><i>IDXQ</i></p>

<pre>!&gt;          IDXQ is INTEGER array, dimension (N)
!&gt;         This contains the permutation which will reintegrate the
!&gt;         subproblem just solved back into sorted order, i.e.
!&gt;         D( IDXQ( I = 1, N ) ) will be in ascending order.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (4*N)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (3*M**2+2*M)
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
