---
title: "lapmr(3)"
name: "lapmr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lapmr/"
description: "lapmr – lapmr: permute rows"
---

<p>lapmr – lapmr: permute rows</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clapmr (forwrd, m, n, x, ldx, k) CLAPMR rearranges rows of a matrix as specified by a permutation vector. subroutine dlapmr (forwrd, m, n, x, ldx, k) DLAPMR rearranges rows of a matrix as specified by a permutation vector. subroutine slapmr (forwrd, m, n, x, ldx, k) SLAPMR rearranges rows of a matrix as specified by a permutation vector. subroutine zlapmr (forwrd, m, n, x, ldx, k) ZLAPMR rearranges rows of a matrix as specified by a permutation vector.</p> <h2>Function Documentation</h2> <h3>subroutine clapmr (logical forwrd, integer m, integer n, complex, dimension( ldx, * ) x, integer ldx, integer, dimension( * ) k)</h3>
<p><b>CLAPMR</b> rearranges rows of a matrix as specified by a permutation vector.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAPMR rearranges the rows of the M by N matrix X as specified
!&gt; by the permutation K(1),K(2),...,K(M) of the integers 1,...,M.
!&gt; If FORWRD = .TRUE.,  forward permutation:
!&gt;
!&gt;      X(K(I),*) is moved X(I,*) for I = 1,2,...,M.
!&gt;
!&gt; If FORWRD = .FALSE., backward permutation:
!&gt;
!&gt;      X(I,*) is moved to X(K(I),*) for I = 1,2,...,M.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FORWRD</i></p>
<pre>!&gt;          FORWRD is LOGICAL
!&gt;          = .TRUE., forward permutation
!&gt;          = .FALSE., backward permutation
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix X. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix X. N &gt;= 0.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,N)
!&gt;          On entry, the M by N matrix X.
!&gt;          On exit, X contains the permuted matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X, LDX &gt;= MAX(1,M).
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER array, dimension (M)
!&gt;          On entry, K contains the permutation vector. K is used as
!&gt;          internal workspace, but reset to its original value on
!&gt;          output.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlapmr (logical forwrd, integer m, integer n, double precision, dimension( ldx, * ) x, integer ldx, integer, dimension( * ) k)</h3>
<p><b>DLAPMR</b> rearranges rows of a matrix as specified by a permutation vector.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAPMR rearranges the rows of the M by N matrix X as specified
!&gt; by the permutation K(1),K(2),...,K(M) of the integers 1,...,M.
!&gt; If FORWRD = .TRUE.,  forward permutation:
!&gt;
!&gt;      X(K(I),*) is moved X(I,*) for I = 1,2,...,M.
!&gt;
!&gt; If FORWRD = .FALSE., backward permutation:
!&gt;
!&gt;      X(I,*) is moved to X(K(I),*) for I = 1,2,...,M.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FORWRD</i></p>
<pre>!&gt;          FORWRD is LOGICAL
!&gt;          = .TRUE., forward permutation
!&gt;          = .FALSE., backward permutation
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix X. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix X. N &gt;= 0.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,N)
!&gt;          On entry, the M by N matrix X.
!&gt;          On exit, X contains the permuted matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X, LDX &gt;= MAX(1,M).
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER array, dimension (M)
!&gt;          On entry, K contains the permutation vector. K is used as
!&gt;          internal workspace, but reset to its original value on
!&gt;          output.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slapmr (logical forwrd, integer m, integer n, real, dimension( ldx, * ) x, integer ldx, integer, dimension( * ) k)</h3>
<p><b>SLAPMR</b> rearranges rows of a matrix as specified by a permutation vector.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAPMR rearranges the rows of the M by N matrix X as specified
!&gt; by the permutation K(1),K(2),...,K(M) of the integers 1,...,M.
!&gt; If FORWRD = .TRUE.,  forward permutation:
!&gt;
!&gt;      X(K(I),*) is moved X(I,*) for I = 1,2,...,M.
!&gt;
!&gt; If FORWRD = .FALSE., backward permutation:
!&gt;
!&gt;      X(I,*) is moved to X(K(I),*) for I = 1,2,...,M.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FORWRD</i></p>
<pre>!&gt;          FORWRD is LOGICAL
!&gt;          = .TRUE., forward permutation
!&gt;          = .FALSE., backward permutation
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix X. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix X. N &gt;= 0.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,N)
!&gt;          On entry, the M by N matrix X.
!&gt;          On exit, X contains the permuted matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X, LDX &gt;= MAX(1,M).
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER array, dimension (M)
!&gt;          On entry, K contains the permutation vector. K is used as
!&gt;          internal workspace, but reset to its original value on
!&gt;          output.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlapmr (logical forwrd, integer m, integer n, complex*16, dimension( ldx, * ) x, integer ldx, integer, dimension( * ) k)</h3>
<p><b>ZLAPMR</b> rearranges rows of a matrix as specified by a permutation vector.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAPMR rearranges the rows of the M by N matrix X as specified
!&gt; by the permutation K(1),K(2),...,K(M) of the integers 1,...,M.
!&gt; If FORWRD = .TRUE.,  forward permutation:
!&gt;
!&gt;      X(K(I),*) is moved X(I,*) for I = 1,2,...,M.
!&gt;
!&gt; If FORWRD = .FALSE., backward permutation:
!&gt;
!&gt;      X(I,*) is moved to X(K(I),*) for I = 1,2,...,M.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FORWRD</i></p>
<pre>!&gt;          FORWRD is LOGICAL
!&gt;          = .TRUE., forward permutation
!&gt;          = .FALSE., backward permutation
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix X. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix X. N &gt;= 0.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,N)
!&gt;          On entry, the M by N matrix X.
!&gt;          On exit, X contains the permuted matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X, LDX &gt;= MAX(1,M).
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER array, dimension (M)
!&gt;          On entry, K contains the permutation vector. K is used as
!&gt;          internal workspace, but reset to its original value on
!&gt;          output.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
