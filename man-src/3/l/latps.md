---
title: "latps(3)"
name: "latps"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latps/"
description: "latps – latps: triangular solve with robust scaling"
---

<p>latps – latps: triangular solve with robust scaling</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clatps (uplo, trans, diag, normin, n, ap, x, scale, cnorm, info) CLATPS solves a triangular system of equations with the matrix held in packed storage. subroutine dlatps (uplo, trans, diag, normin, n, ap, x, scale, cnorm, info) DLATPS solves a triangular system of equations with the matrix held in packed storage. subroutine slatps (uplo, trans, diag, normin, n, ap, x, scale, cnorm, info) SLATPS solves a triangular system of equations with the matrix held in packed storage. subroutine zlatps (uplo, trans, diag, normin, n, ap, x, scale, cnorm, info) ZLATPS solves a triangular system of equations with the matrix held in packed storage.</p> <h2>Function Documentation</h2> <h3>subroutine clatps (character uplo, character trans, character diag, character normin, integer n, complex, dimension( * ) ap, complex, dimension( * ) x, real scale, real, dimension( * ) cnorm, integer info)</h3>
<p><b>CLATPS</b> solves a triangular system of equations with the matrix held in packed storage.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLATPS solves one of the triangular systems
!&gt;
!&gt;    A * x = s*b,  A**T * x = s*b,  or  A**H * x = s*b,
!&gt;
!&gt; with scaling to prevent overflow, where A is an upper or lower
!&gt; triangular matrix stored in packed form.  Here A**T denotes the
!&gt; transpose of A, A**H denotes the conjugate transpose of A, x and b
!&gt; are n-element vectors, and s is a scaling factor, usually less than
!&gt; or equal to 1, chosen so that the components of x will be less than
!&gt; the overflow threshold.  If the unscaled problem will not cause
!&gt; overflow, the Level 2 BLAS routine CTPSV is called. If the matrix A
!&gt; is singular (A(j,j) = 0 for some j), then s is set to 0 and a
!&gt; non-trivial solution to A*x = 0 is returned.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  Solve A * x = s*b     (No transpose)
!&gt;          = 'T':  Solve A**T * x = s*b  (Transpose)
!&gt;          = 'C':  Solve A**H * x = s*b  (Conjugate transpose)
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>NORMIN</i></p>

<pre>!&gt;          NORMIN is CHARACTER*1
!&gt;          Specifies whether CNORM has been set or not.
!&gt;          = 'Y':  CNORM contains the column norms on entry
!&gt;          = 'N':  CNORM is not set on entry.  On exit, the norms will
!&gt;                  be computed and stored in CNORM.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (N)
!&gt;          On entry, the right hand side b of the triangular system.
!&gt;          On exit, X is overwritten by the solution vector x.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          The scaling factor s for the triangular system
!&gt;             A * x = s*b,  A**T * x = s*b,  or  A**H * x = s*b.
!&gt;          If SCALE = 0, the matrix A is singular or badly scaled, and
!&gt;          the vector x is an exact or approximate solution to A*x = 0.
!&gt; </pre>
<p><i>CNORM</i></p>

