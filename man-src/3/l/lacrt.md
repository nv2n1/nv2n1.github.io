---
title: "lacrt(3)"
name: "lacrt"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lacrt/"
description: "lacrt – lacrt: apply plane rotation (unused?)"
---

<p>lacrt – lacrt: apply plane rotation (unused?)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clacrt (n, cx, incx, cy, incy, c, s) CLACRT performs a linear transformation of a pair of complex vectors. subroutine zlacrt (n, cx, incx, cy, incy, c, s) ZLACRT performs a linear transformation of a pair of complex vectors.</p> <h2>Function Documentation</h2> <h3>subroutine clacrt (integer n, complex, dimension( * ) cx, integer incx, complex, dimension( * ) cy, integer incy, complex c, complex s)</h3>
<p><b>CLACRT</b> performs a linear transformation of a pair of complex vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLACRT performs the operation
!&gt;
!&gt;    (  c  s )( x )  ==&gt; ( x )
!&gt;    ( -s  c )( y )      ( y )
!&gt;
!&gt; where c and s are complex and the vectors x and y are complex.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements in the vectors CX and CY.
!&gt; </pre>
<p><i>CX</i></p>

<pre>!&gt;          CX is COMPLEX array, dimension (N)
!&gt;          On input, the vector x.
!&gt;          On output, CX is overwritten with c*x + s*y.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of CX.  INCX &lt;&gt; 0.
!&gt; </pre>
<p><i>CY</i></p>

<pre>!&gt;          CY is COMPLEX array, dimension (N)
!&gt;          On input, the vector y.
!&gt;          On output, CY is overwritten with -s*x + c*y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between successive values of CY.  INCY &lt;&gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX
!&gt;          C and S define the matrix
!&gt;             [  C   S  ].
!&gt;             [ -S   C  ]
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlacrt (integer n, complex*16, dimension( * ) cx, integer incx, complex*16, dimension( * ) cy, integer incy, complex*16 c, complex*16 s)</h3>
<p><b>ZLACRT</b> performs a linear transformation of a pair of complex vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLACRT performs the operation
!&gt;
!&gt;    (  c  s )( x )  ==&gt; ( x )
!&gt;    ( -s  c )( y )      ( y )
!&gt;
!&gt; where c and s are complex and the vectors x and y are complex.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements in the vectors CX and CY.
!&gt; </pre>
<p><i>CX</i></p>

<pre>!&gt;          CX is COMPLEX*16 array, dimension (N)
!&gt;          On input, the vector x.
!&gt;          On output, CX is overwritten with c*x + s*y.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of CX.  INCX &lt;&gt; 0.
!&gt; </pre>
<p><i>CY</i></p>

<pre>!&gt;          CY is COMPLEX*16 array, dimension (N)
!&gt;          On input, the vector y.
!&gt;          On output, CY is overwritten with -s*x + c*y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between successive values of CY.  INCY &lt;&gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX*16
!&gt;          C and S define the matrix
!&gt;             [  C   S  ].
!&gt;             [ -S   C  ]
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
