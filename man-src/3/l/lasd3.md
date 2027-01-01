---
title: "lasd3(3)"
name: "lasd3"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasd3/"
description: "lasd3 – lasd3: D&C step: secular equation"
---

<p>lasd3 – lasd3: D&amp;C step: secular equation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasd3 (nl, nr, sqre, k, d, q, ldq, dsigma, u, ldu, u2, ldu2, vt, ldvt, vt2, ldvt2, idxc, ctot, z, info) DLASD3 finds all square roots of the roots of the secular equation, as defined by the values in D and Z, and then updates the singular vectors by matrix multiplication. Used by sbdsdc. subroutine slasd3 (nl, nr, sqre, k, d, q, ldq, dsigma, u, ldu, u2, ldu2, vt, ldvt, vt2, ldvt2, idxc, ctot, z, info) SLASD3 finds all square roots of the roots of the secular equation, as defined by the values in D and Z, and then updates the singular vectors by matrix multiplication. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasd3 (integer nl, integer nr, integer sqre, integer k, double precision, dimension( * ) d, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( * ) dsigma, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldu2, * ) u2, integer ldu2, double precision, dimension( ldvt, * ) vt, integer ldvt, double precision, dimension( ldvt2, * ) vt2, integer ldvt2, integer, dimension( * ) idxc, integer, dimension( * ) ctot, double precision, dimension( * ) z, integer info)</h3>
<p><b>DLASD3</b> finds all square roots of the roots of the secular equation, as defined by the values in D and Z, and then updates the singular vectors by matrix multiplication. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASD3 finds all the square roots of the roots of the secular
!&gt; equation, as defined by the values in D and Z.  It makes the
!&gt; appropriate calls to DLASD4 and then updates the singular
!&gt; vectors by matrix multiplication.
!&gt;
!&gt; DLASD3 is called from DLASD1.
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
!&gt;         The size of the secular equation, 1 =&lt; K = &lt; N.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension(K)
!&gt;         On exit the square roots of the roots of the secular equation,
!&gt;         in ascending order.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,K)
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= K.
!&gt; </pre>
<p><i>DSIGMA</i></p>

<pre>!&gt;          DSIGMA is DOUBLE PRECISION array, dimension(K)
!&gt;         The first K elements of this array contain the old roots
!&gt;         of the deflated updating problem.  These are the poles
!&gt;         of the secular equation.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU, N)
!&gt;         The last N - K columns of this matrix contain the deflated
!&gt;         left singular vectors.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;         The leading dimension of the array U.  LDU &gt;= N.
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is DOUBLE PRECISION array, dimension (LDU2, N)
!&gt;         The first K columns of this matrix contain the non-deflated
!&gt;         left singular vectors for the split problem.
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;         The leading dimension of the array U2.  LDU2 &gt;= N.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension (LDVT, M)
!&gt;         The last M - K columns of VT**T contain the deflated
!&gt;         right singular vectors.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;         The leading dimension of the array VT.  LDVT &gt;= N.
!&gt; </pre>
<p><i>VT2</i></p>

<pre>!&gt;          VT2 is DOUBLE PRECISION array, dimension (LDVT2, N)
!&gt;         The first K columns of VT2**T contain the non-deflated
!&gt;         right singular vectors for the split problem.
!&gt; </pre>
<p><i>LDVT2</i></p>

<pre>!&gt;          LDVT2 is INTEGER
!&gt;         The leading dimension of the array VT2.  LDVT2 &gt;= N.
!&gt; </pre>
<p><i>IDXC</i></p>

<pre>!&gt;          IDXC is INTEGER array, dimension ( N )
!&gt;         The permutation used to arrange the columns of U (and rows of
!&gt;         VT) into three groups:  the first group contains non-zero
!&gt;         entries only at and above (or before) NL +1; the second
!&gt;         contains non-zero entries only at and below (or after) NL+2;
!&gt;         and the third is dense. The first column of U and the row of
!&gt;         VT are treated separately, however.
!&gt;
!&gt;         The rows of the singular vectors found by DLASD4
!&gt;         must be likewise permuted before the matrix multiplies can
!&gt;         take place.
!&gt; </pre>
<p><i>CTOT</i></p>

