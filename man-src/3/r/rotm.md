---
title: "rotm(3)"
name: "rotm"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rotm/"
description: "rotm – rotm: apply modified (fast) plane rotation"
---

<p>rotm – rotm: apply modified (fast) plane rotation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine drotm (n, dx, incx, dy, incy, dparam) DROTM subroutine srotm (n, sx, incx, sy, incy, sparam) SROTM</p> <h2>Function Documentation</h2> <h3>subroutine drotm (integer n, double precision, dimension(*) dx, integer incx, double precision, dimension(*) dy, integer incy, double precision, dimension(5) dparam)</h3>
<p><b>DROTM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    APPLY THE MODIFIED GIVENS TRANSFORMATION, H, TO THE 2 BY N MATRIX
!&gt;
!&gt;    (DX**T) , WHERE **T INDICATES TRANSPOSE. THE ELEMENTS OF DX ARE IN
!&gt;    (DY**T)
!&gt;
!&gt;    DX(LX+I*INCX), I = 0 TO N-1, WHERE LX = 1 IF INCX .GE. 0, ELSE
!&gt;    LX = (-INCX)*N, AND SIMILARLY FOR SY USING LY AND INCY.
!&gt;    WITH DPARAM(1)=DFLAG, H HAS ONE OF THE FOLLOWING FORMS..
!&gt;
!&gt;    DFLAG=-1.D0     DFLAG=0.D0        DFLAG=1.D0     DFLAG=-2.D0
!&gt;
!&gt;      (DH11  DH12)    (1.D0  DH12)    (DH11  1.D0)    (1.D0  0.D0)
!&gt;    H=(          )    (          )    (          )    (          )
!&gt;      (DH21  DH22),   (DH21  1.D0),   (-1.D0 DH22),   (0.D0  1.D0).
!&gt;    SEE DROTMG FOR A DESCRIPTION OF DATA STORAGE IN DPARAM.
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
<p><i>DPARAM</i></p>

<pre>!&gt;          DPARAM is DOUBLE PRECISION array, dimension (5)
!&gt;     DPARAM(1)=DFLAG
!&gt;     DPARAM(2)=DH11
!&gt;     DPARAM(3)=DH21
!&gt;     DPARAM(4)=DH12
!&gt;     DPARAM(5)=DH22
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine srotm (integer n, real, dimension(*) sx, integer incx, real, dimension(*) sy, integer incy, real, dimension(5) sparam)</h3>
<p><b>SROTM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    APPLY THE MODIFIED GIVENS TRANSFORMATION, H, TO THE 2 BY N MATRIX
!&gt;
!&gt;    (SX**T) , WHERE **T INDICATES TRANSPOSE. THE ELEMENTS OF SX ARE IN
!&gt;    (SX**T)
!&gt;
!&gt;    SX(LX+I*INCX), I = 0 TO N-1, WHERE LX = 1 IF INCX .GE. 0, ELSE
!&gt;    LX = (-INCX)*N, AND SIMILARLY FOR SY USING USING LY AND INCY.
!&gt;    WITH SPARAM(1)=SFLAG, H HAS ONE OF THE FOLLOWING FORMS..
!&gt;
!&gt;    SFLAG=-1.E0     SFLAG=0.E0        SFLAG=1.E0     SFLAG=-2.E0
!&gt;
!&gt;      (SH11  SH12)    (1.E0  SH12)    (SH11  1.E0)    (1.E0  0.E0)
!&gt;    H=(          )    (          )    (          )    (          )
!&gt;      (SH21  SH22),   (SH21  1.E0),   (-1.E0 SH22),   (0.E0  1.E0).
!&gt;    SEE  SROTMG FOR A DESCRIPTION OF DATA STORAGE IN SPARAM.
!&gt;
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
<p><i>SPARAM</i></p>

<pre>!&gt;          SPARAM is REAL array, dimension (5)
!&gt;     SPARAM(1)=SFLAG
!&gt;     SPARAM(2)=SH11
!&gt;     SPARAM(3)=SH21
!&gt;     SPARAM(4)=SH12
!&gt;     SPARAM(5)=SH22
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
