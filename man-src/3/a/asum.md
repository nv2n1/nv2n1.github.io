---
title: "asum(3)"
name: "asum"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asum/"
description: "asum – asum: sum | real( x_i ) | + | imag( x_i ) |"
---

<p>asum – asum: sum | real( x_i ) | + | imag( x_i ) |</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>double precision function dasum (n, dx, incx) DASUM double precision function dzasum (n, zx, incx) DZASUM real function sasum (n, sx, incx) SASUM real function scasum (n, cx, incx) SCASUM</p> <h2>Function Documentation</h2> <h3>double precision function dasum (integer n, double precision, dimension(*) dx, integer incx)</h3>
<p><b>DASUM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DASUM takes the sum of the absolute values.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>DX</i></p>

<pre>!&gt;          DX is DOUBLE PRECISION array, dimension ( 1 + ( N - 1 )*abs( INCX ) )
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;         storage spacing between elements of DX
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 3/93 to return if incx .le. 0.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>double precision function dzasum (integer n, complex*16, dimension(*) zx, integer incx)</h3>
<p><b>DZASUM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DZASUM takes the sum of the (|Re(.)| + |Im(.)|)'s of a complex vector and
!&gt;    returns a double precision result.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>ZX</i></p>

<pre>!&gt;          ZX is COMPLEX*16 array, dimension ( 1 + ( N - 1 )*abs( INCX ) )
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;         storage spacing between elements of ZX
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, 3/11/78.
!&gt;     modified 3/93 to return if incx .le. 0.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>real function sasum (integer n, real, dimension(*) sx, integer incx)</h3>
<p><b>SASUM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SASUM takes the sum of the absolute values.
!&gt;    uses unrolled loops for increment equal to one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>SX</i></p>

<pre>!&gt;          SX is REAL array, dimension ( 1 + ( N - 1 )*abs( INCX ) )
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;         storage spacing between elements of SX
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 3/93 to return if incx .le. 0.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>real function scasum (integer n, complex, dimension(*) cx, integer incx)</h3>
<p><b>SCASUM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SCASUM takes the sum of the (|Re(.)| + |Im(.)|)'s of a complex vector and
!&gt;    returns a single precision result.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>CX</i></p>

<pre>!&gt;          CX is COMPLEX array, dimension ( 1 + ( N - 1 )*abs( INCX ) )
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;         storage spacing between elements of SX
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 3/93 to return if incx .le. 0.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
