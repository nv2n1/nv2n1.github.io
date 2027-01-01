---
title: "scal(3)"
name: "scal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scal/"
description: "scal – scal: x = alpha x"
---

<p>scal – scal: x = alpha x</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cscal (n, ca, cx, incx) CSCAL subroutine csscal (n, sa, cx, incx) CSSCAL subroutine dscal (n, da, dx, incx) DSCAL subroutine sscal (n, sa, sx, incx) SSCAL subroutine zdscal (n, da, zx, incx) ZDSCAL subroutine zscal (n, za, zx, incx) ZSCAL</p> <h2>Function Documentation</h2> <h3>subroutine cscal (integer n, complex ca, complex, dimension(*) cx, integer incx)</h3>
<p><b>CSCAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CSCAL scales a vector by a constant.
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
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack,  3/11/78.
!&gt;     modified 3/93 to return if incx .le. 0.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>subroutine csscal (integer n, real sa, complex, dimension(*) cx, integer incx)</h3>
<p><b>CSSCAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CSSCAL scales a complex vector by a real constant.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>SA</i></p>

<pre>!&gt;          SA is REAL
!&gt;           On entry, SA specifies the scalar alpha.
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
!&gt; </pre> <h3>subroutine dscal (integer n, double precision da, double precision, dimension(*) dx, integer incx)</h3>
<p><b>DSCAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DSCAL scales a vector by a constant.
!&gt;    uses unrolled loops for increment equal to 1.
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
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 3/93 to return if incx .le. 0.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>subroutine sscal (integer n, real sa, real, dimension(*) sx, integer incx)</h3>
<p><b>SSCAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SSCAL scales a vector by a constant.
!&gt;    uses unrolled loops for increment equal to 1.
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
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 3/93 to return if incx .le. 0.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>subroutine zdscal (integer n, double precision da, complex*16, dimension(*) zx, integer incx)</h3>
<p><b>ZDSCAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZDSCAL scales a vector by a constant.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>DA</i></p>

<pre>!&gt;          DA is DOUBLE PRECISION
!&gt;           On entry, DA specifies the scalar alpha.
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
!&gt; </pre> <h3>subroutine zscal (integer n, complex*16 za, complex*16, dimension(*) zx, integer incx)</h3>
<p><b>ZSCAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZSCAL scales a vector by a constant.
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
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, 3/11/78.
!&gt;     modified 3/93 to return if incx .le. 0.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
