---
title: "lacn2(3)"
name: "lacn2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lacn2/"
description: "lacn2 – lacn2: 1-norm estimate, e.g., || A^{-1} ||_1 in gecon"
---

<p>lacn2 – lacn2: 1-norm estimate, e.g., || A^{-1} ||_1 in gecon</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clacn2 (n, v, x, est, kase, isave) CLACN2 estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products. subroutine dlacn2 (n, v, x, isgn, est, kase, isave) DLACN2 estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products. subroutine slacn2 (n, v, x, isgn, est, kase, isave) SLACN2 estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products. subroutine zlacn2 (n, v, x, est, kase, isave) ZLACN2 estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products.</p> <h2>Function Documentation</h2> <h3>subroutine clacn2 (integer n, complex, dimension( * ) v, complex, dimension( * ) x, real est, integer kase, integer, dimension( 3 ) isave)</h3>
<p><b>CLACN2</b> estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLACN2 estimates the 1-norm of a square, complex matrix A.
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
!&gt;         where A**H is the conjugate transpose of A, and CLACN2 must be
!&gt;         re-called with all the other parameters unchanged.
!&gt; </pre>
<p><i>EST</i></p>

<pre>!&gt;          EST is REAL
!&gt;         On entry with KASE = 1 or 2 and ISAVE(1) = 3, EST should be
!&gt;         unchanged from the previous call to CLACN2.
!&gt;         On exit, EST is an estimate (a lower bound) for norm(A).
!&gt; </pre>
<p><i>KASE</i></p>

<pre>!&gt;          KASE is INTEGER
!&gt;         On the initial call to CLACN2, KASE should be 0.
!&gt;         On an intermediate return, KASE will be 1 or 2, indicating
!&gt;         whether X should be overwritten by A * X  or A**H * X.
!&gt;         On the final return from CLACN2, KASE will again be 0.
!&gt; </pre>
<p><i>ISAVE</i></p>

<pre>!&gt;          ISAVE is INTEGER array, dimension (3)
!&gt;         ISAVE is used to save variables between calls to SLACN2
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Originally named CONEST, dated March 16, 1988.
!&gt;
!&gt;  Last modified:  April, 1999
!&gt;
!&gt;  This is a thread safe version of CLACON, which uses the array ISAVE
!&gt;  in place of a SAVE statement, as follows:
!&gt;
!&gt;     CLACON     CLACN2
!&gt;      JUMP     ISAVE(1)
!&gt;      J        ISAVE(2)
!&gt;      ITER     ISAVE(3)
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Nick Higham, University of Manchester</p>
<p><b>References:</b></p>
<p>N.J. Higham, &quot;FORTRAN codes for estimating the one-norm ofa real or complex matrix, with applications to condition estimation&quot;, ACM Trans. Math. Soft., vol. 14, no. 4, pp. 381-396, December 1988.</p> <h3>subroutine dlacn2 (integer n, double precision, dimension( * ) v, double precision, dimension( * ) x, integer, dimension( * ) isgn, double precision est, integer kase, integer, dimension( 3 ) isave)</h3>
<p><b>DLACN2</b> estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLACN2 estimates the 1-norm of a square, real matrix A.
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
!&gt;         and DLACN2 must be re-called with all the other parameters
!&gt;         unchanged.
!&gt; </pre>
<p><i>ISGN</i></p>

<pre>!&gt;          ISGN is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>EST</i></p>

<pre>!&gt;          EST is DOUBLE PRECISION
!&gt;         On entry with KASE = 1 or 2 and ISAVE(1) = 3, EST should be
!&gt;         unchanged from the previous call to DLACN2.
!&gt;         On exit, EST is an estimate (a lower bound) for norm(A).
!&gt; </pre>
<p><i>KASE</i></p>

<pre>!&gt;          KASE is INTEGER
!&gt;         On the initial call to DLACN2, KASE should be 0.
!&gt;         On an intermediate return, KASE will be 1 or 2, indicating
!&gt;         whether X should be overwritten by A * X  or A**T * X.
!&gt;         On the final return from DLACN2, KASE will again be 0.
!&gt; </pre>
<p><i>ISAVE</i></p>