<pre>!&gt;          CTOT is INTEGER array, dimension ( 4 )
!&gt;         A count of the total number of the various types of columns
!&gt;         in U (or rows in VT), as described in IDXC. The fourth column
!&gt;         type is any column which has been deflated.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (K)
!&gt;         The first K elements of this array contain the components
!&gt;         of the deflation-adjusted updating row vector.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;         = 0:  successful exit.
!&gt;         &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;         &gt; 0:  if INFO = 1, a singular value did not converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasd3 (integer nl, integer nr, integer sqre, integer k, real, dimension( * ) d, real, dimension( ldq, * ) q, integer ldq, real, dimension( * ) dsigma, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldu2, * ) u2, integer ldu2, real, dimension( ldvt, * ) vt, integer ldvt, real, dimension( ldvt2, * ) vt2, integer ldvt2, integer, dimension( * ) idxc, integer, dimension( * ) ctot, real, dimension( * ) z, integer info)</h3>
<p><b>SLASD3</b> finds all square roots of the roots of the secular equation, as defined by the values in D and Z, and then updates the singular vectors by matrix multiplication. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASD3 finds all the square roots of the roots of the secular
!&gt; equation, as defined by the values in D and Z.  It makes the
!&gt; appropriate calls to SLASD4 and then updates the singular
!&gt; vectors by matrix multiplication.
!&gt;
!&gt; SLASD3 is called from SLASD1.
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
!&gt;         The size of the secular equation, 1 =&lt; K = &lt; N.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension(K)
!&gt;         On exit the square roots of the roots of the secular equation,
!&gt;         in ascending order.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,K)
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= K.
!&gt; </pre>
<p><i>DSIGMA</i></p>

<pre>!&gt;          DSIGMA is REAL array, dimension(K)
!&gt;         The first K elements of this array contain the old roots
!&gt;         of the deflated updating problem.  These are the poles
!&gt;         of the secular equation.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU, N)
!&gt;         The last N - K columns of this matrix contain the deflated
!&gt;         left singular vectors.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;         The leading dimension of the array U.  LDU &gt;= N.
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is REAL array, dimension (LDU2, N)
!&gt;         The first K columns of this matrix contain the non-deflated
!&gt;         left singular vectors for the split problem.
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;         The leading dimension of the array U2.  LDU2 &gt;= N.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension (LDVT, M)
!&gt;         The last M - K columns of VT**T contain the deflated
!&gt;         right singular vectors.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;         The leading dimension of the array VT.  LDVT &gt;= N.
!&gt; </pre>
<p><i>VT2</i></p>

<pre>!&gt;          VT2 is REAL array, dimension (LDVT2, N)
!&gt;         The first K columns of VT2**T contain the non-deflated
!&gt;         right singular vectors for the split problem.
!&gt; </pre>
<p><i>LDVT2</i></p>

<pre>!&gt;          LDVT2 is INTEGER
!&gt;         The leading dimension of the array VT2.  LDVT2 &gt;= N.
!&gt; </pre>
<p><i>IDXC</i></p>

<pre>!&gt;          IDXC is INTEGER array, dimension (N)
!&gt;         The permutation used to arrange the columns of U (and rows of
!&gt;         VT) into three groups:  the first group contains non-zero
!&gt;         entries only at and above (or before) NL +1; the second
!&gt;         contains non-zero entries only at and below (or after) NL+2;
!&gt;         and the third is dense. The first column of U and the row of
!&gt;         VT are treated separately, however.
!&gt;
!&gt;         The rows of the singular vectors found by SLASD4
!&gt;         must be likewise permuted before the matrix multiplies can
!&gt;         take place.
!&gt; </pre>
<p><i>CTOT</i></p>

<pre>!&gt;          CTOT is INTEGER array, dimension (4)
!&gt;         A count of the total number of the various types of columns
!&gt;         in U (or rows in VT), as described in IDXC. The fourth column
!&gt;         type is any column which has been deflated.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (K)
!&gt;         The first K elements of this array contain the components
!&gt;         of the deflation-adjusted updating row vector.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;         = 0:  successful exit.
!&gt;         &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;         &gt; 0:  if INFO = 1, a singular value did not converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
