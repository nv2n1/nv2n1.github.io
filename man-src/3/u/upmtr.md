---
title: "upmtr(3)"
name: "upmtr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upmtr/"
description: "upmtr – {up,op}mtr: multiply by Q from hptrd"
---

<p>upmtr – {up,op}mtr: multiply by Q from hptrd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cupmtr (side, uplo, trans, m, n, ap, tau, c, ldc, work, info) CUPMTR subroutine dopmtr (side, uplo, trans, m, n, ap, tau, c, ldc, work, info) DOPMTR subroutine sopmtr (side, uplo, trans, m, n, ap, tau, c, ldc, work, info) SOPMTR subroutine zupmtr (side, uplo, trans, m, n, ap, tau, c, ldc, work, info) ZUPMTR</p> <h2>Function Documentation</h2> <h3>subroutine cupmtr (character side, character uplo, character trans, integer m, integer n, complex, dimension( * ) ap, complex, dimension( * ) tau, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work, integer info)</h3>
<p><b>CUPMTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUPMTR overwrites the general complex M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'C':      Q**H * C       C * Q**H
!&gt;
!&gt; where Q is a complex unitary matrix of order nq, with nq = m if
!&gt; SIDE = 'L' and nq = n if SIDE = 'R'. Q is defined as the product of
!&gt; nq-1 elementary reflectors, as returned by CHPTRD using packed
!&gt; storage:
!&gt;
!&gt; if UPLO = 'U', Q = H(nq-1) . . . H(2) H(1);
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(nq-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left;
!&gt;          = 'R': apply Q or Q**H from the Right.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangular packed storage used in previous
!&gt;                 call to CHPTRD;
!&gt;          = 'L': Lower triangular packed storage used in previous
!&gt;                 call to CHPTRD.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q;
!&gt;          = 'C':  Conjugate transpose, apply Q**H.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension
!&gt;                               (M*(M+1)/2) if SIDE = 'L'
!&gt;                               (N*(N+1)/2) if SIDE = 'R'
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by CHPTRD.  AP is modified by the routine but
!&gt;          restored on exit.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (M-1) if SIDE = 'L'
!&gt;                                     or (N-1) if SIDE = 'R'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by CHPTRD.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**H*C or C*Q**H or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension
!&gt;                                   (N) if SIDE = 'L'
!&gt;                                   (M) if SIDE = 'R'
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dopmtr (character side, character uplo, character trans, integer m, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) tau, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer info)</h3>
<p><b>DOPMTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DOPMTR overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'T':      Q**T * C       C * Q**T
!&gt;
!&gt; where Q is a real orthogonal matrix of order nq, with nq = m if
!&gt; SIDE = 'L' and nq = n if SIDE = 'R'. Q is defined as the product of
!&gt; nq-1 elementary reflectors, as returned by DSPTRD using packed
!&gt; storage:
!&gt;
!&gt; if UPLO = 'U', Q = H(nq-1) . . . H(2) H(1);
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(nq-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**T from the Left;
!&gt;          = 'R': apply Q or Q**T from the Right.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangular packed storage used in previous
!&gt;                 call to DSPTRD;
!&gt;          = 'L': Lower triangular packed storage used in previous
!&gt;                 call to DSPTRD.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q;
!&gt;          = 'T':  Transpose, apply Q**T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension
!&gt;                               (M*(M+1)/2) if SIDE = 'L'
!&gt;                               (N*(N+1)/2) if SIDE = 'R'
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by DSPTRD.  AP is modified by the routine but
!&gt;          restored on exit.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (M-1) if SIDE = 'L'
!&gt;                                     or (N-1) if SIDE = 'R'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by DSPTRD.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**T*C or C*Q**T or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension
!&gt;                                   (N) if SIDE = 'L'
!&gt;                                   (M) if SIDE = 'R'
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sopmtr (character side, character uplo, character trans, integer m, integer n, real, dimension( * ) ap, real, dimension( * ) tau, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer info)</h3>
<p><b>SOPMTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SOPMTR overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'T':      Q**T * C       C * Q**T
!&gt;
!&gt; where Q is a real orthogonal matrix of order nq, with nq = m if
!&gt; SIDE = 'L' and nq = n if SIDE = 'R'. Q is defined as the product of
!&gt; nq-1 elementary reflectors, as returned by SSPTRD using packed
!&gt; storage:
!&gt;
!&gt; if UPLO = 'U', Q = H(nq-1) . . . H(2) H(1);
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(nq-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**T from the Left;
!&gt;          = 'R': apply Q or Q**T from the Right.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangular packed storage used in previous
!&gt;                 call to SSPTRD;
!&gt;          = 'L': Lower triangular packed storage used in previous
!&gt;                 call to SSPTRD.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q;
!&gt;          = 'T':  Transpose, apply Q**T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension
!&gt;                               (M*(M+1)/2) if SIDE = 'L'
!&gt;                               (N*(N+1)/2) if SIDE = 'R'
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by SSPTRD.  AP is modified by the routine but
!&gt;          restored on exit.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (M-1) if SIDE = 'L'
!&gt;                                     or (N-1) if SIDE = 'R'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by SSPTRD.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**T*C or C*Q**T or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension
!&gt;                                   (N) if SIDE = 'L'
!&gt;                                   (M) if SIDE = 'R'
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zupmtr (character side, character uplo, character trans, integer m, integer n, complex*16, dimension( * ) ap, complex*16, dimension( * ) tau, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZUPMTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUPMTR overwrites the general complex M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'C':      Q**H * C       C * Q**H
!&gt;
!&gt; where Q is a complex unitary matrix of order nq, with nq = m if
!&gt; SIDE = 'L' and nq = n if SIDE = 'R'. Q is defined as the product of
!&gt; nq-1 elementary reflectors, as returned by ZHPTRD using packed
!&gt; storage:
!&gt;
!&gt; if UPLO = 'U', Q = H(nq-1) . . . H(2) H(1);
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(nq-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left;
!&gt;          = 'R': apply Q or Q**H from the Right.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangular packed storage used in previous
!&gt;                 call to ZHPTRD;
!&gt;          = 'L': Lower triangular packed storage used in previous
!&gt;                 call to ZHPTRD.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q;
!&gt;          = 'C':  Conjugate transpose, apply Q**H.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension
!&gt;                               (M*(M+1)/2) if SIDE = 'L'
!&gt;                               (N*(N+1)/2) if SIDE = 'R'
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by ZHPTRD.  AP is modified by the routine but
!&gt;          restored on exit.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (M-1) if SIDE = 'L'
!&gt;                                     or (N-1) if SIDE = 'R'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by ZHPTRD.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**H*C or C*Q**H or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension
!&gt;                                   (N) if SIDE = 'L'
!&gt;                                   (M) if SIDE = 'R'
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
