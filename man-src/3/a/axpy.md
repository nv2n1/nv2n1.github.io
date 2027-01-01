---
title: "axpy(3)"
name: "axpy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-axpy/"
description: "axpy – axpy: y = ax + y"
---

<p>axpy – axpy: y = ax + y</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine caxpy (n, ca, cx, incx, cy, incy) CAXPY subroutine daxpy (n, da, dx, incx, dy, incy) DAXPY subroutine saxpy (n, sa, sx, incx, sy, incy) SAXPY subroutine zaxpy (n, za, zx, incx, zy, incy) ZAXPY</p> <h2>Function Documentation</h2> <h3>subroutine caxpy (integer n, complex ca, complex, dimension(*) cx, integer incx, complex, dimension(*) cy, integer incy)</h3>
<p><b>CAXPY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CAXPY constant times a vector plus a vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>CA</i></p>

<pre>!&gt;          CA is COMPLEX
!&gt;           On entry, CA specifies the scalar alpha.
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
!&gt; </pre> <h3>subroutine daxpy (integer n, double precision da, double precision, dimension(*) dx, integer incx, double precision, dimension(*) dy, integer incy)</h3>
<p><b>DAXPY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DAXPY constant times a vector plus a vector.
!&gt;    uses unrolled loops for increments equal to one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>DA</i></p>

<pre>!&gt;          DA is DOUBLE PRECISION
!&gt;           On entry, DA specifies the scalar alpha.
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
!&gt; </pre> <h3>subroutine saxpy (integer n, real sa, real, dimension(*) sx, integer incx, real, dimension(*) sy, integer incy)</h3>
<p><b>SAXPY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SAXPY constant times a vector plus a vector.
!&gt;    uses unrolled loops for increments equal to one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>SA</i></p>

<pre>!&gt;          SA is REAL
!&gt;           On entry, SA specifies the scalar alpha.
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
!&gt; </pre> <h3>subroutine zaxpy (integer n, complex*16 za, complex*16, dimension(*) zx, integer incx, complex*16, dimension(*) zy, integer incy)</h3>
<p><b>ZAXPY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZAXPY constant times a vector plus a vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>ZA</i></p>

<pre>!&gt;          ZA is COMPLEX*16
!&gt;           On entry, ZA specifies the scalar alpha.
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
