---
title: "lasy2(3)"
name: "lasy2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasy2/"
description: "lasy2 – lasy2: Sylvester equation"
---

<p>lasy2 – lasy2: Sylvester equation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasy2 (ltranl, ltranr, isgn, n1, n2, tl, ldtl, tr, ldtr, b, ldb, scale, x, ldx, xnorm, info) DLASY2 solves the Sylvester matrix equation where the matrices are of order 1 or 2. subroutine slasy2 (ltranl, ltranr, isgn, n1, n2, tl, ldtl, tr, ldtr, b, ldb, scale, x, ldx, xnorm, info) SLASY2 solves the Sylvester matrix equation where the matrices are of order 1 or 2.</p> <h2>Function Documentation</h2> <h3>subroutine dlasy2 (logical ltranl, logical ltranr, integer isgn, integer n1, integer n2, double precision, dimension( ldtl, * ) tl, integer ldtl, double precision, dimension( ldtr, * ) tr, integer ldtr, double precision, dimension( ldb, * ) b, integer ldb, double precision scale, double precision, dimension( ldx, * ) x, integer ldx, double precision xnorm, integer info)</h3>
<p><b>DLASY2</b> solves the Sylvester matrix equation where the matrices are of order 1 or 2.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASY2 solves for the N1 by N2 matrix X, 1 &lt;= N1,N2 &lt;= 2, in
!&gt;
!&gt;        op(TL)*X + ISGN*X*op(TR) = SCALE*B,
!&gt;
!&gt; where TL is N1 by N1, TR is N2 by N2, B is N1 by N2, and ISGN = 1 or
!&gt; -1.  op(T) = T or T**T, where T**T denotes the transpose of T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>LTRANL</i></p>
<pre>!&gt;          LTRANL is LOGICAL
!&gt;          On entry, LTRANL specifies the op(TL):
!&gt;             = .FALSE., op(TL) = TL,
!&gt;             = .TRUE., op(TL) = TL**T.
!&gt; </pre>
<p><i>LTRANR</i></p>

<pre>!&gt;          LTRANR is LOGICAL
!&gt;          On entry, LTRANR specifies the op(TR):
!&gt;            = .FALSE., op(TR) = TR,
!&gt;            = .TRUE., op(TR) = TR**T.
!&gt; </pre>
<p><i>ISGN</i></p>

<pre>!&gt;          ISGN is INTEGER
!&gt;          On entry, ISGN specifies the sign of the equation
!&gt;          as described before. ISGN may only be 1 or -1.
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          On entry, N1 specifies the order of matrix TL.
!&gt;          N1 may only be 0, 1 or 2.
!&gt; </pre>
<p><i>N2</i></p>

<pre>!&gt;          N2 is INTEGER
!&gt;          On entry, N2 specifies the order of matrix TR.
!&gt;          N2 may only be 0, 1 or 2.
!&gt; </pre>
<p><i>TL</i></p>

<pre>!&gt;          TL is DOUBLE PRECISION array, dimension (LDTL,2)
!&gt;          On entry, TL contains an N1 by N1 matrix.
!&gt; </pre>
<p><i>LDTL</i></p>

<pre>!&gt;          LDTL is INTEGER
!&gt;          The leading dimension of the matrix TL. LDTL &gt;= max(1,N1).
!&gt; </pre>
<p><i>TR</i></p>

<pre>!&gt;          TR is DOUBLE PRECISION array, dimension (LDTR,2)
!&gt;          On entry, TR contains an N2 by N2 matrix.
!&gt; </pre>
<p><i>LDTR</i></p>

<pre>!&gt;          LDTR is INTEGER
!&gt;          The leading dimension of the matrix TR. LDTR &gt;= max(1,N2).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,2)
!&gt;          On entry, the N1 by N2 matrix B contains the right-hand
!&gt;          side of the equation.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the matrix B. LDB &gt;= max(1,N1).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          On exit, SCALE contains the scale factor. SCALE is chosen
!&gt;          less than or equal to 1 to prevent the solution overflowing.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,2)
!&gt;          On exit, X contains the N1 by N2 solution.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the matrix X. LDX &gt;= max(1,N1).
!&gt; </pre>
<p><i>XNORM</i></p>

