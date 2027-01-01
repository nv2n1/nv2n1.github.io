---
title: "larf(3)"
name: "larf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larf/"
description: "larf – larf: apply Householder reflector"
---

<p>larf – larf: apply Householder reflector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarf (side, m, n, v, incv, tau, c, ldc, work) CLARF applies an elementary reflector to a general rectangular matrix. subroutine dlarf (side, m, n, v, incv, tau, c, ldc, work) DLARF applies an elementary reflector to a general rectangular matrix. subroutine dlarf1f (side, m, n, v, incv, tau, c, ldc, work) DLARF1F applies an elementary reflector to a general rectangular subroutine dlarf1l (side, m, n, v, incv, tau, c, ldc, work) DLARF1L applies an elementary reflector to a general rectangular subroutine slarf (side, m, n, v, incv, tau, c, ldc, work) SLARF applies an elementary reflector to a general rectangular matrix. subroutine zlarf (side, m, n, v, incv, tau, c, ldc, work) ZLARF applies an elementary reflector to a general rectangular matrix. subroutine zlarf1f (side, m, n, v, incv, tau, c, ldc, work) ZLARF1F applies an elementary reflector to a general rectangular</p> <h2>Function Documentation</h2> <h3>subroutine clarf (character side, integer m, integer n, complex, dimension( * ) v, integer incv, complex tau, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work)</h3>
<p><b>CLARF</b> applies an elementary reflector to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARF applies a complex elementary reflector H to a complex M-by-N
!&gt; matrix C, from either the left or the right. H is represented in the
!&gt; form
!&gt;
!&gt;       H = I - tau * v * v**H
!&gt;
!&gt; where tau is a complex scalar and v is a complex vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
!&gt;
!&gt; To apply H**H (the conjugate transpose of H), supply conjg(tau) instead
!&gt; tau.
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

<pre>!&gt;          V is COMPLEX array, dimension
!&gt;                     (1 + (M-1)*abs(INCV)) if SIDE = 'L'
!&gt;                  or (1 + (N-1)*abs(INCV)) if SIDE = 'R'
!&gt;          The vector v in the representation of H. V is not used if
!&gt;          TAU = 0.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between elements of v. INCV &lt;&gt; 0.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX
!&gt;          The value tau in the representation of H.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by the matrix H * C if SIDE = 'L',
!&gt;          or C * H if SIDE = 'R'.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension
!&gt;                         (N) if SIDE = 'L'
!&gt;                      or (M) if SIDE = 'R'
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlarf (character side, integer m, integer n, double precision, dimension( * ) v, integer incv, double precision tau, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work)</h3>
<p><b>DLARF</b> applies an elementary reflector to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARF applies a real elementary reflector H to a real m by n matrix
!&gt; C, from either the left or the right. H is represented in the form
!&gt;
!&gt;       H = I - tau * v * v**T
!&gt;
!&gt; where tau is a real scalar and v is a real vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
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

<pre>!&gt;          V is DOUBLE PRECISION array, dimension
!&gt;                     (1 + (M-1)*abs(INCV)) if SIDE = 'L'
!&gt;                  or (1 + (N-1)*abs(INCV)) if SIDE = 'R'
!&gt;          The vector v in the representation of H. V is not used if
!&gt;          TAU = 0.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between elements of v. INCV &lt;&gt; 0.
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
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension
!&gt;                         (N) if SIDE = 'L'
!&gt;                      or (M) if SIDE = 'R'
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlarf1f (character side, integer m, integer n, double precision, dimension( * ) v, integer incv, double precision tau, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work)</h3>
<p><b>DLARF1F</b> applies an elementary reflector to a general rectangular</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARF1F applies a real elementary reflector H to a real m by n matrix
!&gt; C, from either the left or the right. H is represented in the form
!&gt;
!&gt;       H = I - tau * v * v**T
!&gt;
!&gt; where tau is a real scalar and v is a real vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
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

<pre>!&gt;          V is DOUBLE PRECISION array, dimension
!&gt;                     (1 + (M-1)*abs(INCV)) if SIDE = 'L'
!&gt;                  or (1 + (N-1)*abs(INCV)) if SIDE = 'R'
!&gt;          The vector v in the representation of H. V is not used if
!&gt;          TAU = 0. V(1) is not referenced or modified.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between elements of v. INCV &lt;&gt; 0.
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
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension
!&gt;                         (N) if SIDE = 'L'
!&gt;                      or (M) if SIDE = 'R'
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlarf1l (character side, integer m, integer n, double precision, dimension( * ) v, integer incv, double precision tau, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work)</h3>
<p><b>DLARF1L</b> applies an elementary reflector to a general rectangular</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARF1L applies a real elementary reflector H to a real m by n matrix
!&gt; C, from either the left or the right. H is represented in the form
!&gt;
!&gt;       H = I - tau * v * v**T
!&gt;
!&gt; where tau is a real scalar and v is a real vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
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