<pre>!&gt;          CNORM is REAL array, dimension (N)
!&gt;
!&gt;          If NORMIN = 'Y', CNORM is an input argument and CNORM(j)
!&gt;          contains the norm of the off-diagonal part of the j-th column
!&gt;          of A.  If TRANS = 'N', CNORM(j) must be greater than or equal
!&gt;          to the infinity-norm, and if TRANS = 'T' or 'C', CNORM(j)
!&gt;          must be greater than or equal to the 1-norm.
!&gt;
!&gt;          If NORMIN = 'N', CNORM is an output argument and CNORM(j)
!&gt;          returns the 1-norm of the offdiagonal part of the j-th column
!&gt;          of A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  A rough bound on x is computed; if that is less than overflow, CTPSV
!&gt;  is called, otherwise, specific code is used which checks for possible
!&gt;  overflow or divide-by-zero at every operation.
!&gt;
!&gt;  A columnwise scheme is used for solving A*x = b.  The basic algorithm
!&gt;  if A is lower triangular is
!&gt;
!&gt;       x[1:n] := b[1:n]
!&gt;       for j = 1, ..., n
!&gt;            x(j) := x(j) / A(j,j)
!&gt;            x[j+1:n] := x[j+1:n] - x(j) * A[j+1:n,j]
!&gt;       end
!&gt;
!&gt;  Define bounds on the components of x after j iterations of the loop:
!&gt;     M(j) = bound on x[1:j]
!&gt;     G(j) = bound on x[j+1:n]
!&gt;  Initially, let M(0) = 0 and G(0) = max{x(i), i=1,...,n}.
!&gt;
!&gt;  Then for iteration j+1 we have
!&gt;     M(j+1) &lt;= G(j) / | A(j+1,j+1) |
!&gt;     G(j+1) &lt;= G(j) + M(j+1) * | A[j+2:n,j+1] |
!&gt;            &lt;= G(j) ( 1 + CNORM(j+1) / | A(j+1,j+1) | )
!&gt;
!&gt;  where CNORM(j+1) is greater than or equal to the infinity-norm of
!&gt;  column j+1 of A, not counting the diagonal.  Hence
!&gt;
!&gt;     G(j) &lt;= G(0) product ( 1 + CNORM(i) / | A(i,i) | )
!&gt;                  1&lt;=i&lt;=j
!&gt;  and
!&gt;
!&gt;     |x(j)| &lt;= ( G(0) / |A(j,j)| ) product ( 1 + CNORM(i) / |A(i,i)| )
!&gt;                                   1&lt;=i&lt; j
!&gt;
!&gt;  Since |x(j)| &lt;= M(j), we use the Level 2 BLAS routine CTPSV if the
!&gt;  reciprocal of the largest M(j), j=1,..,n, is larger than
!&gt;  max(underflow, 1/overflow).
!&gt;
!&gt;  The bound on x(j) is also used to determine when a step in the
!&gt;  columnwise method can be performed without fear of overflow.  If
!&gt;  the computed bound is greater than a large constant, x is scaled to
!&gt;  prevent overflow, but if the bound overflows, x is set to 0, x(j) to
!&gt;  1, and scale to 0, and a non-trivial solution to A*x = 0 is found.
!&gt;
!&gt;  Similarly, a row-wise scheme is used to solve A**T *x = b  or
!&gt;  A**H *x = b.  The basic algorithm for A upper triangular is
!&gt;
!&gt;       for j = 1, ..., n
!&gt;            x(j) := ( b(j) - A[1:j-1,j]' * x[1:j-1] ) / A(j,j)
!&gt;       end
!&gt;
!&gt;  We simultaneously compute two bounds
!&gt;       G(j) = bound on ( b(i) - A[1:i-1,i]' * x[1:i-1] ), 1&lt;=i&lt;=j
!&gt;       M(j) = bound on x(i), 1&lt;=i&lt;=j
!&gt;
!&gt;  The initial values are G(0) = 0, M(0) = max{b(i), i=1,..,n}, and we
!&gt;  add the constraint G(j) &gt;= G(j-1) and M(j) &gt;= M(j-1) for j &gt;= 1.
!&gt;  Then the bound on x(j) is
!&gt;
!&gt;       M(j) &lt;= M(j-1) * ( 1 + CNORM(j) ) / | A(j,j) |
!&gt;
!&gt;            &lt;= M(0) * product ( ( 1 + CNORM(i) ) / |A(i,i)| )
!&gt;                      1&lt;=i&lt;=j
!&gt;
!&gt;  and we can safely call CTPSV if 1/M(n) and 1/G(n) are both greater
!&gt;  than max(underflow, 1/overflow).
!&gt; </pre> <h3>subroutine dlatps (character uplo, character trans, character diag, character normin, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) x, double precision scale, double precision, dimension( * ) cnorm, integer info)</h3>
<p><b>DLATPS</b> solves a triangular system of equations with the matrix held in packed storage.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATPS solves one of the triangular systems
!&gt;
!&gt;    A *x = s*b  or  A**T*x = s*b
!&gt;
!&gt; with scaling to prevent overflow, where A is an upper or lower
!&gt; triangular matrix stored in packed form.  Here A**T denotes the
!&gt; transpose of A, x and b are n-element vectors, and s is a scaling
!&gt; factor, usually less than or equal to 1, chosen so that the
!&gt; components of x will be less than the overflow threshold.  If the
!&gt; unscaled problem will not cause overflow, the Level 2 BLAS routine
!&gt; DTPSV is called. If the matrix A is singular (A(j,j) = 0 for some j),
!&gt; then s is set to 0 and a non-trivial solution to A*x = 0 is returned.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  Solve A * x = s*b  (No transpose)
!&gt;          = 'T':  Solve A**T* x = s*b  (Transpose)
!&gt;          = 'C':  Solve A**T* x = s*b  (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>NORMIN</i></p>

<pre>!&gt;          NORMIN is CHARACTER*1
!&gt;          Specifies whether CNORM has been set or not.
!&gt;          = 'Y':  CNORM contains the column norms on entry
!&gt;          = 'N':  CNORM is not set on entry.  On exit, the norms will
!&gt;                  be computed and stored in CNORM.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the right hand side b of the triangular system.
!&gt;          On exit, X is overwritten by the solution vector x.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          The scaling factor s for the triangular system
!&gt;             A * x = s*b  or  A**T* x = s*b.
!&gt;          If SCALE = 0, the matrix A is singular or badly scaled, and
!&gt;          the vector x is an exact or approximate solution to A*x = 0.
!&gt; </pre>
<p><i>CNORM</i></p>

<pre>!&gt;          CNORM is DOUBLE PRECISION array, dimension (N)
!&gt;
!&gt;          If NORMIN = 'Y', CNORM is an input argument and CNORM(j)
!&gt;          contains the norm of the off-diagonal part of the j-th column
!&gt;          of A.  If TRANS = 'N', CNORM(j) must be greater than or equal
!&gt;          to the infinity-norm, and if TRANS = 'T' or 'C', CNORM(j)
!&gt;          must be greater than or equal to the 1-norm.
!&gt;
!&gt;          If NORMIN = 'N', CNORM is an output argument and CNORM(j)
!&gt;          returns the 1-norm of the offdiagonal part of the j-th column
!&gt;          of A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  A rough bound on x is computed; if that is less than overflow, DTPSV
!&gt;  is called, otherwise, specific code is used which checks for possible
!&gt;  overflow or divide-by-zero at every operation.
!&gt;
!&gt;  A columnwise scheme is used for solving A*x = b.  The basic algorithm
!&gt;  if A is lower triangular is
!&gt;
!&gt;       x[1:n] := b[1:n]
!&gt;       for j = 1, ..., n
!&gt;            x(j) := x(j) / A(j,j)
!&gt;            x[j+1:n] := x[j+1:n] - x(j) * A[j+1:n,j]
!&gt;       end
!&gt;
!&gt;  Define bounds on the components of x after j iterations of the loop:
!&gt;     M(j) = bound on x[1:j]
!&gt;     G(j) = bound on x[j+1:n]
!&gt;  Initially, let M(0) = 0 and G(0) = max{x(i), i=1,...,n}.
!&gt;
!&gt;  Then for iteration j+1 we have
!&gt;     M(j+1) &lt;= G(j) / | A(j+1,j+1) |
!&gt;     G(j+1) &lt;= G(j) + M(j+1) * | A[j+2:n,j+1] |
!&gt;            &lt;= G(j) ( 1 + CNORM(j+1) / | A(j+1,j+1) | )
!&gt;
!&gt;  where CNORM(j+1) is greater than or equal to the infinity-norm of
!&gt;  column j+1 of A, not counting the diagonal.  Hence
!&gt;
!&gt;     G(j) &lt;= G(0) product ( 1 + CNORM(i) / | A(i,i) | )
!&gt;                  1&lt;=i&lt;=j
!&gt;  and
!&gt;
!&gt;     |x(j)| &lt;= ( G(0) / |A(j,j)| ) product ( 1 + CNORM(i) / |A(i,i)| )
!&gt;                                   1&lt;=i&lt; j
!&gt;
!&gt;  Since |x(j)| &lt;= M(j), we use the Level 2 BLAS routine DTPSV if the
!&gt;  reciprocal of the largest M(j), j=1,..,n, is larger than
!&gt;  max(underflow, 1/overflow).
!&gt;
!&gt;  The bound on x(j) is also used to determine when a step in the
!&gt;  columnwise method can be performed without fear of overflow.  If
!&gt;  the computed bound is greater than a large constant, x is scaled to
!&gt;  prevent overflow, but if the bound overflows, x is set to 0, x(j) to
!&gt;  1, and scale to 0, and a non-trivial solution to A*x = 0 is found.
!&gt;
!&gt;  Similarly, a row-wise scheme is used to solve A**T*x = b.  The basic
!&gt;  algorithm for A upper triangular is
!&gt;
!&gt;       for j = 1, ..., n
!&gt;            x(j) := ( b(j) - A[1:j-1,j]**T * x[1:j-1] ) / A(j,j)
!&gt;       end
!&gt;
!&gt;  We simultaneously compute two bounds
!&gt;       G(j) = bound on ( b(i) - A[1:i-1,i]**T * x[1:i-1] ), 1&lt;=i&lt;=j
!&gt;       M(j) = bound on x(i), 1&lt;=i&lt;=j
!&gt;
!&gt;  The initial values are G(0) = 0, M(0) = max{b(i), i=1,..,n}, and we
!&gt;  add the constraint G(j) &gt;= G(j-1) and M(j) &gt;= M(j-1) for j &gt;= 1.
!&gt;  Then the bound on x(j) is
!&gt;
!&gt;       M(j) &lt;= M(j-1) * ( 1 + CNORM(j) ) / | A(j,j) |
!&gt;
!&gt;            &lt;= M(0) * product ( ( 1 + CNORM(i) ) / |A(i,i)| )
!&gt;                      1&lt;=i&lt;=j
!&gt;
!&gt;  and we can safely call DTPSV if 1/M(n) and 1/G(n) are both greater
!&gt;  than max(underflow, 1/overflow).
!&gt; </pre> <h3>subroutine slatps (character uplo, character trans, character diag, character normin, integer n, real, dimension( * ) ap, real, dimension( * ) x, real scale, real, dimension( * ) cnorm, integer info)</h3>
<p><b>SLATPS</b> solves a triangular system of equations with the matrix held in packed storage.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLATPS solves one of the triangular systems
!&gt;
!&gt;    A *x = s*b  or  A**T*x = s*b
!&gt;
!&gt; with scaling to prevent overflow, where A is an upper or lower
!&gt; triangular matrix stored in packed form.  Here A**T denotes the
!&gt; transpose of A, x and b are n-element vectors, and s is a scaling
!&gt; factor, usually less than or equal to 1, chosen so that the
!&gt; components of x will be less than the overflow threshold.  If the
!&gt; unscaled problem will not cause overflow, the Level 2 BLAS routine
!&gt; STPSV is called. If the matrix A is singular (A(j,j) = 0 for some j),
!&gt; then s is set to 0 and a non-trivial solution to A*x = 0 is returned.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  Solve A * x = s*b  (No transpose)
!&gt;          = 'T':  Solve A**T* x = s*b  (Transpose)
!&gt;          = 'C':  Solve A**T* x = s*b  (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>NORMIN</i></p>

<pre>!&gt;          NORMIN is CHARACTER*1
!&gt;          Specifies whether CNORM has been set or not.
!&gt;          = 'Y':  CNORM contains the column norms on entry
!&gt;          = 'N':  CNORM is not set on entry.  On exit, the norms will
!&gt;                  be computed and stored in CNORM.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (N)
!&gt;          On entry, the right hand side b of the triangular system.
!&gt;          On exit, X is overwritten by the solution vector x.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          The scaling factor s for the triangular system
!&gt;             A * x = s*b  or  A**T* x = s*b.
!&gt;          If SCALE = 0, the matrix A is singular or badly scaled, and
!&gt;          the vector x is an exact or approximate solution to A*x = 0.
!&gt; </pre>
<p><i>CNORM</i></p>

<pre>!&gt;          CNORM is REAL array, dimension (N)
!&gt;
!&gt;          If NORMIN = 'Y', CNORM is an input argument and CNORM(j)
!&gt;          contains the norm of the off-diagonal part of the j-th column
!&gt;          of A.  If TRANS = 'N', CNORM(j) must be greater than or equal
!&gt;          to the infinity-norm, and if TRANS = 'T' or 'C', CNORM(j)
!&gt;          must be greater than or equal to the 1-norm.
!&gt;
!&gt;          If NORMIN = 'N', CNORM is an output argument and CNORM(j)
!&gt;          returns the 1-norm of the offdiagonal part of the j-th column
!&gt;          of A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  A rough bound on x is computed; if that is less than overflow, STPSV
!&gt;  is called, otherwise, specific code is used which checks for possible
!&gt;  overflow or divide-by-zero at every operation.
!&gt;
!&gt;  A columnwise scheme is used for solving A*x = b.  The basic algorithm
!&gt;  if A is lower triangular is
!&gt;
!&gt;       x[1:n] := b[1:n]
!&gt;       for j = 1, ..., n
!&gt;            x(j) := x(j) / A(j,j)
!&gt;            x[j+1:n] := x[j+1:n] - x(j) * A[j+1:n,j]
!&gt;       end
!&gt;
!&gt;  Define bounds on the components of x after j iterations of the loop:
!&gt;     M(j) = bound on x[1:j]
!&gt;     G(j) = bound on x[j+1:n]
!&gt;  Initially, let M(0) = 0 and G(0) = max{x(i), i=1,...,n}.
!&gt;
!&gt;  Then for iteration j+1 we have
!&gt;     M(j+1) &lt;= G(j) / | A(j+1,j+1) |
!&gt;     G(j+1) &lt;= G(j) + M(j+1) * | A[j+2:n,j+1] |
!&gt;            &lt;= G(j) ( 1 + CNORM(j+1) / | A(j+1,j+1) | )
!&gt;
!&gt;  where CNORM(j+1) is greater than or equal to the infinity-norm of
!&gt;  column j+1 of A, not counting the diagonal.  Hence
!&gt;
!&gt;     G(j) &lt;= G(0) product ( 1 + CNORM(i) / | A(i,i) | )
!&gt;                  1&lt;=i&lt;=j
!&gt;  and
!&gt;
!&gt;     |x(j)| &lt;= ( G(0) / |A(j,j)| ) product ( 1 + CNORM(i) / |A(i,i)| )
!&gt;                                   1&lt;=i&lt; j
!&gt;
!&gt;  Since |x(j)| &lt;= M(j), we use the Level 2 BLAS routine STPSV if the
!&gt;  reciprocal of the largest M(j), j=1,..,n, is larger than
!&gt;  max(underflow, 1/overflow).
!&gt;
!&gt;  The bound on x(j) is also used to determine when a step in the
!&gt;  columnwise method can be performed without fear of overflow.  If
!&gt;  the computed bound is greater than a large constant, x is scaled to
!&gt;  prevent overflow, but if the bound overflows, x is set to 0, x(j) to
!&gt;  1, and scale to 0, and a non-trivial solution to A*x = 0 is found.
!&gt;
!&gt;  Similarly, a row-wise scheme is used to solve A**T*x = b.  The basic
!&gt;  algorithm for A upper triangular is
!&gt;
!&gt;       for j = 1, ..., n
!&gt;            x(j) := ( b(j) - A[1:j-1,j]**T * x[1:j-1] ) / A(j,j)
!&gt;       end
!&gt;
!&gt;  We simultaneously compute two bounds
!&gt;       G(j) = bound on ( b(i) - A[1:i-1,i]**T * x[1:i-1] ), 1&lt;=i&lt;=j
!&gt;       M(j) = bound on x(i), 1&lt;=i&lt;=j
!&gt;
!&gt;  The initial values are G(0) = 0, M(0) = max{b(i), i=1,..,n}, and we
!&gt;  add the constraint G(j) &gt;= G(j-1) and M(j) &gt;= M(j-1) for j &gt;= 1.
!&gt;  Then the bound on x(j) is
!&gt;
!&gt;       M(j) &lt;= M(j-1) * ( 1 + CNORM(j) ) / | A(j,j) |
!&gt;
!&gt;            &lt;= M(0) * product ( ( 1 + CNORM(i) ) / |A(i,i)| )
!&gt;                      1&lt;=i&lt;=j
!&gt;
!&gt;  and we can safely call STPSV if 1/M(n) and 1/G(n) are both greater
!&gt;  than max(underflow, 1/overflow).
!&gt; </pre> <h3>subroutine zlatps (character uplo, character trans, character diag, character normin, integer n, complex*16, dimension( * ) ap, complex*16, dimension( * ) x, double precision scale, double precision, dimension( * ) cnorm, integer info)</h3>
<p><b>ZLATPS</b> solves a triangular system of equations with the matrix held in packed storage.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLATPS solves one of the triangular systems
!&gt;
!&gt;    A * x = s*b,  A**T * x = s*b,  or  A**H * x = s*b,
!&gt;
!&gt; with scaling to prevent overflow, where A is an upper or lower
!&gt; triangular matrix stored in packed form.  Here A**T denotes the
!&gt; transpose of A, A**H denotes the conjugate transpose of A, x and b
!&gt; are n-element vectors, and s is a scaling factor, usually less than
!&gt; or equal to 1, chosen so that the components of x will be less than
!&gt; the overflow threshold.  If the unscaled problem will not cause
!&gt; overflow, the Level 2 BLAS routine ZTPSV is called. If the matrix A
!&gt; is singular (A(j,j) = 0 for some j), then s is set to 0 and a
!&gt; non-trivial solution to A*x = 0 is returned.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  Solve A * x = s*b     (No transpose)
!&gt;          = 'T':  Solve A**T * x = s*b  (Transpose)
!&gt;          = 'C':  Solve A**H * x = s*b  (Conjugate transpose)
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>NORMIN</i></p>

<pre>!&gt;          NORMIN is CHARACTER*1
!&gt;          Specifies whether CNORM has been set or not.
!&gt;          = 'Y':  CNORM contains the column norms on entry
!&gt;          = 'N':  CNORM is not set on entry.  On exit, the norms will
!&gt;                  be computed and stored in CNORM.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangular matrix A, packed columnwise in
!&gt;          a linear array.  The j-th column of A is stored in the array
!&gt;          AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (N)
!&gt;          On entry, the right hand side b of the triangular system.
!&gt;          On exit, X is overwritten by the solution vector x.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          The scaling factor s for the triangular system
!&gt;             A * x = s*b,  A**T * x = s*b,  or  A**H * x = s*b.
!&gt;          If SCALE = 0, the matrix A is singular or badly scaled, and
!&gt;          the vector x is an exact or approximate solution to A*x = 0.
!&gt; </pre>
<p><i>CNORM</i></p>

<pre>!&gt;          CNORM is DOUBLE PRECISION array, dimension (N)
!&gt;
!&gt;          If NORMIN = 'Y', CNORM is an input argument and CNORM(j)
!&gt;          contains the norm of the off-diagonal part of the j-th column
!&gt;          of A.  If TRANS = 'N', CNORM(j) must be greater than or equal
!&gt;          to the infinity-norm, and if TRANS = 'T' or 'C', CNORM(j)
!&gt;          must be greater than or equal to the 1-norm.
!&gt;
!&gt;          If NORMIN = 'N', CNORM is an output argument and CNORM(j)
!&gt;          returns the 1-norm of the offdiagonal part of the j-th column
!&gt;          of A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  A rough bound on x is computed; if that is less than overflow, ZTPSV
!&gt;  is called, otherwise, specific code is used which checks for possible
!&gt;  overflow or divide-by-zero at every operation.
!&gt;
!&gt;  A columnwise scheme is used for solving A*x = b.  The basic algorithm
!&gt;  if A is lower triangular is
!&gt;
!&gt;       x[1:n] := b[1:n]
!&gt;       for j = 1, ..., n
!&gt;            x(j) := x(j) / A(j,j)
!&gt;            x[j+1:n] := x[j+1:n] - x(j) * A[j+1:n,j]
!&gt;       end
!&gt;
!&gt;  Define bounds on the components of x after j iterations of the loop:
!&gt;     M(j) = bound on x[1:j]
!&gt;     G(j) = bound on x[j+1:n]
!&gt;  Initially, let M(0) = 0 and G(0) = max{x(i), i=1,...,n}.
!&gt;
!&gt;  Then for iteration j+1 we have
!&gt;     M(j+1) &lt;= G(j) / | A(j+1,j+1) |
!&gt;     G(j+1) &lt;= G(j) + M(j+1) * | A[j+2:n,j+1] |
!&gt;            &lt;= G(j) ( 1 + CNORM(j+1) / | A(j+1,j+1) | )
!&gt;
!&gt;  where CNORM(j+1) is greater than or equal to the infinity-norm of
!&gt;  column j+1 of A, not counting the diagonal.  Hence
!&gt;
!&gt;     G(j) &lt;= G(0) product ( 1 + CNORM(i) / | A(i,i) | )
!&gt;                  1&lt;=i&lt;=j
!&gt;  and
!&gt;
!&gt;     |x(j)| &lt;= ( G(0) / |A(j,j)| ) product ( 1 + CNORM(i) / |A(i,i)| )
!&gt;                                   1&lt;=i&lt; j
!&gt;
!&gt;  Since |x(j)| &lt;= M(j), we use the Level 2 BLAS routine ZTPSV if the
!&gt;  reciprocal of the largest M(j), j=1,..,n, is larger than
!&gt;  max(underflow, 1/overflow).
!&gt;
!&gt;  The bound on x(j) is also used to determine when a step in the
!&gt;  columnwise method can be performed without fear of overflow.  If
!&gt;  the computed bound is greater than a large constant, x is scaled to
!&gt;  prevent overflow, but if the bound overflows, x is set to 0, x(j) to
!&gt;  1, and scale to 0, and a non-trivial solution to A*x = 0 is found.
!&gt;
!&gt;  Similarly, a row-wise scheme is used to solve A**T *x = b  or
!&gt;  A**H *x = b.  The basic algorithm for A upper triangular is
!&gt;
!&gt;       for j = 1, ..., n
!&gt;            x(j) := ( b(j) - A[1:j-1,j]' * x[1:j-1] ) / A(j,j)
!&gt;       end
!&gt;
!&gt;  We simultaneously compute two bounds
!&gt;       G(j) = bound on ( b(i) - A[1:i-1,i]' * x[1:i-1] ), 1&lt;=i&lt;=j
!&gt;       M(j) = bound on x(i), 1&lt;=i&lt;=j
!&gt;
!&gt;  The initial values are G(0) = 0, M(0) = max{b(i), i=1,..,n}, and we
!&gt;  add the constraint G(j) &gt;= G(j-1) and M(j) &gt;= M(j-1) for j &gt;= 1.
!&gt;  Then the bound on x(j) is
!&gt;
!&gt;       M(j) &lt;= M(j-1) * ( 1 + CNORM(j) ) / | A(j,j) |
!&gt;
!&gt;            &lt;= M(0) * product ( ( 1 + CNORM(i) ) / |A(i,i)| )
!&gt;                      1&lt;=i&lt;=j
!&gt;
!&gt;  and we can safely call ZTPSV if 1/M(n) and 1/G(n) are both greater
!&gt;  than max(underflow, 1/overflow).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
