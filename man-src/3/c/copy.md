---
title: "copy(3)"
name: "copy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-copy/"
description: "copy – copy: y = x"
---

<p>copy – copy: y = x</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ccopy (n, cx, incx, cy, incy) CCOPY subroutine dcopy (n, dx, incx, dy, incy) DCOPY subroutine scopy (n, sx, incx, sy, incy) SCOPY subroutine zcopy (n, zx, incx, zy, incy) ZCOPY</p> <h2>Function Documentation</h2> <h3>subroutine ccopy (integer n, complex, dimension(*) cx, integer incx, complex, dimension(*) cy, integer incy)</h3>
<p><b>CCOPY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CCOPY copies a vector x to a vector y.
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
!&gt; </pre> <h3>subroutine dcopy (integer n, double precision, dimension(*) dx, integer incx, double precision, dimension(*) dy, integer incy)</h3>
<p><b>DCOPY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DCOPY copies a vector, x, to a vector, y.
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
!&gt; </pre> <h3>subroutine scopy (integer n, real, dimension(*) sx, integer incx, real, dimension(*) sy, integer incy)</h3>
<p><b>SCOPY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SCOPY copies a vector, x, to a vector, y.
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
!&gt; </pre> <h3>subroutine zcopy (integer n, complex*16, dimension(*) zx, integer incx, complex*16, dimension(*) zy, integer incy)</h3>
<p><b>ZCOPY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZCOPY copies a vector, x, to a vector, y.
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
!&gt;     jack dongarra, linpack, 4/11/78.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
