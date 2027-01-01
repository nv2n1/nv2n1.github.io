---
title: "iamax(3)"
name: "iamax"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iamax/"
description: "iamax – iamax: argmax_i | real( x_i ) | + | imag( x_i ) |"
---

<p>iamax – iamax: argmax_i | real( x_i ) | + | imag( x_i ) |</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function icamax (n, cx, incx) ICAMAX integer function idamax (n, dx, incx) IDAMAX integer function isamax (n, sx, incx) ISAMAX integer function izamax (n, zx, incx) IZAMAX</p> <h2>Function Documentation</h2> <h3>integer function icamax (integer n, complex, dimension(*) cx, integer incx)</h3>
<p><b>ICAMAX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ICAMAX finds the index of the first element having maximum |Re(.)| + |Im(.)|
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
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 3/93 to return if incx .le. 0.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>integer function idamax (integer n, double precision, dimension(*) dx, integer incx)</h3>
<p><b>IDAMAX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    IDAMAX finds the index of the first element having maximum absolute value.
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
!&gt; </pre> <h3>integer function isamax (integer n, real, dimension(*) sx, integer incx)</h3>
<p><b>ISAMAX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ISAMAX finds the index of the first element having maximum absolute value.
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
!&gt; </pre> <h3>integer function izamax (integer n, complex*16, dimension(*) zx, integer incx)</h3>
<p><b>IZAMAX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    IZAMAX finds the index of the first element having maximum |Re(.)| + |Im(.)|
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
!&gt;     jack dongarra, 1/15/85.
!&gt;     modified 3/93 to return if incx .le. 0.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
