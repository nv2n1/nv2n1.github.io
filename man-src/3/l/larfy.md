---
title: "larfy(3)"
name: "larfy"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larfy/"
description: "larfy – larfy: apply Householder reflector symmetrically (2-sided)"
---

<p>larfy – larfy: apply Householder reflector symmetrically (2-sided)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarfy (uplo, n, v, incv, tau, c, ldc, work) CLARFY subroutine dlarfy (uplo, n, v, incv, tau, c, ldc, work) DLARFY subroutine slarfy (uplo, n, v, incv, tau, c, ldc, work) SLARFY subroutine zlarfy (uplo, n, v, incv, tau, c, ldc, work) ZLARFY</p> <h2>Function Documentation</h2> <h3>subroutine clarfy (character uplo, integer n, complex, dimension( * ) v, integer incv, complex tau, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work)</h3>
<p><b>CLARFY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARFY applies an elementary reflector, or Householder matrix, H,
!&gt; to an n x n Hermitian matrix C, from both the left and the right.
!&gt;
!&gt; H is represented in the form
!&gt;
!&gt;    H = I - tau * v * v'
!&gt;
!&gt; where  tau  is a scalar and  v  is a vector.
!&gt;
!&gt; If  tau  is  zero, then  H  is taken to be the unit matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix C is stored.
!&gt;          = 'U':  Upper triangle
!&gt;          = 'L':  Lower triangle
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows and columns of the matrix C.  N &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension
!&gt;                  (1 + (N-1)*abs(INCV))
!&gt;          The vector v as described above.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between successive elements of v.  INCV must
!&gt;          not be zero.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX
!&gt;          The value tau as described above.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC, N)
!&gt;          On entry, the matrix C.
!&gt;          On exit, C is overwritten by H * C * H'.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.  LDC &gt;= max( 1, N ).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlarfy (character uplo, integer n, double precision, dimension( * ) v, integer incv, double precision tau, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work)</h3>
<p><b>DLARFY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARFY applies an elementary reflector, or Householder matrix, H,
!&gt; to an n x n symmetric matrix C, from both the left and the right.
!&gt;
!&gt; H is represented in the form
!&gt;
!&gt;    H = I - tau * v * v'
!&gt;
!&gt; where  tau  is a scalar and  v  is a vector.
!&gt;
!&gt; If  tau  is  zero, then  H  is taken to be the unit matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix C is stored.
!&gt;          = 'U':  Upper triangle
!&gt;          = 'L':  Lower triangle
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows and columns of the matrix C.  N &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension
!&gt;                  (1 + (N-1)*abs(INCV))
!&gt;          The vector v as described above.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between successive elements of v.  INCV must
!&gt;          not be zero.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION
!&gt;          The value tau as described above.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC, N)
!&gt;          On entry, the matrix C.
!&gt;          On exit, C is overwritten by H * C * H'.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.  LDC &gt;= max( 1, N ).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slarfy (character uplo, integer n, real, dimension( * ) v, integer incv, real tau, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work)</h3>
<p><b>SLARFY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARFY applies an elementary reflector, or Householder matrix, H,
!&gt; to an n x n symmetric matrix C, from both the left and the right.
!&gt;
!&gt; H is represented in the form
!&gt;
!&gt;    H = I - tau * v * v'
!&gt;
!&gt; where  tau  is a scalar and  v  is a vector.
!&gt;
!&gt; If  tau  is  zero, then  H  is taken to be the unit matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix C is stored.
!&gt;          = 'U':  Upper triangle
!&gt;          = 'L':  Lower triangle
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows and columns of the matrix C.  N &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension
!&gt;                  (1 + (N-1)*abs(INCV))
!&gt;          The vector v as described above.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between successive elements of v.  INCV must
!&gt;          not be zero.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL
!&gt;          The value tau as described above.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC, N)
!&gt;          On entry, the matrix C.
!&gt;          On exit, C is overwritten by H * C * H'.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.  LDC &gt;= max( 1, N ).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlarfy (character uplo, integer n, complex*16, dimension( * ) v, integer incv, complex*16 tau, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work)</h3>
<p><b>ZLARFY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARFY applies an elementary reflector, or Householder matrix, H,
!&gt; to an n x n Hermitian matrix C, from both the left and the right.
!&gt;
!&gt; H is represented in the form
!&gt;
!&gt;    H = I - tau * v * v'
!&gt;
!&gt; where  tau  is a scalar and  v  is a vector.
!&gt;
!&gt; If  tau  is  zero, then  H  is taken to be the unit matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix C is stored.
!&gt;          = 'U':  Upper triangle
!&gt;          = 'L':  Lower triangle
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows and columns of the matrix C.  N &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension
!&gt;                  (1 + (N-1)*abs(INCV))
!&gt;          The vector v as described above.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between successive elements of v.  INCV must
!&gt;          not be zero.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16
!&gt;          The value tau as described above.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC, N)
!&gt;          On entry, the matrix C.
!&gt;          On exit, C is overwritten by H * C * H'.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.  LDC &gt;= max( 1, N ).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
