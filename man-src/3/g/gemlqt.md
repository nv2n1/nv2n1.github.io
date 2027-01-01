---
title: "gemlqt(3)"
name: "gemlqt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gemlqt/"
description: "gemlqt – gemlqt: multiply by Q from gelqt"
---

<p>gemlqt – gemlqt: multiply by Q from gelqt</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgemlqt (side, trans, m, n, k, mb, v, ldv, t, ldt, c, ldc, work, info) CGEMLQT subroutine dgemlqt (side, trans, m, n, k, mb, v, ldv, t, ldt, c, ldc, work, info) DGEMLQT subroutine sgemlqt (side, trans, m, n, k, mb, v, ldv, t, ldt, c, ldc, work, info) SGEMLQT subroutine zgemlqt (side, trans, m, n, k, mb, v, ldv, t, ldt, c, ldc, work, info) ZGEMLQT</p> <h2>Function Documentation</h2> <h3>subroutine cgemlqt (character side, character trans, integer m, integer n, integer k, integer mb, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work, integer info)</h3>
<p><b>CGEMLQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEMLQT overwrites the general complex M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q C            C Q
!&gt; TRANS = 'C':   Q**H C            C Q**H
!&gt;
!&gt; where Q is a complex unitary matrix defined as the product of K
!&gt; elementary reflectors:
!&gt;
!&gt;       Q = H(1) H(2) . . . H(K) = I - V T V**H
!&gt;
!&gt; generated using the compact WY representation as returned by CGELQT.
!&gt;
!&gt; Q is of order M if SIDE = 'L' and of order N  if SIDE = 'R'.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left;
!&gt;          = 'R': apply Q or Q**H from the Right.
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
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt;          If SIDE = 'L', M &gt;= K &gt;= 0;
!&gt;          if SIDE = 'R', N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size used for the storage of T.  K &gt;= MB &gt;= 1.
!&gt;          This must be the same value of MB used to generate T
!&gt;          in CGELQT.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension
!&gt;                               (LDV,M) if SIDE = 'L',
!&gt;                               (LDV,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          CGELQT in the first K rows of its array argument A.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,K)
!&gt;          The upper triangular factors of the block reflectors
!&gt;          as returned by CGELQT, stored as a MB-by-K matrix.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q C, Q**H C, C Q**H or C Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array. The dimension of
!&gt;          WORK is N*MB if SIDE = 'L', or  M*MB if SIDE = 'R'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgemlqt (character side, character trans, integer m, integer n, integer k, integer mb, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer info)</h3>
<p><b>DGEMLQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEMLQT overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q C            C Q
!&gt; TRANS = 'T':   Q**T C            C Q**T
!&gt;
!&gt; where Q is a real orthogonal matrix defined as the product of K
!&gt; elementary reflectors:
!&gt;
!&gt;       Q = H(1) H(2) . . . H(K) = I - V T V**T
!&gt;
!&gt; generated using the compact WY representation as returned by DGELQT.
!&gt;
!&gt; Q is of order M if SIDE = 'L' and of order N  if SIDE = 'R'.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**T from the Left;
!&gt;          = 'R': apply Q or Q**T from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q;
!&gt;          = 'C':  Transpose, apply Q**T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt;          If SIDE = 'L', M &gt;= K &gt;= 0;
!&gt;          if SIDE = 'R', N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size used for the storage of T.  K &gt;= MB &gt;= 1.
!&gt;          This must be the same value of MB used to generate T
!&gt;          in DGELQT.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension
!&gt;                               (LDV,M) if SIDE = 'L',
!&gt;                               (LDV,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          DGELQT in the first K rows of its array argument A.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.  LDV &gt;= max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,K)
!&gt;          The upper triangular factors of the block reflectors
!&gt;          as returned by DGELQT, stored as a MB-by-K matrix.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q C, Q**T C, C Q**T or C Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array. The dimension of
!&gt;          WORK is N*MB if SIDE = 'L', or  M*MB if SIDE = 'R'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgemlqt (character side, character trans, integer m, integer n, integer k, integer mb, real, dimension( ldv, * ) v, integer ldv, real, dimension( ldt, * ) t, integer ldt, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer info)</h3>
<p><b>SGEMLQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEMLQT overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q C            C Q
!&gt; TRANS = 'T':   Q**T C            C Q**T
!&gt;
!&gt; where Q is a real orthogonal matrix defined as the product of K
!&gt; elementary reflectors:
!&gt;
!&gt;       Q = H(1) H(2) . . . H(K) = I - V T V**T
!&gt;
!&gt; generated using the compact WY representation as returned by SGELQT.
!&gt;
!&gt; Q is of order M if SIDE = 'L' and of order N  if SIDE = 'R'.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**T from the Left;
!&gt;          = 'R': apply Q or Q**T from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q;
!&gt;          = 'C':  Transpose, apply Q**T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt;          If SIDE = 'L', M &gt;= K &gt;= 0;
!&gt;          if SIDE = 'R', N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size used for the storage of T.  K &gt;= MB &gt;= 1.
!&gt;          This must be the same value of MB used to generate T
!&gt;          in SGELQT.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension
!&gt;                               (LDV,M) if SIDE = 'L',
!&gt;                               (LDV,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          SGELQT in the first K rows of its array argument A.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,K)
!&gt;          The upper triangular factors of the block reflectors
!&gt;          as returned by SGELQT, stored as a MB-by-K matrix.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q C, Q**T C, C Q**T or C Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array. The dimension of
!&gt;          WORK is N*MB if SIDE = 'L', or  M*MB if SIDE = 'R'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgemlqt (character side, character trans, integer m, integer n, integer k, integer mb, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZGEMLQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEMLQT overwrites the general complex M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q C            C Q
!&gt; TRANS = 'C':   Q**H C            C Q**H
!&gt;
!&gt; where Q is a complex unitary matrix defined as the product of K
!&gt; elementary reflectors:
!&gt;
!&gt;       Q = H(1) H(2) . . . H(K) = I - V T V**H
!&gt;
!&gt; generated using the compact WY representation as returned by ZGELQT.
!&gt;
!&gt; Q is of order M if SIDE = 'L' and of order N  if SIDE = 'R'.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left;
!&gt;          = 'R': apply Q or Q**H from the Right.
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
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt;          If SIDE = 'L', M &gt;= K &gt;= 0;
!&gt;          if SIDE = 'R', N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size used for the storage of T.  K &gt;= MB &gt;= 1.
!&gt;          This must be the same value of MB used to generate T
!&gt;          in ZGELQT.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension
!&gt;                               (LDV,M) if SIDE = 'L',
!&gt;                               (LDV,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          ZGELQT in the first K rows of its array argument A.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,K)
!&gt;          The upper triangular factors of the block reflectors
!&gt;          as returned by ZGELQT, stored as a MB-by-K matrix.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q C, Q**H C, C Q**H or C Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array. The dimension of
!&gt;          WORK is N*MB if SIDE = 'L', or  M*MB if SIDE = 'R'.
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
