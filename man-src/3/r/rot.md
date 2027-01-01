---
title: "rot(3)"
name: "rot"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rot/"
description: "rot – rot: apply plane rotation ([cz]rot in LAPACK)"
---

<p>rot – rot: apply plane rotation ([cz]rot in LAPACK)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine csrot (n, cx, incx, cy, incy, c, s) CSROT subroutine drot (n, dx, incx, dy, incy, c, s) DROT subroutine srot (n, sx, incx, sy, incy, c, s) SROT subroutine zdrot (n, zx, incx, zy, incy, c, s) ZDROT subroutine crot (n, cx, incx, cy, incy, c, s) CROT applies a plane rotation with real cosine and complex sine to a pair of complex vectors. subroutine zrot (n, cx, incx, cy, incy, c, s) ZROT applies a plane rotation with real cosine and complex sine to a pair of complex vectors.</p> <h2>Function Documentation</h2> <h3>subroutine crot (integer n, complex, dimension( * ) cx, integer incx, complex, dimension( * ) cy, integer incy, real c, complex s)</h3>
<p><b>CROT</b> applies a plane rotation with real cosine and complex sine to a pair of complex vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CROT applies a plane rotation, where the cos (C) is real and the
!&gt; sin (S) is complex, and the vectors CX and CY are complex.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements in the vectors CX and CY.
!&gt; </pre>
<p><i>CX</i></p>

<pre>!&gt;          CX is COMPLEX array, dimension (N)
!&gt;          On input, the vector X.
!&gt;          On output, CX is overwritten with C*X + S*Y.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of CX.  INCX &lt;&gt; 0.
!&gt; </pre>
<p><i>CY</i></p>

<pre>!&gt;          CY is COMPLEX array, dimension (N)
!&gt;          On input, the vector Y.
!&gt;          On output, CY is overwritten with -CONJG(S)*X + C*Y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between successive values of CY.  INCX &lt;&gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX
!&gt;          C and S define a rotation
!&gt;             [  C          S  ]
!&gt;             [ -conjg(S)   C  ]
!&gt;          where C*C + S*CONJG(S) = 1.0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine csrot (integer n, complex, dimension( * ) cx, integer incx, complex, dimension( * ) cy, integer incy, real c, real s)</h3>
<p><b>CSROT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSROT applies a plane rotation, where the cos and sin (c and s) are real
!&gt; and the vectors cx and cy are complex.
!&gt; jack dongarra, linpack, 3/11/78.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the vectors cx and cy.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>CX</i></p>

<pre>!&gt;          CX is COMPLEX array, dimension at least
!&gt;           ( 1 + ( N - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array CX must contain the n
!&gt;           element vector cx. On exit, CX is overwritten by the updated
!&gt;           vector cx.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           CX. INCX must not be zero.
!&gt; </pre>
<p><i>CY</i></p>

<pre>!&gt;          CY is COMPLEX array, dimension at least
!&gt;           ( 1 + ( N - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array CY must contain the n
!&gt;           element vector cy. On exit, CY is overwritten by the updated
!&gt;           vector cy.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           CY. INCY must not be zero.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt;           On entry, C specifies the cosine, cos.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL
!&gt;           On entry, S specifies the sine, sin.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine drot (integer n, double precision, dimension(*) dx, integer incx, double precision, dimension(*) dy, integer incy, double precision c, double precision s)</h3>
<p><b>DROT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DROT applies a plane rotation.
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
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>subroutine srot (integer n, real, dimension(*) sx, integer incx, real, dimension(*) sy, integer incy, real c, real s)</h3>
<p><b>SROT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    applies a plane rotation.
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
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     jack dongarra, linpack, 3/11/78.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>subroutine zdrot (integer n, complex*16, dimension( * ) zx, integer incx, complex*16, dimension( * ) zy, integer incy, double precision c, double precision s)</h3>
<p><b>ZDROT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Applies a plane rotation, where the cos and sin (c and s) are real
!&gt; and the vectors cx and cy are complex.
!&gt; jack dongarra, linpack, 3/11/78.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the vectors cx and cy.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ZX</i></p>

<pre>!&gt;          ZX is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( N - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array ZX must contain the n
!&gt;           element vector cx. On exit, ZX is overwritten by the updated
!&gt;           vector cx.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           ZX. INCX must not be zero.
!&gt; </pre>
<p><i>ZY</i></p>

<pre>!&gt;          ZY is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( N - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array ZY must contain the n
!&gt;           element vector cy. On exit, ZY is overwritten by the updated
!&gt;           vector cy.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           ZY. INCY must not be zero.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt;           On entry, C specifies the cosine, cos.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION
!&gt;           On entry, S specifies the sine, sin.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zrot (integer n, complex*16, dimension( * ) cx, integer incx, complex*16, dimension( * ) cy, integer incy, double precision c, complex*16 s)</h3>
<p><b>ZROT</b> applies a plane rotation with real cosine and complex sine to a pair of complex vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZROT applies a plane rotation, where the cos (C) is real and the
!&gt; sin (S) is complex, and the vectors CX and CY are complex.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements in the vectors CX and CY.
!&gt; </pre>
<p><i>CX</i></p>

<pre>!&gt;          CX is COMPLEX*16 array, dimension (N)
!&gt;          On input, the vector X.
!&gt;          On output, CX is overwritten with C*X + S*Y.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of CX.  INCX &lt;&gt; 0.
!&gt; </pre>
<p><i>CY</i></p>

<pre>!&gt;          CY is COMPLEX*16 array, dimension (N)
!&gt;          On input, the vector Y.
!&gt;          On output, CY is overwritten with -CONJG(S)*X + C*Y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between successive values of CY.  INCX &lt;&gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX*16
!&gt;          C and S define a rotation
!&gt;             [  C          S  ]
!&gt;             [ -conjg(S)   C  ]
!&gt;          where C*C + S*CONJG(S) = 1.0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
