---
title: "latrs(3)"
name: "latrs"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latrs/"
description: "latrs – latrs: triangular solve with robust scaling"
---

<p>latrs – latrs: triangular solve with robust scaling</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clatrs (uplo, trans, diag, normin, n, a, lda, x, scale, cnorm, info) CLATRS solves a triangular system of equations with the scale factor set to prevent overflow. subroutine dlatrs (uplo, trans, diag, normin, n, a, lda, x, scale, cnorm, info) DLATRS solves a triangular system of equations with the scale factor set to prevent overflow. subroutine slatrs (uplo, trans, diag, normin, n, a, lda, x, scale, cnorm, info) SLATRS solves a triangular system of equations with the scale factor set to prevent overflow. subroutine zlatrs (uplo, trans, diag, normin, n, a, lda, x, scale, cnorm, info) ZLATRS solves a triangular system of equations with the scale factor set to prevent overflow.</p> <h2>Function Documentation</h2> <h3>subroutine clatrs (character uplo, character trans, character diag, character normin, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) x, real scale, real, dimension( * ) cnorm, integer info)</h3>
<p><b>CLATRS</b> solves a triangular system of equations with the scale factor set to prevent overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLATRS solves one of the triangular systems
!&gt;
!&gt;    A * x = s*b,  A**T * x = s*b,  or  A**H * x = s*b,
!&gt;
!&gt; with scaling to prevent overflow.  Here A is an upper or lower
!&gt; triangular matrix, A**T denotes the transpose of A, A**H denotes the
!&gt; conjugate transpose of A, x and b are n-element vectors, and s is a
!&gt; scaling factor, usually less than or equal to 1, chosen so that the
!&gt; components of x will be less than the overflow threshold.  If the
!&gt; unscaled problem will not cause overflow, the Level 2 BLAS routine
!&gt; CTRSV is called. If the matrix A is singular (A(j,j) = 0 for some j),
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max (1,N).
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
!&gt;  A rough bound on x is computed; if that is less than overflow, CTRSV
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
!&gt;  Since |x(j)| &lt;= M(j), we use the Level 2 BLAS routine CTRSV if the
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
!&gt;  and we can safely call CTRSV if 1/M(n) and 1/G(n) are both greater
!&gt;  than max(underflow, 1/overflow).
!&gt; </pre> <h3>subroutine dlatrs (character uplo, character trans, character diag, character normin, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) x, double precision scale, double precision, dimension( * ) cnorm, integer info)</h3>
<p><b>DLATRS</b> solves a triangular system of equations with the scale factor set to prevent overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATRS solves one of the triangular systems
!&gt;
!&gt;    A *x = s*b  or  A**T *x = s*b
!&gt;
!&gt; with scaling to prevent overflow.  Here A is an upper or lower
!&gt; triangular matrix, A**T denotes the transpose of A, x and b are
!&gt; n-element vectors, and s is a scaling factor, usually less than
!&gt; or equal to 1, chosen so that the components of x will be less than
!&gt; the overflow threshold.  If the unscaled problem will not cause
!&gt; overflow, the Level 2 BLAS routine DTRSV is called.  If the matrix A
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max (1,N).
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
!&gt;  A rough bound on x is computed; if that is less than overflow, DTRSV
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
!&gt;  Since |x(j)| &lt;= M(j), we use the Level 2 BLAS routine DTRSV if the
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
!&gt;  and we can safely call DTRSV if 1/M(n) and 1/G(n) are both greater
!&gt;  than max(underflow, 1/overflow).
!&gt; </pre> <h3>subroutine slatrs (character uplo, character trans, character diag, character normin, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) x, real scale, real, dimension( * ) cnorm, integer info)</h3>
<p><b>SLATRS</b> solves a triangular system of equations with the scale factor set to prevent overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLATRS solves one of the triangular systems
!&gt;
!&gt;    A *x = s*b  or  A**T*x = s*b
!&gt;
!&gt; with scaling to prevent overflow.  Here A is an upper or lower
!&gt; triangular matrix, A**T denotes the transpose of A, x and b are
!&gt; n-element vectors, and s is a scaling factor, usually less than
!&gt; or equal to 1, chosen so that the components of x will be less than
!&gt; the overflow threshold.  If the unscaled problem will not cause
!&gt; overflow, the Level 2 BLAS routine STRSV is called.  If the matrix A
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max (1,N).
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
!&gt;  A rough bound on x is computed; if that is less than overflow, STRSV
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
!&gt;  Since |x(j)| &lt;= M(j), we use the Level 2 BLAS routine STRSV if the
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
!&gt;  and we can safely call STRSV if 1/M(n) and 1/G(n) are both greater
!&gt;  than max(underflow, 1/overflow).
!&gt; </pre> <h3>subroutine zlatrs (character uplo, character trans, character diag, character normin, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) x, double precision scale, double precision, dimension( * ) cnorm, integer info)</h3>
<p><b>ZLATRS</b> solves a triangular system of equations with the scale factor set to prevent overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLATRS solves one of the triangular systems
!&gt;
!&gt;    A * x = s*b,  A**T * x = s*b,  or  A**H * x = s*b,
!&gt;
!&gt; with scaling to prevent overflow.  Here A is an upper or lower
!&gt; triangular matrix, A**T denotes the transpose of A, A**H denotes the
!&gt; conjugate transpose of A, x and b are n-element vectors, and s is a
!&gt; scaling factor, usually less than or equal to 1, chosen so that the
!&gt; components of x will be less than the overflow threshold.  If the
!&gt; unscaled problem will not cause overflow, the Level 2 BLAS routine
!&gt; ZTRSV is called. If the matrix A is singular (A(j,j) = 0 for some j),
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max (1,N).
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
!&gt;  A rough bound on x is computed; if that is less than overflow, ZTRSV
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
!&gt;  Since |x(j)| &lt;= M(j), we use the Level 2 BLAS routine ZTRSV if the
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
!&gt;  and we can safely call ZTRSV if 1/M(n) and 1/G(n) are both greater
!&gt;  than max(underflow, 1/overflow).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
