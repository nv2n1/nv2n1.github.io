---
title: "larzb(3)"
name: "larzb"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larzb/"
description: "larzb – larzb: apply block reflector"
---

<p>larzb – larzb: apply block reflector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarzb (side, trans, direct, storev, m, n, k, l, v, ldv, t, ldt, c, ldc, work, ldwork) CLARZB applies a block reflector or its conjugate-transpose to a general matrix. subroutine dlarzb (side, trans, direct, storev, m, n, k, l, v, ldv, t, ldt, c, ldc, work, ldwork) DLARZB applies a block reflector or its transpose to a general matrix. subroutine slarzb (side, trans, direct, storev, m, n, k, l, v, ldv, t, ldt, c, ldc, work, ldwork) SLARZB applies a block reflector or its transpose to a general matrix. subroutine zlarzb (side, trans, direct, storev, m, n, k, l, v, ldv, t, ldt, c, ldc, work, ldwork) ZLARZB applies a block reflector or its conjugate-transpose to a general matrix.</p> <h2>Function Documentation</h2> <h3>subroutine clarzb (character side, character trans, character direct, character storev, integer m, integer n, integer k, integer l, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>CLARZB</b> applies a block reflector or its conjugate-transpose to a general matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARZB applies a complex block reflector H or its transpose H**H
!&gt; to a complex distributed M-by-N  C from the left or the right.
!&gt;
!&gt; Currently, only STOREV = 'R' and DIRECT = 'B' are supported.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply H or H**H from the Left
!&gt;          = 'R': apply H or H**H from the Right
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': apply H (No transpose)
!&gt;          = 'C': apply H**H (Conjugate transpose)
!&gt; </pre>
<p><i>DIRECT</i></p>

<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Indicates how H is formed from a product of elementary
!&gt;          reflectors
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward, not supported yet)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Indicates how the vectors which define the elementary
!&gt;          reflectors are stored:
!&gt;          = 'C': Columnwise                        (not supported yet)
!&gt;          = 'R': Rowwise
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the matrix T (= the number of elementary
!&gt;          reflectors whose product defines the block reflector).
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of columns of the matrix V containing the
!&gt;          meaningful part of the Householder reflectors.
!&gt;          If SIDE = 'L', M &gt;= L &gt;= 0, if SIDE = 'R', N &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,NV).
!&gt;          If STOREV = 'C', NV = K; if STOREV = 'R', NV = L.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C', LDV &gt;= L; if STOREV = 'R', LDV &gt;= K.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,K)
!&gt;          The triangular K-by-K matrix T in the representation of the
!&gt;          block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by H*C or H**H*C or C*H or C*H**H.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (LDWORK,K)
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          If SIDE = 'L', LDWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LDWORK &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt; </pre> <h3>subroutine dlarzb (character side, character trans, character direct, character storev, integer m, integer n, integer k, integer l, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>DLARZB</b> applies a block reflector or its transpose to a general matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARZB applies a real block reflector H or its transpose H**T to
!&gt; a real distributed M-by-N  C from the left or the right.
!&gt;
!&gt; Currently, only STOREV = 'R' and DIRECT = 'B' are supported.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply H or H**T from the Left
!&gt;          = 'R': apply H or H**T from the Right
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': apply H (No transpose)
!&gt;          = 'C': apply H**T (Transpose)
!&gt; </pre>
<p><i>DIRECT</i></p>

<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Indicates how H is formed from a product of elementary
!&gt;          reflectors
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward, not supported yet)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Indicates how the vectors which define the elementary
!&gt;          reflectors are stored:
!&gt;          = 'C': Columnwise                        (not supported yet)
!&gt;          = 'R': Rowwise
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the matrix T (= the number of elementary
!&gt;          reflectors whose product defines the block reflector).
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of columns of the matrix V containing the
!&gt;          meaningful part of the Householder reflectors.
!&gt;          If SIDE = 'L', M &gt;= L &gt;= 0, if SIDE = 'R', N &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,NV).
!&gt;          If STOREV = 'C', NV = K; if STOREV = 'R', NV = L.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C', LDV &gt;= L; if STOREV = 'R', LDV &gt;= K.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,K)
!&gt;          The triangular K-by-K matrix T in the representation of the
!&gt;          block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by H*C or H**T*C or C*H or C*H**T.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LDWORK,K)
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          If SIDE = 'L', LDWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LDWORK &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt; </pre> <h3>subroutine slarzb (character side, character trans, character direct, character storev, integer m, integer n, integer k, integer l, real, dimension( ldv, * ) v, integer ldv, real, dimension( ldt, * ) t, integer ldt, real, dimension( ldc, * ) c, integer ldc, real, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>SLARZB</b> applies a block reflector or its transpose to a general matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARZB applies a real block reflector H or its transpose H**T to
!&gt; a real distributed M-by-N  C from the left or the right.
!&gt;
!&gt; Currently, only STOREV = 'R' and DIRECT = 'B' are supported.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply H or H**T from the Left
!&gt;          = 'R': apply H or H**T from the Right
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': apply H (No transpose)
!&gt;          = 'C': apply H**T (Transpose)
!&gt; </pre>
<p><i>DIRECT</i></p>

<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Indicates how H is formed from a product of elementary
!&gt;          reflectors
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward, not supported yet)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Indicates how the vectors which define the elementary
!&gt;          reflectors are stored:
!&gt;          = 'C': Columnwise                        (not supported yet)
!&gt;          = 'R': Rowwise
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the matrix T (= the number of elementary
!&gt;          reflectors whose product defines the block reflector).
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of columns of the matrix V containing the
!&gt;          meaningful part of the Householder reflectors.
!&gt;          If SIDE = 'L', M &gt;= L &gt;= 0, if SIDE = 'R', N &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,NV).
!&gt;          If STOREV = 'C', NV = K; if STOREV = 'R', NV = L.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C', LDV &gt;= L; if STOREV = 'R', LDV &gt;= K.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,K)
!&gt;          The triangular K-by-K matrix T in the representation of the
!&gt;          block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by H*C or H**T*C or C*H or C*H**T.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LDWORK,K)
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          If SIDE = 'L', LDWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LDWORK &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt; </pre> <h3>subroutine zlarzb (character side, character trans, character direct, character storev, integer m, integer n, integer k, integer l, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>ZLARZB</b> applies a block reflector or its conjugate-transpose to a general matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARZB applies a complex block reflector H or its transpose H**H
!&gt; to a complex distributed M-by-N  C from the left or the right.
!&gt;
!&gt; Currently, only STOREV = 'R' and DIRECT = 'B' are supported.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply H or H**H from the Left
!&gt;          = 'R': apply H or H**H from the Right
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': apply H (No transpose)
!&gt;          = 'C': apply H**H (Conjugate transpose)
!&gt; </pre>
<p><i>DIRECT</i></p>

<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Indicates how H is formed from a product of elementary
!&gt;          reflectors
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward, not supported yet)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Indicates how the vectors which define the elementary
!&gt;          reflectors are stored:
!&gt;          = 'C': Columnwise                        (not supported yet)
!&gt;          = 'R': Rowwise
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the matrix T (= the number of elementary
!&gt;          reflectors whose product defines the block reflector).
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of columns of the matrix V containing the
!&gt;          meaningful part of the Householder reflectors.
!&gt;          If SIDE = 'L', M &gt;= L &gt;= 0, if SIDE = 'R', N &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,NV).
!&gt;          If STOREV = 'C', NV = K; if STOREV = 'R', NV = L.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C', LDV &gt;= L; if STOREV = 'R', LDV &gt;= K.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,K)
!&gt;          The triangular K-by-K matrix T in the representation of the
!&gt;          block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by H*C or H**H*C or C*H or C*H**H.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (LDWORK,K)
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          If SIDE = 'L', LDWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LDWORK &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
