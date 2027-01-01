---
title: "lacon(3)"
name: "lacon"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lacon/"
description: "lacon – lacon: 1-norm estimate, e.g., || A^{-1} ||_1 in gecon, old"
---

<p>lacon – lacon: 1-norm estimate, e.g., || A^{-1} ||_1 in gecon, old</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clacon (n, v, x, est, kase) CLACON estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products. subroutine dlacon (n, v, x, isgn, est, kase) DLACON estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products. subroutine slacon (n, v, x, isgn, est, kase) SLACON estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products. subroutine zlacon (n, v, x, est, kase) ZLACON estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products.</p> <h2>Function Documentation</h2> <h3>subroutine clacon (integer n, complex, dimension( n ) v, complex, dimension( n ) x, real est, integer kase)</h3>
<p><b>CLACON</b> estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLACON estimates the 1-norm of a square, complex matrix A.
!&gt; Reverse communication is used for evaluating matrix-vector products.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         The order of the matrix.  N &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (N)
!&gt;         On the final return, V = A*W,  where  EST = norm(V)/norm(W)
!&gt;         (W is not returned).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (N)
!&gt;         On an intermediate return, X should be overwritten by
!&gt;               A * X,   if KASE=1,
!&gt;               A**H * X,  if KASE=2,
!&gt;         where A**H is the conjugate transpose of A, and CLACON must be
!&gt;         re-called with all the other parameters unchanged.
!&gt; </pre>
<p><i>EST</i></p>

<pre>!&gt;          EST is REAL
!&gt;         On entry with KASE = 1 or 2 and JUMP = 3, EST should be
!&gt;         unchanged from the previous call to CLACON.
!&gt;         On exit, EST is an estimate (a lower bound) for norm(A).
!&gt; </pre>
<p><i>KASE</i></p>

<pre>!&gt;          KASE is INTEGER
!&gt;         On the initial call to CLACON, KASE should be 0.
!&gt;         On an intermediate return, KASE will be 1 or 2, indicating
!&gt;         whether X should be overwritten by A * X  or A**H * X.
!&gt;         On the final return from CLACON, KASE will again be 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>Originally named CONEST, dated March 16, 1988.
<br/>
Last modified: April, 1999</p>
<p><b>Contributors:</b></p>
<p>Nick Higham, University of Manchester</p>
<p><b>References:</b></p>
<p>N.J. Higham, &quot;FORTRAN codes for estimating the one-norm ofa real or complex matrix, with applications to condition estimation&quot;, ACM Trans. Math. Soft., vol. 14, no. 4, pp. 381-396, December 1988.</p> <h3>subroutine dlacon (integer n, double precision, dimension( * ) v, double precision, dimension( * ) x, integer, dimension( * ) isgn, double precision est, integer kase)</h3>
<p><b>DLACON</b> estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLACON estimates the 1-norm of a square, real matrix A.
!&gt; Reverse communication is used for evaluating matrix-vector products.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         The order of the matrix.  N &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (N)
!&gt;         On the final return, V = A*W,  where  EST = norm(V)/norm(W)
!&gt;         (W is not returned).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (N)
!&gt;         On an intermediate return, X should be overwritten by
!&gt;               A * X,   if KASE=1,
!&gt;               A**T * X,  if KASE=2,
!&gt;         and DLACON must be re-called with all the other parameters
!&gt;         unchanged.
!&gt; </pre>
<p><i>ISGN</i></p>

<pre>!&gt;          ISGN is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>EST</i></p>

<pre>!&gt;          EST is DOUBLE PRECISION
!&gt;         On entry with KASE = 1 or 2 and JUMP = 3, EST should be
!&gt;         unchanged from the previous call to DLACON.
!&gt;         On exit, EST is an estimate (a lower bound) for norm(A).
!&gt; </pre>
<p><i>KASE</i></p>