<pre>!&gt;          V is DOUBLE PRECISION array, dimension
!&gt;                     (1 + (M-1)*abs(INCV)) if SIDE = 'L'
!&gt;                  or (1 + (N-1)*abs(INCV)) if SIDE = 'R'
!&gt;          The vector v in the representation of H. V is not used if
!&gt;          TAU = 0.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between elements of v. INCV &lt;&gt; 0.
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
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension
!&gt;                         (N) if SIDE = 'L'
!&gt;                      or (M) if SIDE = 'R'
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slarf (character side, integer m, integer n, real, dimension( * ) v, integer incv, real tau, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work)</h3>
<p><b>SLARF</b> applies an elementary reflector to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARF applies a real elementary reflector H to a real m by n matrix
!&gt; C, from either the left or the right. H is represented in the form
!&gt;
!&gt;       H = I - tau * v * v**T
!&gt;
!&gt; where tau is a real scalar and v is a real vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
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

<pre>!&gt;          V is REAL array, dimension
!&gt;                     (1 + (M-1)*abs(INCV)) if SIDE = 'L'
!&gt;                  or (1 + (N-1)*abs(INCV)) if SIDE = 'R'
!&gt;          The vector v in the representation of H. V is not used if
!&gt;          TAU = 0.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between elements of v. INCV &lt;&gt; 0.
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
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension
!&gt;                         (N) if SIDE = 'L'
!&gt;                      or (M) if SIDE = 'R'
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlarf (character side, integer m, integer n, complex*16, dimension( * ) v, integer incv, complex*16 tau, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work)</h3>
<p><b>ZLARF</b> applies an elementary reflector to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARF applies a complex elementary reflector H to a complex M-by-N
!&gt; matrix C, from either the left or the right. H is represented in the
!&gt; form
!&gt;
!&gt;       H = I - tau * v * v**H
!&gt;
!&gt; where tau is a complex scalar and v is a complex vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
!&gt;
!&gt; To apply H**H, supply conjg(tau) instead
!&gt; tau.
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

<pre>!&gt;          V is COMPLEX*16 array, dimension
!&gt;                     (1 + (M-1)*abs(INCV)) if SIDE = 'L'
!&gt;                  or (1 + (N-1)*abs(INCV)) if SIDE = 'R'
!&gt;          The vector v in the representation of H. V is not used if
!&gt;          TAU = 0.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between elements of v. INCV &lt;&gt; 0.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16
!&gt;          The value tau in the representation of H.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by the matrix H * C if SIDE = 'L',
!&gt;          or C * H if SIDE = 'R'.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension
!&gt;                         (N) if SIDE = 'L'
!&gt;                      or (M) if SIDE = 'R'
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlarf1f (character side, integer m, integer n, complex*16, dimension( * ) v, integer incv, complex*16 tau, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work)</h3>
<p><b>ZLARF1F</b> applies an elementary reflector to a general rectangular</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARF1F applies a complex elementary reflector H to a real m by n matrix
!&gt; C, from either the left or the right. H is represented in the form
!&gt;
!&gt;       H = I - tau * v * v**H
!&gt;
!&gt; where tau is a complex scalar and v is a complex vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
!&gt;
!&gt; To apply H**H, supply conjg(tau) instead
!&gt; tau.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': form  H * C
!&gt;
!&gt; \param[in] M
!&gt; \verbatim
!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension
!&gt;                     (1 + (M-1)*abs(INCV)) if SIDE = 'L'
!&gt;                  or (1 + (N-1)*abs(INCV)) if SIDE = 'R'
!&gt;          The vector v in the representation of H. V is not used if
!&gt;          TAU = 0. V(1) is not referenced or modified.
!&gt; </pre>
<p><i>INCV</i></p>

<pre>!&gt;          INCV is INTEGER
!&gt;          The increment between elements of v. INCV &lt;&gt; 0.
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension
!&gt;                         (N) if SIDE = 'L'
!&gt;                      or (M) if SIDE = 'R'
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
