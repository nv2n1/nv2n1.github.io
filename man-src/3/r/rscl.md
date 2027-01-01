---
title: "rscl(3)"
name: "rscl"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rscl/"
description: "rscl – rscl: scale vector by reciprocal"
---

<p>rscl – rscl: scale vector by reciprocal</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine csrscl (n, sa, sx, incx) CSRSCL multiplies a vector by the reciprocal of a real scalar. subroutine drscl (n, sa, sx, incx) DRSCL multiplies a vector by the reciprocal of a real scalar. subroutine srscl (n, sa, sx, incx) SRSCL multiplies a vector by the reciprocal of a real scalar. subroutine zdrscl (n, sa, sx, incx) ZDRSCL multiplies a vector by the reciprocal of a real scalar.</p> <h2>Function Documentation</h2> <h3>subroutine csrscl (integer n, real sa, complex, dimension( * ) sx, integer incx)</h3>
<p><b>CSRSCL</b> multiplies a vector by the reciprocal of a real scalar.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSRSCL multiplies an n-element complex vector x by the real scalar
!&gt; 1/a.  This is done without overflow or underflow as long as
!&gt; the final result x/a does not overflow or underflow.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of components of the vector x.
!&gt; </pre>
<p><i>SA</i></p>

<pre>!&gt;          SA is REAL
!&gt;          The scalar a which is used to divide each component of x.
!&gt;          SA must be &gt;= 0, or the subroutine will divide by zero.
!&gt; </pre>
<p><i>SX</i></p>

<pre>!&gt;          SX is COMPLEX array, dimension
!&gt;                         (1+(N-1)*abs(INCX))
!&gt;          The n-element vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of the vector SX.
!&gt;          &gt; 0:  SX(1) = X(1) and SX(1+(i-1)*INCX) = x(i),     1&lt; i&lt;= n
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine drscl (integer n, double precision sa, double precision, dimension( * ) sx, integer incx)</h3>
<p><b>DRSCL</b> multiplies a vector by the reciprocal of a real scalar.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DRSCL multiplies an n-element real vector x by the real scalar 1/a.
!&gt; This is done without overflow or underflow as long as
!&gt; the final result x/a does not overflow or underflow.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of components of the vector x.
!&gt; </pre>
<p><i>SA</i></p>

<pre>!&gt;          SA is DOUBLE PRECISION
!&gt;          The scalar a which is used to divide each component of x.
!&gt;          SA must be &gt;= 0, or the subroutine will divide by zero.
!&gt; </pre>
<p><i>SX</i></p>

<pre>!&gt;          SX is DOUBLE PRECISION array, dimension
!&gt;                         (1+(N-1)*abs(INCX))
!&gt;          The n-element vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of the vector SX.
!&gt;          &gt; 0:  SX(1) = X(1) and SX(1+(i-1)*INCX) = x(i),     1&lt; i&lt;= n
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine srscl (integer n, real sa, real, dimension( * ) sx, integer incx)</h3>
<p><b>SRSCL</b> multiplies a vector by the reciprocal of a real scalar.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SRSCL multiplies an n-element real vector x by the real scalar 1/a.
!&gt; This is done without overflow or underflow as long as
!&gt; the final result x/a does not overflow or underflow.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of components of the vector x.
!&gt; </pre>
<p><i>SA</i></p>

<pre>!&gt;          SA is REAL
!&gt;          The scalar a which is used to divide each component of x.
!&gt;          SA must be &gt;= 0, or the subroutine will divide by zero.
!&gt; </pre>
<p><i>SX</i></p>

<pre>!&gt;          SX is REAL array, dimension
!&gt;                         (1+(N-1)*abs(INCX))
!&gt;          The n-element vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of the vector SX.
!&gt;          &gt; 0:  SX(1) = X(1) and SX(1+(i-1)*INCX) = x(i),     1&lt; i&lt;= n
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zdrscl (integer n, double precision sa, complex*16, dimension( * ) sx, integer incx)</h3>
<p><b>ZDRSCL</b> multiplies a vector by the reciprocal of a real scalar.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZDRSCL multiplies an n-element complex vector x by the real scalar
!&gt; 1/a.  This is done without overflow or underflow as long as
!&gt; the final result x/a does not overflow or underflow.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of components of the vector x.
!&gt; </pre>
<p><i>SA</i></p>

<pre>!&gt;          SA is DOUBLE PRECISION
!&gt;          The scalar a which is used to divide each component of x.
!&gt;          SA must be &gt;= 0, or the subroutine will divide by zero.
!&gt; </pre>
<p><i>SX</i></p>

<pre>!&gt;          SX is COMPLEX*16 array, dimension
!&gt;                         (1+(N-1)*abs(INCX))
!&gt;          The n-element vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of the vector SX.
!&gt;          &gt; 0:  SX(1) = X(1) and SX(1+(i-1)*INCX) = x(i),     1&lt; i&lt;= n
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