<pre>!&gt;          KASE is INTEGER
!&gt;         On the initial call to DLACON, KASE should be 0.
!&gt;         On an intermediate return, KASE will be 1 or 2, indicating
!&gt;         whether X should be overwritten by A * X  or A**T * X.
!&gt;         On the final return from DLACON, KASE will again be 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Nick Higham, University of Manchester.
<br/>
Originally named SONEST, dated March 16, 1988.</p>
<p><b>References:</b></p>
<p>N.J. Higham, &quot;FORTRAN codes for estimating the one-norm ofa real or complex matrix, with applications to condition estimation&quot;, ACM Trans. Math. Soft., vol. 14, no. 4, pp. 381-396, December 1988.</p> <h3>subroutine slacon (integer n, real, dimension( * ) v, real, dimension( * ) x, integer, dimension( * ) isgn, real est, integer kase)</h3>
<p><b>SLACON</b> estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLACON estimates the 1-norm of a square, real matrix A.
!&gt; Reverse communication is used for evaluating matrix-vector products.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         The order of the matrix.  N &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (N)
!&gt;         On the final return, V = A*W,  where  EST = norm(V)/norm(W)
!&gt;         (W is not returned).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (N)
!&gt;         On an intermediate return, X should be overwritten by
!&gt;               A * X,   if KASE=1,
!&gt;               A**T * X,  if KASE=2,
!&gt;         and SLACON must be re-called with all the other parameters
!&gt;         unchanged.
!&gt; </pre>
<p><i>ISGN</i></p>

<pre>!&gt;          ISGN is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>EST</i></p>

<pre>!&gt;          EST is REAL
!&gt;         On entry with KASE = 1 or 2 and JUMP = 3, EST should be
!&gt;         unchanged from the previous call to SLACON.
!&gt;         On exit, EST is an estimate (a lower bound) for norm(A).
!&gt; </pre>
<p><i>KASE</i></p>

<pre>!&gt;          KASE is INTEGER
!&gt;         On the initial call to SLACON, KASE should be 0.
!&gt;         On an intermediate return, KASE will be 1 or 2, indicating
!&gt;         whether X should be overwritten by A * X  or A**T * X.
!&gt;         On the final return from SLACON, KASE will again be 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Nick Higham, University of Manchester.
<br/>
Originally named SONEST, dated March 16, 1988.</p>
<p><b>References:</b></p>
<p>N.J. Higham, &quot;FORTRAN codes for estimating the one-norm ofa real or complex matrix, with applications to condition estimation&quot;, ACM Trans. Math. Soft., vol. 14, no. 4, pp. 381-396, December 1988.</p> <h3>subroutine zlacon (integer n, complex*16, dimension( n ) v, complex*16, dimension( n ) x, double precision est, integer kase)</h3>
<p><b>ZLACON</b> estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLACON estimates the 1-norm of a square, complex matrix A.
!&gt; Reverse communication is used for evaluating matrix-vector products.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         The order of the matrix.  N &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (N)
!&gt;         On the final return, V = A*W,  where  EST = norm(V)/norm(W)
!&gt;         (W is not returned).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (N)
!&gt;         On an intermediate return, X should be overwritten by
!&gt;               A * X,   if KASE=1,
!&gt;               A**H * X,  if KASE=2,
!&gt;         where A**H is the conjugate transpose of A, and ZLACON must be
!&gt;         re-called with all the other parameters unchanged.
!&gt; </pre>
<p><i>EST</i></p>

<pre>!&gt;          EST is DOUBLE PRECISION
!&gt;         On entry with KASE = 1 or 2 and JUMP = 3, EST should be
!&gt;         unchanged from the previous call to ZLACON.
!&gt;         On exit, EST is an estimate (a lower bound) for norm(A).
!&gt; </pre>
<p><i>KASE</i></p>

<pre>!&gt;          KASE is INTEGER
!&gt;         On the initial call to ZLACON, KASE should be 0.
!&gt;         On an intermediate return, KASE will be 1 or 2, indicating
!&gt;         whether X should be overwritten by A * X  or A**H * X.
!&gt;         On the final return from ZLACON, KASE will again be 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>Originally named CONEST, dated March 16, 1988.
<br/>
Last modified: April, 1999</p>
<p><b>Contributors:</b></p>
<p>Nick Higham, University of Manchester</p>
<p><b>References:</b></p>
<p>N.J. Higham, &quot;FORTRAN codes for estimating the one-norm ofa real or complex matrix, with applications to condition estimation&quot;, ACM Trans. Math. Soft., vol. 14, no. 4, pp. 381-396, December 1988.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
