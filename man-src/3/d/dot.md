---
title: "dot(3)"
name: "dot"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dot/"
description: "dot – dot: x^H x and x^T x"
---

<p>dot – dot: x^H x and x^T x</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>complex function cdotc (n, cx, incx, cy, incy) CDOTC complex function cdotu (n, cx, incx, cy, incy) CDOTU double precision function ddot (n, dx, incx, dy, incy) DDOT double precision function dsdot (n, sx, incx, sy, incy) DSDOT real function sdot (n, sx, incx, sy, incy) SDOT real function sdsdot (n, sb, sx, incx, sy, incy) SDSDOT complex *16 function zdotc (n, zx, incx, zy, incy) ZDOTC complex *16 function zdotu (n, zx, incx, zy, incy) ZDOTU</p> <h2>Function Documentation</h2> <h3>complex function cdotc (integer n, complex, dimension(*) cx, integer incx, complex, dimension(*) cy, integer incy)</h3>
<p><b>CDOTC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CDOTC forms the dot product of two complex vectors
!&gt;      CDOTC = X^H * Y
!&gt;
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
!&gt;     jack dongarra, linpack,  3/11/78.
!&gt;     modified 12/3/93, array(1) declarations changed to array(*)
!&gt; </pre> <h3>complex function cdotu (integer n, complex, dimension(*) cx, integer incx, complex, dimension(*) cy, integer incy)</h3>
<p><b>CDOTU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CDOTU forms the dot product of two complex vectors
!&gt;      CDOTU = X^T * Y
!&gt;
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
!&gt; </pre> <h3>double precision function ddot (integer n, double precision, dimension(*) dx, integer incx, double precision, dimension(*) dy, integer incy)</h3>
<p><b>DDOT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DDOT forms the dot product of two vectors.
!&gt;    uses unrolled loops for increments equal to one.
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
!&gt; </pre> <h3>double precision function dsdot (integer n, real, dimension(*) sx, integer incx, real, dimension(*) sy, integer incy)</h3>
<p><b>DSDOT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Compute the inner product of two vectors with extended
!&gt; precision accumulation and result.
!&gt;
!&gt; Returns D.P. dot product accumulated in D.P., for S.P. SX and SY
!&gt; DSDOT = sum for I = 0 to N-1 of  SX(LX+I*INCX) * SY(LY+I*INCY),
!&gt; where LX = 1 if INCX .GE. 0, else LX = 1+(1-N)*INCX, and LY is
!&gt; defined in a similar way using INCY.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>SX</i></p>

<pre>!&gt;          SX is REAL array, dimension(N)
!&gt;         single precision vector with N elements
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          storage spacing between elements of SX
!&gt; </pre>
<p><i>SY</i></p>

<pre>!&gt;          SY is REAL array, dimension(N)
!&gt;         single precision vector with N elements
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;         storage spacing between elements of SY
!&gt; </pre> <p><b>Returns</b></p>
<p>DSDOT</p>
<pre>!&gt;          DSDOT is DOUBLE PRECISION
!&gt;         DSDOT  double precision dot product (zero if N.LE.0)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; </pre> <p><b>References:</b></p> 

<pre>!&gt;
!&gt;
!&gt;  C. L. Lawson, R. J. Hanson, D. R. Kincaid and F. T.
!&gt;  Krogh, Basic linear algebra subprograms for Fortran
!&gt;  usage, Algorithm No. 539, Transactions on Mathematical
!&gt;  Software 5, 3 (September 1979), pp. 308-323.
!&gt;
!&gt;  REVISION HISTORY  (YYMMDD)
!&gt;
!&gt;  791001  DATE WRITTEN
!&gt;  890831  Modified array declarations.  (WRB)
!&gt;  890831  REVISION DATE from Version 3.2
!&gt;  891214  Prologue converted to Version 4.0 format.  (BAB)
!&gt;  920310  Corrected definition of LX in DESCRIPTION.  (WRB)
!&gt;  920501  Reformatted the REFERENCES section.  (WRB)
!&gt;  070118  Reformat to LAPACK style (JL)
!&gt; </pre> <h3>real function sdot (integer n, real, dimension(*) sx, integer incx, real, dimension(*) sy, integer incy)</h3>
<p><b>SDOT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SDOT forms the dot product of two vectors.
!&gt;    uses unrolled loops for increments equal to one.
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
!&gt; </pre> <h3>real function sdsdot (integer n, real sb, real, dimension(*) sx, integer incx, real, dimension(*) sy, integer incy)</h3>
<p><b>SDSDOT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;   Compute the inner product of two vectors with extended
!&gt;   precision accumulation.
!&gt;
!&gt;   Returns S.P. result with dot product accumulated in D.P.
!&gt;   SDSDOT = SB + sum for I = 0 to N-1 of SX(LX+I*INCX)*SY(LY+I*INCY),
!&gt;   where LX = 1 if INCX .GE. 0, else LX = 1+(1-N)*INCX, and LY is
!&gt;   defined in a similar way using INCY.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          number of elements in input vector(s)
!&gt; </pre>
<p><i>SB</i></p>

<pre>!&gt;          SB is REAL
!&gt;          single precision scalar to be added to inner product
!&gt; </pre>
<p><i>SX</i></p>

<pre>!&gt;          SX is REAL array, dimension ( 1 + ( N - 1 )*abs( INCX ) )
!&gt;          single precision vector with N elements
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          storage spacing between elements of SX
!&gt; </pre>
<p><i>SY</i></p>

<pre>!&gt;          SY is REAL array, dimension ( 1 + ( N - 1 )*abs( INCX ) )
!&gt;          single precision vector with N elements
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          storage spacing between elements of SY
!&gt; </pre> <p><b>Author</b></p>
<p>Lawson, C. L., (JPL), Hanson, R. J., (SNLA),</p>
<p>Kincaid, D. R., (U. of Texas), Krogh, F. T., (JPL)</p>

<p>Univ. of Tennessee</p>

<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;    REFERENCES
!&gt;
!&gt;    C. L. Lawson, R. J. Hanson, D. R. Kincaid and F. T.
!&gt;    Krogh, Basic linear algebra subprograms for Fortran
!&gt;    usage, Algorithm No. 539, Transactions on Mathematical
!&gt;    Software 5, 3 (September 1979), pp. 308-323.
!&gt;
!&gt;    REVISION HISTORY  (YYMMDD)
!&gt;
!&gt;    791001  DATE WRITTEN
!&gt;    890531  Changed all specific intrinsics to generic.  (WRB)
!&gt;    890831  Modified array declarations.  (WRB)
!&gt;    890831  REVISION DATE from Version 3.2
!&gt;    891214  Prologue converted to Version 4.0 format.  (BAB)
!&gt;    920310  Corrected definition of LX in DESCRIPTION.  (WRB)
!&gt;    920501  Reformatted the REFERENCES section.  (WRB)
!&gt;    070118  Reformat to LAPACK coding style
!&gt; </pre> <h3>complex*16 function zdotc (integer n, complex*16, dimension(*) zx, integer incx, complex*16, dimension(*) zy, integer incy)</h3>
<p><b>ZDOTC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZDOTC forms the dot product of two complex vectors
!&gt;      ZDOTC = X^H * Y
!&gt;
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
!&gt; </pre> <h3>complex*16 function zdotu (integer n, complex*16, dimension(*) zx, integer incx, complex*16, dimension(*) zy, integer incy)</h3>
<p><b>ZDOTU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZDOTU forms the dot product of two complex vectors
!&gt;      ZDOTU = X^T * Y
!&gt;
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
