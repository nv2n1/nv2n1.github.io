---
title: "lasd0(3)"
name: "lasd0"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasd0/"
description: "lasd0 – lasd0: D&C step: top level solver"
---

<p>lasd0 – lasd0: D&amp;C step: top level solver</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasd0 (n, sqre, d, e, u, ldu, vt, ldvt, smlsiz, iwork, work, info) DLASD0 computes the singular values of a real upper bidiagonal n-by-m matrix B with diagonal d and off-diagonal e. Used by sbdsdc. subroutine slasd0 (n, sqre, d, e, u, ldu, vt, ldvt, smlsiz, iwork, work, info) SLASD0 computes the singular values of a real upper bidiagonal n-by-m matrix B with diagonal d and off-diagonal e. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasd0 (integer n, integer sqre, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldvt, * ) vt, integer ldvt, integer smlsiz, integer, dimension( * ) iwork, double precision, dimension( * ) work, integer info)</h3>
<p><b>DLASD0</b> computes the singular values of a real upper bidiagonal n-by-m matrix B with diagonal d and off-diagonal e. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Using a divide and conquer approach, DLASD0 computes the singular
!&gt; value decomposition (SVD) of a real upper bidiagonal N-by-M
!&gt; matrix B with diagonal D and offdiagonal E, where M = N + SQRE.
!&gt; The algorithm computes orthogonal matrices U and VT such that
!&gt; B = U * S * VT. The singular values S are overwritten on D.
!&gt;
!&gt; A related subroutine, DLASDA, computes only the singular values,
!&gt; and optionally, the singular vectors in compact form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         On entry, the row dimension of the upper bidiagonal matrix.
!&gt;         This is also the dimension of the main diagonal array D.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;         Specifies the column dimension of the bidiagonal matrix.
!&gt;         = 0: The bidiagonal matrix has column dimension M = N;
!&gt;         = 1: The bidiagonal matrix has column dimension M = N+1;
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry D contains the main diagonal of the bidiagonal
!&gt;         matrix.
!&gt;         On exit D, if INFO = 0, contains its singular values.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (M-1)
!&gt;         Contains the subdiagonal entries of the bidiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU, N)
!&gt;         On exit, U contains the left singular vectors, 
!&gt;          if U passed in as (N, N) Identity.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;         On entry, leading dimension of U.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension (LDVT, M)
!&gt;         On exit, VT**T contains the right singular vectors,
!&gt;          if VT passed in as (M, M) Identity.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;         On entry, leading dimension of VT.
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         On entry, maximum size of the subproblems at the
!&gt;         bottom of the computation tree.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (8*N)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (3*M**2+2*M)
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
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasd0 (integer n, integer sqre, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldvt, * ) vt, integer ldvt, integer smlsiz, integer, dimension( * ) iwork, real, dimension( * ) work, integer info)</h3>
<p><b>SLASD0</b> computes the singular values of a real upper bidiagonal n-by-m matrix B with diagonal d and off-diagonal e. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Using a divide and conquer approach, SLASD0 computes the singular
!&gt; value decomposition (SVD) of a real upper bidiagonal N-by-M
!&gt; matrix B with diagonal D and offdiagonal E, where M = N + SQRE.
!&gt; The algorithm computes orthogonal matrices U and VT such that
!&gt; B = U * S * VT. The singular values S are overwritten on D.
!&gt;
!&gt; A related subroutine, SLASDA, computes only the singular values,
!&gt; and optionally, the singular vectors in compact form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         On entry, the row dimension of the upper bidiagonal matrix.
!&gt;         This is also the dimension of the main diagonal array D.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;         Specifies the column dimension of the bidiagonal matrix.
!&gt;         = 0: The bidiagonal matrix has column dimension M = N;
!&gt;         = 1: The bidiagonal matrix has column dimension M = N+1;
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry D contains the main diagonal of the bidiagonal
!&gt;         matrix.
!&gt;         On exit D, if INFO = 0, contains its singular values.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (M-1)
!&gt;         Contains the subdiagonal entries of the bidiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU, N)
!&gt;         On exit, U contains the left singular vectors,
!&gt;          if U passed in as (N, N) Identity.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;         On entry, leading dimension of U.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension (LDVT, M)
!&gt;         On exit, VT**T contains the right singular vectors,
!&gt;          if VT passed in as (M, M) Identity.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;         On entry, leading dimension of VT.
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         On entry, maximum size of the subproblems at the
!&gt;         bottom of the computation tree.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (8*N)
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
