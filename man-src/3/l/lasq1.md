---
title: "lasq1(3)"
name: "lasq1"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasq1/"
description: "lasq1 – lasq1: dqds step"
---

<p>lasq1 – lasq1: dqds step</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasq1 (n, d, e, work, info) DLASQ1 computes the singular values of a real square bidiagonal matrix. Used by sbdsqr. subroutine slasq1 (n, d, e, work, info) SLASQ1 computes the singular values of a real square bidiagonal matrix. Used by sbdsqr.</p> <h2>Function Documentation</h2> <h3>subroutine dlasq1 (integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) work, integer info)</h3>
<p><b>DLASQ1</b> computes the singular values of a real square bidiagonal matrix. Used by sbdsqr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASQ1 computes the singular values of a real N-by-N bidiagonal
!&gt; matrix with diagonal D and off-diagonal E. The singular values
!&gt; are computed to high relative accuracy, in the absence of
!&gt; denormalization, underflow and overflow. The algorithm was first
!&gt; presented in
!&gt;
!&gt;  by K. V.
!&gt; Fernando and B. N. Parlett, Numer. Math., Vol-67, No. 2, pp. 191-230,
!&gt; 1994,
!&gt;
!&gt; and the present implementation is described in , LAPACK Working Note.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;        The number of rows and columns in the matrix. N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;        On entry, D contains the diagonal elements of the
!&gt;        bidiagonal matrix whose SVD is desired. On normal exit,
!&gt;        D contains the singular values in decreasing order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;        On entry, elements E(1:N-1) contain the off-diagonal elements
!&gt;        of the bidiagonal matrix whose SVD is desired.
!&gt;        On exit, E is overwritten.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (4*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;        = 0: successful exit
!&gt;        &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;        &gt; 0: the algorithm failed
!&gt;             = 1, a split was marked by a positive value in E
!&gt;             = 2, current block of Z not diagonalized after 100*N
!&gt;                  iterations (in inner while loop)  On exit D and E
!&gt;                  represent a matrix with the same singular values
!&gt;                  which the calling subroutine could use to finish the
!&gt;                  computation, or even feed back into DLASQ1
!&gt;             = 3, termination criterion of outer while loop not met
!&gt;                  (program created more than N unreduced blocks)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slasq1 (integer n, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) work, integer info)</h3>
<p><b>SLASQ1</b> computes the singular values of a real square bidiagonal matrix. Used by sbdsqr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASQ1 computes the singular values of a real N-by-N bidiagonal
!&gt; matrix with diagonal D and off-diagonal E. The singular values
!&gt; are computed to high relative accuracy, in the absence of
!&gt; denormalization, underflow and overflow. The algorithm was first
!&gt; presented in
!&gt;
!&gt;  by K. V.
!&gt; Fernando and B. N. Parlett, Numer. Math., Vol-67, No. 2, pp. 191-230,
!&gt; 1994,
!&gt;
!&gt; and the present implementation is described in , LAPACK Working Note.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;        The number of rows and columns in the matrix. N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;        On entry, D contains the diagonal elements of the
!&gt;        bidiagonal matrix whose SVD is desired. On normal exit,
!&gt;        D contains the singular values in decreasing order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;        On entry, elements E(1:N-1) contain the off-diagonal elements
!&gt;        of the bidiagonal matrix whose SVD is desired.
!&gt;        On exit, E is overwritten.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (4*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;        = 0: successful exit
!&gt;        &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;        &gt; 0: the algorithm failed
!&gt;             = 1, a split was marked by a positive value in E
!&gt;             = 2, current block of Z not diagonalized after 100*N
!&gt;                  iterations (in inner while loop)  On exit D and E
!&gt;                  represent a matrix with the same singular values
!&gt;                  which the calling subroutine could use to finish the
!&gt;                  computation, or even feed back into SLASQ1
!&gt;             = 3, termination criterion of outer while loop not met
!&gt;                  (program created more than N unreduced blocks)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
