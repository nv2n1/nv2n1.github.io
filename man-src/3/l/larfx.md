---
title: "larfx(3)"
name: "larfx"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larfx/"
description: "larfx – larfx: apply Householder reflector, unrolled"
---

<p>larfx – larfx: apply Householder reflector, unrolled</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarfx (side, m, n, v, tau, c, ldc, work) CLARFX applies an elementary reflector to a general rectangular matrix, with loop unrolling when the reflector has order ≤ 10. subroutine dlarfx (side, m, n, v, tau, c, ldc, work) DLARFX applies an elementary reflector to a general rectangular matrix, with loop unrolling when the reflector has order ≤ 10. subroutine slarfx (side, m, n, v, tau, c, ldc, work) SLARFX applies an elementary reflector to a general rectangular matrix, with loop unrolling when the reflector has order ≤ 10. subroutine zlarfx (side, m, n, v, tau, c, ldc, work) ZLARFX applies an elementary reflector to a general rectangular matrix, with loop unrolling when the reflector has order ≤ 10.</p> <h2>Function Documentation</h2> <h3>subroutine clarfx (character side, integer m, integer n, complex, dimension( * ) v, complex tau, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work)</h3>
<p><b>CLARFX</b> applies an elementary reflector to a general rectangular matrix, with loop unrolling when the reflector has order ≤ 10.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARFX applies a complex elementary reflector H to a complex m by n
!&gt; matrix C, from either the left or the right. H is represented in the
!&gt; form
!&gt;
!&gt;       H = I - tau * v * v**H
!&gt;
!&gt; where tau is a complex scalar and v is a complex vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix
!&gt;
!&gt; This version uses inline code if H has order &lt; 11.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': form  H * C
!&gt;          = 'R': form  C * H
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (M) if SIDE = 'L'
!&gt;                                        or (N) if SIDE = 'R'
!&gt;          The vector v in the representation of H.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX
!&gt;          The value tau in the representation of H.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC,N)
!&gt;          On entry, the m by n matrix C.
!&gt;          On exit, C is overwritten by the matrix H * C if SIDE = 'L',
!&gt;          or C * H if SIDE = 'R'.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N) if SIDE = 'L'
!&gt;                                            or (M) if SIDE = 'R'
!&gt;          WORK is not referenced if H has order &lt; 11.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlarfx (character side, integer m, integer n, double precision, dimension( * ) v, double precision tau, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work)</h3>
<p><b>DLARFX</b> applies an elementary reflector to a general rectangular matrix, with loop unrolling when the reflector has order ≤ 10.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARFX applies a real elementary reflector H to a real m by n
!&gt; matrix C, from either the left or the right. H is represented in the
!&gt; form
!&gt;
!&gt;       H = I - tau * v * v**T
!&gt;
!&gt; where tau is a real scalar and v is a real vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix
!&gt;
!&gt; This version uses inline code if H has order &lt; 11.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': form  H * C
!&gt;          = 'R': form  C * H
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (M) if SIDE = 'L'
!&gt;                                     or (N) if SIDE = 'R'
!&gt;          The vector v in the representation of H.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION
!&gt;          The value tau in the representation of H.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC,N)
!&gt;          On entry, the m by n matrix C.
!&gt;          On exit, C is overwritten by the matrix H * C if SIDE = 'L',
!&gt;          or C * H if SIDE = 'R'.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= (1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension
!&gt;                      (N) if SIDE = 'L'
!&gt;                      or (M) if SIDE = 'R'
!&gt;          WORK is not referenced if H has order &lt; 11.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slarfx (character side, integer m, integer n, real, dimension( * ) v, real tau, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work)</h3>
<p><b>SLARFX</b> applies an elementary reflector to a general rectangular matrix, with loop unrolling when the reflector has order ≤ 10.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARFX applies a real elementary reflector H to a real m by n
!&gt; matrix C, from either the left or the right. H is represented in the
!&gt; form
!&gt;
!&gt;       H = I - tau * v * v**T
!&gt;
!&gt; where tau is a real scalar and v is a real vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix
!&gt;
!&gt; This version uses inline code if H has order &lt; 11.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': form  H * C
!&gt;          = 'R': form  C * H
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (M) if SIDE = 'L'
!&gt;                                     or (N) if SIDE = 'R'
!&gt;          The vector v in the representation of H.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL
!&gt;          The value tau in the representation of H.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC,N)
!&gt;          On entry, the m by n matrix C.
!&gt;          On exit, C is overwritten by the matrix H * C if SIDE = 'L',
!&gt;          or C * H if SIDE = 'R'.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= (1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension
!&gt;                      (N) if SIDE = 'L'
!&gt;                      or (M) if SIDE = 'R'
!&gt;          WORK is not referenced if H has order &lt; 11.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlarfx (character side, integer m, integer n, complex*16, dimension( * ) v, complex*16 tau, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work)</h3>
<p><b>ZLARFX</b> applies an elementary reflector to a general rectangular matrix, with loop unrolling when the reflector has order ≤ 10.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARFX applies a complex elementary reflector H to a complex m by n
!&gt; matrix C, from either the left or the right. H is represented in the
!&gt; form
!&gt;
!&gt;       H = I - tau * v * v**H
!&gt;
!&gt; where tau is a complex scalar and v is a complex vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix
!&gt;
!&gt; This version uses inline code if H has order &lt; 11.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': form  H * C
!&gt;          = 'R': form  C * H
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (M) if SIDE = 'L'
!&gt;                                        or (N) if SIDE = 'R'
!&gt;          The vector v in the representation of H.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16
!&gt;          The value tau in the representation of H.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC,N)
!&gt;          On entry, the m by n matrix C.
!&gt;          On exit, C is overwritten by the matrix H * C if SIDE = 'L',
!&gt;          or C * H if SIDE = 'R'.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N) if SIDE = 'L'
!&gt;                                            or (M) if SIDE = 'R'
!&gt;          WORK is not referenced if H has order &lt; 11.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
