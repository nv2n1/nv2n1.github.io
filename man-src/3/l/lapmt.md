---
title: "lapmt(3)"
name: "lapmt"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lapmt/"
description: "lapmt – lapmt: permute cols"
---

<p>lapmt – lapmt: permute cols</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clapmt (forwrd, m, n, x, ldx, k) CLAPMT performs a forward or backward permutation of the columns of a matrix. subroutine dlapmt (forwrd, m, n, x, ldx, k) DLAPMT performs a forward or backward permutation of the columns of a matrix. subroutine slapmt (forwrd, m, n, x, ldx, k) SLAPMT performs a forward or backward permutation of the columns of a matrix. subroutine zlapmt (forwrd, m, n, x, ldx, k) ZLAPMT performs a forward or backward permutation of the columns of a matrix.</p> <h2>Function Documentation</h2> <h3>subroutine clapmt (logical forwrd, integer m, integer n, complex, dimension( ldx, * ) x, integer ldx, integer, dimension( * ) k)</h3>
<p><b>CLAPMT</b> performs a forward or backward permutation of the columns of a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAPMT rearranges the columns of the M by N matrix X as specified
!&gt; by the permutation K(1),K(2),...,K(N) of the integers 1,...,N.
!&gt; If FORWRD = .TRUE.,  forward permutation:
!&gt;
!&gt;      X(*,K(J)) is moved X(*,J) for J = 1,2,...,N.
!&gt;
!&gt; If FORWRD = .FALSE., backward permutation:
!&gt;
!&gt;      X(*,J) is moved to X(*,K(J)) for J = 1,2,...,N.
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

<pre>!&gt;          K is INTEGER array, dimension (N)
!&gt;          On entry, K contains the permutation vector. K is used as
!&gt;          internal workspace, but reset to its original value on
!&gt;          output.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlapmt (logical forwrd, integer m, integer n, double precision, dimension( ldx, * ) x, integer ldx, integer, dimension( * ) k)</h3>
<p><b>DLAPMT</b> performs a forward or backward permutation of the columns of a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAPMT rearranges the columns of the M by N matrix X as specified
!&gt; by the permutation K(1),K(2),...,K(N) of the integers 1,...,N.
!&gt; If FORWRD = .TRUE.,  forward permutation:
!&gt;
!&gt;      X(*,K(J)) is moved X(*,J) for J = 1,2,...,N.
!&gt;
!&gt; If FORWRD = .FALSE., backward permutation:
!&gt;
!&gt;      X(*,J) is moved to X(*,K(J)) for J = 1,2,...,N.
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

<pre>!&gt;          K is INTEGER array, dimension (N)
!&gt;          On entry, K contains the permutation vector. K is used as
!&gt;          internal workspace, but reset to its original value on
!&gt;          output.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slapmt (logical forwrd, integer m, integer n, real, dimension( ldx, * ) x, integer ldx, integer, dimension( * ) k)</h3>
<p><b>SLAPMT</b> performs a forward or backward permutation of the columns of a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAPMT rearranges the columns of the M by N matrix X as specified
!&gt; by the permutation K(1),K(2),...,K(N) of the integers 1,...,N.
!&gt; If FORWRD = .TRUE.,  forward permutation:
!&gt;
!&gt;      X(*,K(J)) is moved X(*,J) for J = 1,2,...,N.
!&gt;
!&gt; If FORWRD = .FALSE., backward permutation:
!&gt;
!&gt;      X(*,J) is moved to X(*,K(J)) for J = 1,2,...,N.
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

<pre>!&gt;          K is INTEGER array, dimension (N)
!&gt;          On entry, K contains the permutation vector. K is used as
!&gt;          internal workspace, but reset to its original value on
!&gt;          output.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlapmt (logical forwrd, integer m, integer n, complex*16, dimension( ldx, * ) x, integer ldx, integer, dimension( * ) k)</h3>
<p><b>ZLAPMT</b> performs a forward or backward permutation of the columns of a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAPMT rearranges the columns of the M by N matrix X as specified
!&gt; by the permutation K(1),K(2),...,K(N) of the integers 1,...,N.
!&gt; If FORWRD = .TRUE.,  forward permutation:
!&gt;
!&gt;      X(*,K(J)) is moved X(*,J) for J = 1,2,...,N.
!&gt;
!&gt; If FORWRD = .FALSE., backward permutation:
!&gt;
!&gt;      X(*,J) is moved to X(*,K(J)) for J = 1,2,...,N.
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

<pre>!&gt;          K is INTEGER array, dimension (N)
!&gt;          On entry, K contains the permutation vector. K is used as
!&gt;          internal workspace, but reset to its original value on
!&gt;          output.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
