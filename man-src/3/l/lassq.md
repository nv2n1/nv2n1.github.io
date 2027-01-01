---
title: "lassq(3)"
name: "lassq"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lassq/"
description: "lassq – lassq: sum-of-squares, avoiding over/underflow"
---

<p>lassq – lassq: sum-of-squares, avoiding over/underflow</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine classq (n, x, incx, scale, sumsq) CLASSQ updates a sum of squares represented in scaled form. subroutine dlassq (n, x, incx, scale, sumsq) DLASSQ updates a sum of squares represented in scaled form. subroutine slassq (n, x, incx, scale, sumsq) SLASSQ updates a sum of squares represented in scaled form. subroutine zlassq (n, x, incx, scale, sumsq) ZLASSQ updates a sum of squares represented in scaled form.</p> <h2>Function Documentation</h2> <h3>subroutine classq (integer n, complex(wp), dimension(*) x, integer incx, real(wp) scale, real(wp) sumsq)</h3>
<p><b>CLASSQ</b> updates a sum of squares represented in scaled form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLASSQ returns the values scale_out and sumsq_out such that
!&gt;
!&gt;    (scale_out**2)*sumsq_out = x( 1 )**2 +...+ x( n )**2 + (scale**2)*sumsq,
!&gt;
!&gt; where x( i ) = X( 1 + ( i - 1 )*INCX ). The value of sumsq is
!&gt; assumed to be non-negative.
!&gt;
!&gt; scale and sumsq must be supplied in SCALE and SUMSQ and
!&gt; scale_out and sumsq_out are overwritten on SCALE and SUMSQ respectively.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements to be used from the vector x.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (1+(N-1)*abs(INCX))
!&gt;          The vector for which a scaled sum of squares is computed.
!&gt;             x( i ) = X( 1 + ( i - 1 )*INCX ), 1 &lt;= i &lt;= n.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of the vector x.
!&gt;          If INCX &gt; 0, X(1+(i-1)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX &lt; 0, X(1-(n-i)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX = 0, x isn't a vector so there is no need to call
!&gt;          this subroutine. If you call it anyway, it will count x(1)
!&gt;          in the vector norm N times.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          On entry, the value scale in the equation above.
!&gt;          On exit, SCALE is overwritten by scale_out, the scaling factor
!&gt;          for the sum of squares.
!&gt; </pre>
<p><i>SUMSQ</i></p>

<pre>!&gt;          SUMSQ is REAL
!&gt;          On entry, the value sumsq in the equation above.
!&gt;          On exit, SUMSQ is overwritten by sumsq_out, the basic sum of
!&gt;          squares from which scale_out has been factored out.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA Nick Papior, Technical University of Denmark, DK</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt;  Blue, James L. (1978)
!&gt;  A Portable Fortran Program to Find the Euclidean Norm of a Vector
!&gt;  ACM Trans Math Softw 4:15--23
!&gt;  https://doi.org/10.1145/355769.355771
!&gt;
!&gt; </pre> <h3>subroutine dlassq (integer n, real(wp), dimension(*) x, integer incx, real(wp) scale, real(wp) sumsq)</h3>
<p><b>DLASSQ</b> updates a sum of squares represented in scaled form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASSQ returns the values scale_out and sumsq_out such that
!&gt;
!&gt;    (scale_out**2)*sumsq_out = x( 1 )**2 +...+ x( n )**2 + (scale**2)*sumsq,
!&gt;
!&gt; where x( i ) = X( 1 + ( i - 1 )*INCX ). The value of sumsq is
!&gt; assumed to be non-negative.
!&gt;
!&gt; scale and sumsq must be supplied in SCALE and SUMSQ and
!&gt; scale_out and sumsq_out are overwritten on SCALE and SUMSQ respectively.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements to be used from the vector x.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (1+(N-1)*abs(INCX))
!&gt;          The vector for which a scaled sum of squares is computed.
!&gt;             x( i ) = X( 1 + ( i - 1 )*INCX ), 1 &lt;= i &lt;= n.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of the vector x.
!&gt;          If INCX &gt; 0, X(1+(i-1)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX &lt; 0, X(1-(n-i)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX = 0, x isn't a vector so there is no need to call
!&gt;          this subroutine. If you call it anyway, it will count x(1)
!&gt;          in the vector norm N times.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          On entry, the value scale in the equation above.
!&gt;          On exit, SCALE is overwritten by scale_out, the scaling factor
!&gt;          for the sum of squares.
!&gt; </pre>
<p><i>SUMSQ</i></p>

<pre>!&gt;          SUMSQ is DOUBLE PRECISION
!&gt;          On entry, the value sumsq in the equation above.
!&gt;          On exit, SUMSQ is overwritten by sumsq_out, the basic sum of
!&gt;          squares from which scale_out has been factored out.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA Nick Papior, Technical University of Denmark, DK</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt;  Blue, James L. (1978)
!&gt;  A Portable Fortran Program to Find the Euclidean Norm of a Vector
!&gt;  ACM Trans Math Softw 4:15--23
!&gt;  https://doi.org/10.1145/355769.355771
!&gt;
!&gt; </pre> <h3>subroutine slassq (integer n, real(wp), dimension(*) x, integer incx, real(wp) scale, real(wp) sumsq)</h3>
<p><b>SLASSQ</b> updates a sum of squares represented in scaled form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASSQ returns the values scale_out and sumsq_out such that
!&gt;
!&gt;    (scale_out**2)*sumsq_out = x( 1 )**2 +...+ x( n )**2 + (scale**2)*sumsq,
!&gt;
!&gt; where x( i ) = X( 1 + ( i - 1 )*INCX ). The value of sumsq is
!&gt; assumed to be non-negative.
!&gt;
!&gt; scale and sumsq must be supplied in SCALE and SUMSQ and
!&gt; scale_out and sumsq_out are overwritten on SCALE and SUMSQ respectively.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements to be used from the vector x.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (1+(N-1)*abs(INCX))
!&gt;          The vector for which a scaled sum of squares is computed.
!&gt;             x( i ) = X( 1 + ( i - 1 )*INCX ), 1 &lt;= i &lt;= n.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of the vector x.
!&gt;          If INCX &gt; 0, X(1+(i-1)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX &lt; 0, X(1-(n-i)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX = 0, x isn't a vector so there is no need to call
!&gt;          this subroutine. If you call it anyway, it will count x(1)
!&gt;          in the vector norm N times.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          On entry, the value scale in the equation above.
!&gt;          On exit, SCALE is overwritten by scale_out, the scaling factor
!&gt;          for the sum of squares.
!&gt; </pre>
<p><i>SUMSQ</i></p>

<pre>!&gt;          SUMSQ is REAL
!&gt;          On entry, the value sumsq in the equation above.
!&gt;          On exit, SUMSQ is overwritten by sumsq_out, the basic sum of
!&gt;          squares from which scale_out has been factored out.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA Nick Papior, Technical University of Denmark, DK</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt;  Blue, James L. (1978)
!&gt;  A Portable Fortran Program to Find the Euclidean Norm of a Vector
!&gt;  ACM Trans Math Softw 4:15--23
!&gt;  https://doi.org/10.1145/355769.355771
!&gt;
!&gt; </pre> <h3>subroutine zlassq (integer n, complex(wp), dimension(*) x, integer incx, real(wp) scale, real(wp) sumsq)</h3>
<p><b>ZLASSQ</b> updates a sum of squares represented in scaled form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLASSQ returns the values scale_out and sumsq_out such that
!&gt;
!&gt;    (scale_out**2)*sumsq_out = x( 1 )**2 +...+ x( n )**2 + (scale**2)*sumsq,
!&gt;
!&gt; where x( i ) = X( 1 + ( i - 1 )*INCX ). The value of sumsq is
!&gt; assumed to be non-negative.
!&gt;
!&gt; scale and sumsq must be supplied in SCALE and SUMSQ and
!&gt; scale_out and sumsq_out are overwritten on SCALE and SUMSQ respectively.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements to be used from the vector x.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE COMPLEX array, dimension (1+(N-1)*abs(INCX))
!&gt;          The vector for which a scaled sum of squares is computed.
!&gt;             x( i ) = X( 1 + ( i - 1 )*INCX ), 1 &lt;= i &lt;= n.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of the vector x.
!&gt;          If INCX &gt; 0, X(1+(i-1)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX &lt; 0, X(1-(n-i)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX = 0, x isn't a vector so there is no need to call
!&gt;          this subroutine. If you call it anyway, it will count x(1)
!&gt;          in the vector norm N times.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          On entry, the value scale in the equation above.
!&gt;          On exit, SCALE is overwritten by scale_out, the scaling factor
!&gt;          for the sum of squares.
!&gt; </pre>
<p><i>SUMSQ</i></p>

<pre>!&gt;          SUMSQ is DOUBLE PRECISION
!&gt;          On entry, the value sumsq in the equation above.
!&gt;          On exit, SUMSQ is overwritten by sumsq_out, the basic sum of
!&gt;          squares from which scale_out has been factored out.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA Nick Papior, Technical University of Denmark, DK</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt;  Blue, James L. (1978)
!&gt;  A Portable Fortran Program to Find the Euclidean Norm of a Vector
!&gt;  ACM Trans Math Softw 4:15--23
!&gt;  https://doi.org/10.1145/355769.355771
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
