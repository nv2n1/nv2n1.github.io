---
title: "swap(3)"
name: "swap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swap/"
description: "swap – swap: x <=> y"
---

<p>swap – swap: x &lt;=&gt; y</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cswap (n, cx, incx, cy, incy) CSWAP subroutine dswap (n, dx, incx, dy, incy) DSWAP subroutine sswap (n, sx, incx, sy, incy) SSWAP subroutine zswap (n, zx, incx, zy, incy) ZSWAP</p> <h2>Function Documentation</h2> <h3>subroutine cswap (integer n, complex, dimension(*) cx, integer incx, complex, dimension(*) cy, integer incy)</h3>
<p><b>CSWAP</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;   CSWAP interchanges two vectors.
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
!&gt;         storage spacing between elements of CX
!&gt; </pre>
<p><i>CY</i></p>

<pre>!&gt;          CY is COMPLEX array, dimension ( 1 + ( N - 1 )*abs( INCY ) )
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;         storage spacing between elements of CY
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>subroutine dswap (integer n, double precision, dimension(*) dx, integer incx, double precision, dimension(*) dy, integer incy)</h3>
<p><b>DSWAP</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DSWAP interchanges two vectors.
!&gt;    uses unrolled loops for increments equal to 1.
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
!&gt; </pre>
<p><i>DY</i></p>

<pre>!&gt;          DY is DOUBLE PRECISION array, dimension ( 1 + ( N - 1 )*abs( INCY ) )
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;         storage spacing between elements of DY
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>subroutine sswap (integer n, real, dimension(*) sx, integer incx, real, dimension(*) sy, integer incy)</h3>
<p><b>SSWAP</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SSWAP interchanges two vectors.
!&gt;    uses unrolled loops for increments equal to 1.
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
!&gt; </pre>
<p><i>SY</i></p>

<pre>!&gt;          SY is REAL array, dimension ( 1 + ( N - 1 )*abs( INCY ) )
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;         storage spacing between elements of SY
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>subroutine zswap (integer n, complex*16, dimension(*) zx, integer incx, complex*16, dimension(*) zy, integer incy)</h3>
<p><b>ZSWAP</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZSWAP interchanges two vectors.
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
!&gt; </pre>
<p><i>ZY</i></p>

<pre>!&gt;          ZY is COMPLEX*16 array, dimension ( 1 + ( N - 1 )*abs( INCY ) )
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;         storage spacing between elements of ZY
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, 3/11/78.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