<pre>!&gt;          ISAVE is INTEGER array, dimension (3)
!&gt;         ISAVE is used to save variables between calls to DLACN2
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Originally named SONEST, dated March 16, 1988.
!&gt;
!&gt;  This is a thread safe version of DLACON, which uses the array ISAVE
!&gt;  in place of a SAVE statement, as follows:
!&gt;
!&gt;     DLACON     DLACN2
!&gt;      JUMP     ISAVE(1)
!&gt;      J        ISAVE(2)
!&gt;      ITER     ISAVE(3)
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Nick Higham, University of Manchester</p>
<p><b>References:</b></p>
<p>N.J. Higham, &quot;FORTRAN codes for estimating the one-norm ofa real or complex matrix, with applications to condition estimation&quot;, ACM Trans. Math. Soft., vol. 14, no. 4, pp. 381-396, December 1988.</p> <h3>subroutine slacn2 (integer n, real, dimension( * ) v, real, dimension( * ) x, integer, dimension( * ) isgn, real est, integer kase, integer, dimension( 3 ) isave)</h3>
<p><b>SLACN2</b> estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLACN2 estimates the 1-norm of a square, real matrix A.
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
!&gt;         and SLACN2 must be re-called with all the other parameters
!&gt;         unchanged.
!&gt; </pre>
<p><i>ISGN</i></p>

<pre>!&gt;          ISGN is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>EST</i></p>

<pre>!&gt;          EST is REAL
!&gt;         On entry with KASE = 1 or 2 and ISAVE(1) = 3, EST should be
!&gt;         unchanged from the previous call to SLACN2.
!&gt;         On exit, EST is an estimate (a lower bound) for norm(A).
!&gt; </pre>
<p><i>KASE</i></p>

<pre>!&gt;          KASE is INTEGER
!&gt;         On the initial call to SLACN2, KASE should be 0.
!&gt;         On an intermediate return, KASE will be 1 or 2, indicating
!&gt;         whether X should be overwritten by A * X  or A**T * X.
!&gt;         On the final return from SLACN2, KASE will again be 0.
!&gt; </pre>
<p><i>ISAVE</i></p>

<pre>!&gt;          ISAVE is INTEGER array, dimension (3)
!&gt;         ISAVE is used to save variables between calls to SLACN2
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Originally named SONEST, dated March 16, 1988.
!&gt;
!&gt;  This is a thread safe version of SLACON, which uses the array ISAVE
!&gt;  in place of a SAVE statement, as follows:
!&gt;
!&gt;     SLACON     SLACN2
!&gt;      JUMP     ISAVE(1)
!&gt;      J        ISAVE(2)
!&gt;      ITER     ISAVE(3)
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Nick Higham, University of Manchester</p>
<p><b>References:</b></p>
<p>N.J. Higham, &quot;FORTRAN codes for estimating the one-norm ofa real or complex matrix, with applications to condition estimation&quot;, ACM Trans. Math. Soft., vol. 14, no. 4, pp. 381-396, December 1988.</p> <h3>subroutine zlacn2 (integer n, complex*16, dimension( * ) v, complex*16, dimension( * ) x, double precision est, integer kase, integer, dimension( 3 ) isave)</h3>
<p><b>ZLACN2</b> estimates the 1-norm of a square matrix, using reverse communication for evaluating matrix-vector products.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLACN2 estimates the 1-norm of a square, complex matrix A.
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
!&gt;         where A**H is the conjugate transpose of A, and ZLACN2 must be
!&gt;         re-called with all the other parameters unchanged.
!&gt; </pre>
<p><i>EST</i></p>

<pre>!&gt;          EST is DOUBLE PRECISION
!&gt;         On entry with KASE = 1 or 2 and ISAVE(1) = 3, EST should be
!&gt;         unchanged from the previous call to ZLACN2.
!&gt;         On exit, EST is an estimate (a lower bound) for norm(A).
!&gt; </pre>
<p><i>KASE</i></p>

<pre>!&gt;          KASE is INTEGER
!&gt;         On the initial call to ZLACN2, KASE should be 0.
!&gt;         On an intermediate return, KASE will be 1 or 2, indicating
!&gt;         whether X should be overwritten by A * X  or A**H * X.
!&gt;         On the final return from ZLACN2, KASE will again be 0.
!&gt; </pre>
<p><i>ISAVE</i></p>

<pre>!&gt;          ISAVE is INTEGER array, dimension (3)
!&gt;         ISAVE is used to save variables between calls to ZLACN2
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Originally named CONEST, dated March 16, 1988.
!&gt;
!&gt;  Last modified:  April, 1999
!&gt;
!&gt;  This is a thread safe version of ZLACON, which uses the array ISAVE
!&gt;  in place of a SAVE statement, as follows:
!&gt;
!&gt;     ZLACON     ZLACN2
!&gt;      JUMP     ISAVE(1)
!&gt;      J        ISAVE(2)
!&gt;      ITER     ISAVE(3)
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Nick Higham, University of Manchester</p>
<p><b>References:</b></p>
<p>N.J. Higham, &quot;FORTRAN codes for estimating the one-norm ofa real or complex matrix, with applications to condition estimation&quot;, ACM Trans. Math. Soft., vol. 14, no. 4, pp. 381-396, December 1988.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
