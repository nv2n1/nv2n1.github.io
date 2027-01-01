---
title: "larz(3)"
name: "larz"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larz/"
description: "larz – larz: apply reflector"
---

<p>larz – larz: apply reflector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarz (side, m, n, l, v, incv, tau, c, ldc, work) CLARZ applies an elementary reflector (as returned by stzrzf) to a general matrix. subroutine dlarz (side, m, n, l, v, incv, tau, c, ldc, work) DLARZ applies an elementary reflector (as returned by stzrzf) to a general matrix. subroutine slarz (side, m, n, l, v, incv, tau, c, ldc, work) SLARZ applies an elementary reflector (as returned by stzrzf) to a general matrix. subroutine zlarz (side, m, n, l, v, incv, tau, c, ldc, work) ZLARZ applies an elementary reflector (as returned by stzrzf) to a general matrix.</p> <h2>Function Documentation</h2> <h3>subroutine clarz (character side, integer m, integer n, integer l, complex, dimension( * ) v, integer incv, complex tau, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work)</h3>
<p><b>CLARZ</b> applies an elementary reflector (as returned by stzrzf) to a general matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARZ applies a complex elementary reflector H to a complex
!&gt; M-by-N matrix C, from either the left or the right. H is represented
!&gt; in the form
!&gt;
!&gt;       H = I - tau * v * v**H
!&gt;
!&gt; where tau is a complex scalar and v is a complex vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
!&gt;
!&gt; To apply H**H (the conjugate transpose of H), supply conjg(tau) instead
!&gt; tau.
!&gt;
!&gt; H is a product of k elementary reflectors as returned by CTZRZF.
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
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of entries of the vector V containing
!&gt;          the meaningful part of the Householder vectors.
!&gt;          If SIDE = 'L', M &gt;= L &gt;= 0, if SIDE = 'R', N &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (1+(L-1)*abs(INCV))
!&gt;          The vector v in the representation of H as returned by
!&gt;          CTZRZF. V is not used if TAU = 0.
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt; </pre> <h3>subroutine dlarz (character side, integer m, integer n, integer l, double precision, dimension( * ) v, integer incv, double precision tau, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work)</h3>
<p><b>DLARZ</b> applies an elementary reflector (as returned by stzrzf) to a general matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARZ applies a real elementary reflector H to a real M-by-N
!&gt; matrix C, from either the left or the right. H is represented in the
!&gt; form
!&gt;
!&gt;       H = I - tau * v * v**T
!&gt;
!&gt; where tau is a real scalar and v is a real vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
!&gt;
!&gt;
!&gt; H is a product of k elementary reflectors as returned by DTZRZF.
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
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of entries of the vector V containing
!&gt;          the meaningful part of the Householder vectors.
!&gt;          If SIDE = 'L', M &gt;= L &gt;= 0, if SIDE = 'R', N &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (1+(L-1)*abs(INCV))
!&gt;          The vector v in the representation of H as returned by
!&gt;          DTZRZF. V is not used if TAU = 0.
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
!&gt;          On entry, the M-by-N matrix C.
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt; </pre> <h3>subroutine slarz (character side, integer m, integer n, integer l, real, dimension( * ) v, integer incv, real tau, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work)</h3>
<p><b>SLARZ</b> applies an elementary reflector (as returned by stzrzf) to a general matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARZ applies a real elementary reflector H to a real M-by-N
!&gt; matrix C, from either the left or the right. H is represented in the
!&gt; form
!&gt;
!&gt;       H = I - tau * v * v**T
!&gt;
!&gt; where tau is a real scalar and v is a real vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
!&gt;
!&gt;
!&gt; H is a product of k elementary reflectors as returned by STZRZF.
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
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of entries of the vector V containing
!&gt;          the meaningful part of the Householder vectors.
!&gt;          If SIDE = 'L', M &gt;= L &gt;= 0, if SIDE = 'R', N &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (1+(L-1)*abs(INCV))
!&gt;          The vector v in the representation of H as returned by
!&gt;          STZRZF. V is not used if TAU = 0.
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
!&gt;          On entry, the M-by-N matrix C.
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt; </pre> <h3>subroutine zlarz (character side, integer m, integer n, integer l, complex*16, dimension( * ) v, integer incv, complex*16 tau, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work)</h3>
<p><b>ZLARZ</b> applies an elementary reflector (as returned by stzrzf) to a general matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARZ applies a complex elementary reflector H to a complex
!&gt; M-by-N matrix C, from either the left or the right. H is represented
!&gt; in the form
!&gt;
!&gt;       H = I - tau * v * v**H
!&gt;
!&gt; where tau is a complex scalar and v is a complex vector.
!&gt;
!&gt; If tau = 0, then H is taken to be the unit matrix.
!&gt;
!&gt; To apply H**H (the conjugate transpose of H), supply conjg(tau) instead
!&gt; tau.
!&gt;
!&gt; H is a product of k elementary reflectors as returned by ZTZRZF.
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
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of entries of the vector V containing
!&gt;          the meaningful part of the Householder vectors.
!&gt;          If SIDE = 'L', M &gt;= L &gt;= 0, if SIDE = 'R', N &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (1+(L-1)*abs(INCV))
!&gt;          The vector v in the representation of H as returned by
!&gt;          ZTZRZF. V is not used if TAU = 0.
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