<pre>!&gt;          XNORM is DOUBLE PRECISION
!&gt;          On exit, XNORM is the infinity-norm of the solution.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, INFO is set to
!&gt;             0: successful exit.
!&gt;             1: TL and TR have too close eigenvalues, so TL or
!&gt;                TR is perturbed to get a nonsingular equation.
!&gt;          NOTE: In the interests of speed, this routine does not
!&gt;                check the inputs for errors.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slasy2 (logical ltranl, logical ltranr, integer isgn, integer n1, integer n2, real, dimension( ldtl, * ) tl, integer ldtl, real, dimension( ldtr, * ) tr, integer ldtr, real, dimension( ldb, * ) b, integer ldb, real scale, real, dimension( ldx, * ) x, integer ldx, real xnorm, integer info)</h3>
<p><b>SLASY2</b> solves the Sylvester matrix equation where the matrices are of order 1 or 2.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASY2 solves for the N1 by N2 matrix X, 1 &lt;= N1,N2 &lt;= 2, in
!&gt;
!&gt;        op(TL)*X + ISGN*X*op(TR) = SCALE*B,
!&gt;
!&gt; where TL is N1 by N1, TR is N2 by N2, B is N1 by N2, and ISGN = 1 or
!&gt; -1.  op(T) = T or T**T, where T**T denotes the transpose of T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>LTRANL</i></p>
<pre>!&gt;          LTRANL is LOGICAL
!&gt;          On entry, LTRANL specifies the op(TL):
!&gt;             = .FALSE., op(TL) = TL,
!&gt;             = .TRUE., op(TL) = TL**T.
!&gt; </pre>
<p><i>LTRANR</i></p>

<pre>!&gt;          LTRANR is LOGICAL
!&gt;          On entry, LTRANR specifies the op(TR):
!&gt;            = .FALSE., op(TR) = TR,
!&gt;            = .TRUE., op(TR) = TR**T.
!&gt; </pre>
<p><i>ISGN</i></p>

<pre>!&gt;          ISGN is INTEGER
!&gt;          On entry, ISGN specifies the sign of the equation
!&gt;          as described before. ISGN may only be 1 or -1.
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          On entry, N1 specifies the order of matrix TL.
!&gt;          N1 may only be 0, 1 or 2.
!&gt; </pre>
<p><i>N2</i></p>

<pre>!&gt;          N2 is INTEGER
!&gt;          On entry, N2 specifies the order of matrix TR.
!&gt;          N2 may only be 0, 1 or 2.
!&gt; </pre>
<p><i>TL</i></p>

<pre>!&gt;          TL is REAL array, dimension (LDTL,2)
!&gt;          On entry, TL contains an N1 by N1 matrix.
!&gt; </pre>
<p><i>LDTL</i></p>

<pre>!&gt;          LDTL is INTEGER
!&gt;          The leading dimension of the matrix TL. LDTL &gt;= max(1,N1).
!&gt; </pre>
<p><i>TR</i></p>

<pre>!&gt;          TR is REAL array, dimension (LDTR,2)
!&gt;          On entry, TR contains an N2 by N2 matrix.
!&gt; </pre>
<p><i>LDTR</i></p>

<pre>!&gt;          LDTR is INTEGER
!&gt;          The leading dimension of the matrix TR. LDTR &gt;= max(1,N2).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,2)
!&gt;          On entry, the N1 by N2 matrix B contains the right-hand
!&gt;          side of the equation.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the matrix B. LDB &gt;= max(1,N1).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          On exit, SCALE contains the scale factor. SCALE is chosen
!&gt;          less than or equal to 1 to prevent the solution overflowing.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,2)
!&gt;          On exit, X contains the N1 by N2 solution.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the matrix X. LDX &gt;= max(1,N1).
!&gt; </pre>
<p><i>XNORM</i></p>

<pre>!&gt;          XNORM is REAL
!&gt;          On exit, XNORM is the infinity-norm of the solution.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, INFO is set to
!&gt;             0: successful exit.
!&gt;             1: TL and TR have too close eigenvalues, so TL or
!&gt;                TR is perturbed to get a nonsingular equation.
!&gt;          NOTE: In the interests of speed, this routine does not
!&gt;                check the inputs for errors.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
