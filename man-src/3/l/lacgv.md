---
title: "lacgv(3)"
name: "lacgv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lacgv/"
description: "lacgv – lacgv: conjugate vector"
---

<p>lacgv – lacgv: conjugate vector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clacgv (n, x, incx) CLACGV conjugates a complex vector. subroutine zlacgv (n, x, incx) ZLACGV conjugates a complex vector.</p> <h2>Function Documentation</h2> <h3>subroutine clacgv (integer n, complex, dimension( * ) x, integer incx)</h3>
<p><b>CLACGV</b> conjugates a complex vector.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLACGV conjugates a complex vector of length N.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The length of the vector X.  N &gt;= 0.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension
!&gt;                         (1+(N-1)*abs(INCX))
!&gt;          On entry, the vector of length N to be conjugated.
!&gt;          On exit, X is overwritten with conjg(X).
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The spacing between successive elements of X.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlacgv (integer n, complex*16, dimension( * ) x, integer incx)</h3>
<p><b>ZLACGV</b> conjugates a complex vector.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLACGV conjugates a complex vector of length N.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The length of the vector X.  N &gt;= 0.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension
!&gt;                         (1+(N-1)*abs(INCX))
!&gt;          On entry, the vector of length N to be conjugated.
!&gt;          On exit, X is overwritten with conjg(X).
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The spacing between successive elements of X.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
