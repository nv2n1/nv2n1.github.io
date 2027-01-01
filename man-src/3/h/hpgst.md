---
title: "hpgst(3)"
name: "hpgst"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hpgst/"
description: "hpgst – {hp,sp}gst: reduction to standard form, packed"
---

<p>hpgst – {hp,sp}gst: reduction to standard form, packed</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chpgst (itype, uplo, n, ap, bp, info) CHPGST subroutine dspgst (itype, uplo, n, ap, bp, info) DSPGST subroutine sspgst (itype, uplo, n, ap, bp, info) SSPGST subroutine zhpgst (itype, uplo, n, ap, bp, info) ZHPGST</p> <h2>Function Documentation</h2> <h3>subroutine chpgst (integer itype, character uplo, integer n, complex, dimension( * ) ap, complex, dimension( * ) bp, integer info)</h3>
<p><b>CHPGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPGST reduces a complex Hermitian-definite generalized
!&gt; eigenproblem to standard form, using packed storage.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**H or L**H*A*L.
!&gt;
!&gt; B must have been previously factorized as U**H*U or L*L**H by CPPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H);
!&gt;          = 2 or 3: compute U*A*U**H or L**H*A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored and B is factored as
!&gt;                  U**H*U;
!&gt;          = 'L':  Lower triangle of A is stored and B is factored as
!&gt;                  L*L**H.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, if INFO = 0, the transformed matrix, stored in the
!&gt;          same format as A.
!&gt; </pre>
<p><i>BP</i></p>

<pre>!&gt;          BP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The triangular factor from the Cholesky factorization of B,
!&gt;          stored in the same format as A, as returned by CPPTRF.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dspgst (integer itype, character uplo, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) bp, integer info)</h3>
<p><b>DSPGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPGST reduces a real symmetric-definite generalized eigenproblem
!&gt; to standard form, using packed storage.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**T or L**T*A*L.
!&gt;
!&gt; B must have been previously factorized as U**T*U or L*L**T by DPPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T);
!&gt;          = 2 or 3: compute U*A*U**T or L**T*A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored and B is factored as
!&gt;                  U**T*U;
!&gt;          = 'L':  Lower triangle of A is stored and B is factored as
!&gt;                  L*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, if INFO = 0, the transformed matrix, stored in the
!&gt;          same format as A.
!&gt; </pre>
<p><i>BP</i></p>

<pre>!&gt;          BP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          The triangular factor from the Cholesky factorization of B,
!&gt;          stored in the same format as A, as returned by DPPTRF.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sspgst (integer itype, character uplo, integer n, real, dimension( * ) ap, real, dimension( * ) bp, integer info)</h3>
<p><b>SSPGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPGST reduces a real symmetric-definite generalized eigenproblem
!&gt; to standard form, using packed storage.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**T or L**T*A*L.
!&gt;
!&gt; B must have been previously factorized as U**T*U or L*L**T by SPPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T);
!&gt;          = 2 or 3: compute U*A*U**T or L**T*A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored and B is factored as
!&gt;                  U**T*U;
!&gt;          = 'L':  Lower triangle of A is stored and B is factored as
!&gt;                  L*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, if INFO = 0, the transformed matrix, stored in the
!&gt;          same format as A.
!&gt; </pre>
<p><i>BP</i></p>

<pre>!&gt;          BP is REAL array, dimension (N*(N+1)/2)
!&gt;          The triangular factor from the Cholesky factorization of B,
!&gt;          stored in the same format as A, as returned by SPPTRF.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhpgst (integer itype, character uplo, integer n, complex*16, dimension( * ) ap, complex*16, dimension( * ) bp, integer info)</h3>
<p><b>ZHPGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPGST reduces a complex Hermitian-definite generalized
!&gt; eigenproblem to standard form, using packed storage.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**H or L**H*A*L.
!&gt;
!&gt; B must have been previously factorized as U**H*U or L*L**H by ZPPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H);
!&gt;          = 2 or 3: compute U*A*U**H or L**H*A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored and B is factored as
!&gt;                  U**H*U;
!&gt;          = 'L':  Lower triangle of A is stored and B is factored as
!&gt;                  L*L**H.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, if INFO = 0, the transformed matrix, stored in the
!&gt;          same format as A.
!&gt; </pre>
<p><i>BP</i></p>

<pre>!&gt;          BP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The triangular factor from the Cholesky factorization of B,
!&gt;          stored in the same format as A, as returned by ZPPTRF.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
