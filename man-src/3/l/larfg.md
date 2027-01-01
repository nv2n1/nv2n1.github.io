---
title: "larfg(3)"
name: "larfg"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larfg/"
description: "larfg – larfg: generate Householder reflector"
---

<p>larfg – larfg: generate Householder reflector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarfg (n, alpha, x, incx, tau) CLARFG generates an elementary reflector (Householder matrix). subroutine dlarfg (n, alpha, x, incx, tau) DLARFG generates an elementary reflector (Householder matrix). subroutine slarfg (n, alpha, x, incx, tau) SLARFG generates an elementary reflector (Householder matrix). subroutine zlarfg (n, alpha, x, incx, tau) ZLARFG generates an elementary reflector (Householder matrix).</p> <h2>Function Documentation</h2> <h3>subroutine clarfg (integer n, complex alpha, complex, dimension( * ) x, integer incx, complex tau)</h3>
<p><b>CLARFG</b> generates an elementary reflector (Householder matrix).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARFG generates a complex elementary reflector H of order n, such
!&gt; that
!&gt;
!&gt;       H**H * ( alpha ) = ( beta ),   H**H * H = I.
!&gt;              (   x   )   (   0  )
!&gt;
!&gt; where alpha and beta are scalars, with beta real, and x is an
!&gt; (n-1)-element complex vector. H is represented in the form
!&gt;
!&gt;       H = I - tau * ( 1 ) * ( 1 v**H ) ,
!&gt;                     ( v )
!&gt;
!&gt; where tau is a complex scalar and v is a complex (n-1)-element
!&gt; vector. Note that H is not hermitian.
!&gt;
!&gt; If the elements of x are all zero and alpha is real, then tau = 0
!&gt; and H is taken to be the unit matrix.
!&gt;
!&gt; Otherwise  1 &lt;= real(tau) &lt;= 2  and  abs(tau-1) &lt;= 1 .
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the elementary reflector.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX
!&gt;          On entry, the value alpha.
!&gt;          On exit, it is overwritten with the value beta.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension
!&gt;                         (1+(N-2)*abs(INCX))
!&gt;          On entry, the vector x.
!&gt;          On exit, it is overwritten with the vector v.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX
!&gt;          The value tau.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlarfg (integer n, double precision alpha, double precision, dimension( * ) x, integer incx, double precision tau)</h3>
<p><b>DLARFG</b> generates an elementary reflector (Householder matrix).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARFG generates a real elementary reflector H of order n, such
!&gt; that
!&gt;
!&gt;       H * ( alpha ) = ( beta ),   H**T * H = I.
!&gt;           (   x   )   (   0  )
!&gt;
!&gt; where alpha and beta are scalars, and x is an (n-1)-element real
!&gt; vector. H is represented in the form
!&gt;
!&gt;       H = I - tau * ( 1 ) * ( 1 v**T ) ,
!&gt;                     ( v )
!&gt;
!&gt; where tau is a real scalar and v is a real (n-1)-element
!&gt; vector.
!&gt;
!&gt; If the elements of x are all zero, then tau = 0 and H is taken to be
!&gt; the unit matrix.
!&gt;
!&gt; Otherwise  1 &lt;= tau &lt;= 2.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the elementary reflector.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION
!&gt;          On entry, the value alpha.
!&gt;          On exit, it is overwritten with the value beta.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension
!&gt;                         (1+(N-2)*abs(INCX))
!&gt;          On entry, the vector x.
!&gt;          On exit, it is overwritten with the vector v.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION
!&gt;          The value tau.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slarfg (integer n, real alpha, real, dimension( * ) x, integer incx, real tau)</h3>
<p><b>SLARFG</b> generates an elementary reflector (Householder matrix).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARFG generates a real elementary reflector H of order n, such
!&gt; that
!&gt;
!&gt;       H * ( alpha ) = ( beta ),   H**T * H = I.
!&gt;           (   x   )   (   0  )
!&gt;
!&gt; where alpha and beta are scalars, and x is an (n-1)-element real
!&gt; vector. H is represented in the form
!&gt;
!&gt;       H = I - tau * ( 1 ) * ( 1 v**T ) ,
!&gt;                     ( v )
!&gt;
!&gt; where tau is a real scalar and v is a real (n-1)-element
!&gt; vector.
!&gt;
!&gt; If the elements of x are all zero, then tau = 0 and H is taken to be
!&gt; the unit matrix.
!&gt;
!&gt; Otherwise  1 &lt;= tau &lt;= 2.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the elementary reflector.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;          On entry, the value alpha.
!&gt;          On exit, it is overwritten with the value beta.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension
!&gt;                         (1+(N-2)*abs(INCX))
!&gt;          On entry, the vector x.
!&gt;          On exit, it is overwritten with the vector v.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL
!&gt;          The value tau.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlarfg (integer n, complex*16 alpha, complex*16, dimension( * ) x, integer incx, complex*16 tau)</h3>
<p><b>ZLARFG</b> generates an elementary reflector (Householder matrix).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARFG generates a complex elementary reflector H of order n, such
!&gt; that
!&gt;
!&gt;       H**H * ( alpha ) = ( beta ),   H**H * H = I.
!&gt;              (   x   )   (   0  )
!&gt;
!&gt; where alpha and beta are scalars, with beta real, and x is an
!&gt; (n-1)-element complex vector. H is represented in the form
!&gt;
!&gt;       H = I - tau * ( 1 ) * ( 1 v**H ) ,
!&gt;                     ( v )
!&gt;
!&gt; where tau is a complex scalar and v is a complex (n-1)-element
!&gt; vector. Note that H is not hermitian.
!&gt;
!&gt; If the elements of x are all zero and alpha is real, then tau = 0
!&gt; and H is taken to be the unit matrix.
!&gt;
!&gt; Otherwise  1 &lt;= real(tau) &lt;= 2  and  abs(tau-1) &lt;= 1 .
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the elementary reflector.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16
!&gt;          On entry, the value alpha.
!&gt;          On exit, it is overwritten with the value beta.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension
!&gt;                         (1+(N-2)*abs(INCX))
!&gt;          On entry, the vector x.
!&gt;          On exit, it is overwritten with the vector v.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16
!&gt;          The value tau.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
