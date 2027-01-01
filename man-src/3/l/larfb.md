---
title: "larfb(3)"
name: "larfb"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larfb/"
description: "larfb – larfb: apply block Householder reflector"
---

<p>larfb – larfb: apply block Householder reflector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarfb (side, trans, direct, storev, m, n, k, v, ldv, t, ldt, c, ldc, work, ldwork) CLARFB applies a block reflector or its conjugate-transpose to a general rectangular matrix. subroutine dlarfb (side, trans, direct, storev, m, n, k, v, ldv, t, ldt, c, ldc, work, ldwork) DLARFB applies a block reflector or its transpose to a general rectangular matrix. subroutine slarfb (side, trans, direct, storev, m, n, k, v, ldv, t, ldt, c, ldc, work, ldwork) SLARFB applies a block reflector or its transpose to a general rectangular matrix. subroutine zlarfb (side, trans, direct, storev, m, n, k, v, ldv, t, ldt, c, ldc, work, ldwork) ZLARFB applies a block reflector or its conjugate-transpose to a general rectangular matrix.</p> <h2>Function Documentation</h2> <h3>subroutine clarfb (character side, character trans, character direct, character storev, integer m, integer n, integer k, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>CLARFB</b> applies a block reflector or its conjugate-transpose to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARFB applies a complex block reflector H or its transpose H**H to a
!&gt; complex M-by-N matrix C, from either the left or the right.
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
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Indicates how the vectors which define the elementary
!&gt;          reflectors are stored:
!&gt;          = 'C': Columnwise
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
!&gt;          If SIDE = 'L', M &gt;= K &gt;= 0;
!&gt;          if SIDE = 'R', N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension
!&gt;                                (LDV,K) if STOREV = 'C'
!&gt;                                (LDV,M) if STOREV = 'R' and SIDE = 'L'
!&gt;                                (LDV,N) if STOREV = 'R' and SIDE = 'R'
!&gt;          The matrix V. See Further Details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C' and SIDE = 'L', LDV &gt;= max(1,M);
!&gt;          if STOREV = 'C' and SIDE = 'R', LDV &gt;= max(1,N);
!&gt;          if STOREV = 'R', LDV &gt;= K.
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The shape of the matrix V and the storage of the vectors which define
!&gt;  the H(i) is best illustrated by the following example with n = 5 and
!&gt;  k = 3. The triangular part of V (including its diagonal) is not
!&gt;  referenced.
!&gt;
!&gt;  DIRECT = 'F' and STOREV = 'C':         DIRECT = 'F' and STOREV = 'R':
!&gt;
!&gt;               V = (  1       )                 V = (  1 v1 v1 v1 v1 )
!&gt;                   ( v1  1    )                     (     1 v2 v2 v2 )
!&gt;                   ( v1 v2  1 )                     (        1 v3 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;
!&gt;  DIRECT = 'B' and STOREV = 'C':         DIRECT = 'B' and STOREV = 'R':
!&gt;
!&gt;               V = ( v1 v2 v3 )                 V = ( v1 v1  1       )
!&gt;                   ( v1 v2 v3 )                     ( v2 v2 v2  1    )
!&gt;                   (  1 v2 v3 )                     ( v3 v3 v3 v3  1 )
!&gt;                   (     1 v3 )
!&gt;                   (        1 )
!&gt; </pre> <h3>subroutine dlarfb (character side, character trans, character direct, character storev, integer m, integer n, integer k, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>DLARFB</b> applies a block reflector or its transpose to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARFB applies a real block reflector H or its transpose H**T to a
!&gt; real m by n matrix C, from either the left or the right.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply H or H**T from the Left
!&gt;          = 'R': apply H or H**T from the Right
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': apply H (No transpose)
!&gt;          = 'T': apply H**T (Transpose)
!&gt; </pre>
<p><i>DIRECT</i></p>

<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Indicates how H is formed from a product of elementary
!&gt;          reflectors
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Indicates how the vectors which define the elementary
!&gt;          reflectors are stored:
!&gt;          = 'C': Columnwise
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
!&gt;          If SIDE = 'L', M &gt;= K &gt;= 0;
!&gt;          if SIDE = 'R', N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension
!&gt;                                (LDV,K) if STOREV = 'C'
!&gt;                                (LDV,M) if STOREV = 'R' and SIDE = 'L'
!&gt;                                (LDV,N) if STOREV = 'R' and SIDE = 'R'
!&gt;          The matrix V. See Further Details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C' and SIDE = 'L', LDV &gt;= max(1,M);
!&gt;          if STOREV = 'C' and SIDE = 'R', LDV &gt;= max(1,N);
!&gt;          if STOREV = 'R', LDV &gt;= K.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,K)
!&gt;          The triangular k by k matrix T in the representation of the
!&gt;          block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC,N)
!&gt;          On entry, the m by n matrix C.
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The shape of the matrix V and the storage of the vectors which define
!&gt;  the H(i) is best illustrated by the following example with n = 5 and
!&gt;  k = 3. The triangular part of V (including its diagonal) is not
!&gt;  referenced.
!&gt;
!&gt;  DIRECT = 'F' and STOREV = 'C':         DIRECT = 'F' and STOREV = 'R':
!&gt;
!&gt;               V = (  1       )                 V = (  1 v1 v1 v1 v1 )
!&gt;                   ( v1  1    )                     (     1 v2 v2 v2 )
!&gt;                   ( v1 v2  1 )                     (        1 v3 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;
!&gt;  DIRECT = 'B' and STOREV = 'C':         DIRECT = 'B' and STOREV = 'R':
!&gt;
!&gt;               V = ( v1 v2 v3 )                 V = ( v1 v1  1       )
!&gt;                   ( v1 v2 v3 )                     ( v2 v2 v2  1    )
!&gt;                   (  1 v2 v3 )                     ( v3 v3 v3 v3  1 )
!&gt;                   (     1 v3 )
!&gt;                   (        1 )
!&gt; </pre> <h3>subroutine slarfb (character side, character trans, character direct, character storev, integer m, integer n, integer k, real, dimension( ldv, * ) v, integer ldv, real, dimension( ldt, * ) t, integer ldt, real, dimension( ldc, * ) c, integer ldc, real, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>SLARFB</b> applies a block reflector or its transpose to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARFB applies a real block reflector H or its transpose H**T to a
!&gt; real m by n matrix C, from either the left or the right.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply H or H**T from the Left
!&gt;          = 'R': apply H or H**T from the Right
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': apply H (No transpose)
!&gt;          = 'T': apply H**T (Transpose)
!&gt; </pre>
<p><i>DIRECT</i></p>

<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Indicates how H is formed from a product of elementary
!&gt;          reflectors
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Indicates how the vectors which define the elementary
!&gt;          reflectors are stored:
!&gt;          = 'C': Columnwise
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
!&gt;          If SIDE = 'L', M &gt;= K &gt;= 0;
!&gt;          if SIDE = 'R', N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension
!&gt;                                (LDV,K) if STOREV = 'C'
!&gt;                                (LDV,M) if STOREV = 'R' and SIDE = 'L'
!&gt;                                (LDV,N) if STOREV = 'R' and SIDE = 'R'
!&gt;          The matrix V. See Further Details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C' and SIDE = 'L', LDV &gt;= max(1,M);
!&gt;          if STOREV = 'C' and SIDE = 'R', LDV &gt;= max(1,N);
!&gt;          if STOREV = 'R', LDV &gt;= K.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,K)
!&gt;          The triangular k by k matrix T in the representation of the
!&gt;          block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC,N)
!&gt;          On entry, the m by n matrix C.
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The shape of the matrix V and the storage of the vectors which define
!&gt;  the H(i) is best illustrated by the following example with n = 5 and
!&gt;  k = 3. The triangular part of V (including its diagonal) is not
!&gt;  referenced.
!&gt;
!&gt;  DIRECT = 'F' and STOREV = 'C':         DIRECT = 'F' and STOREV = 'R':
!&gt;
!&gt;               V = (  1       )                 V = (  1 v1 v1 v1 v1 )
!&gt;                   ( v1  1    )                     (     1 v2 v2 v2 )
!&gt;                   ( v1 v2  1 )                     (        1 v3 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;
!&gt;  DIRECT = 'B' and STOREV = 'C':         DIRECT = 'B' and STOREV = 'R':
!&gt;
!&gt;               V = ( v1 v2 v3 )                 V = ( v1 v1  1       )
!&gt;                   ( v1 v2 v3 )                     ( v2 v2 v2  1    )
!&gt;                   (  1 v2 v3 )                     ( v3 v3 v3 v3  1 )
!&gt;                   (     1 v3 )
!&gt;                   (        1 )
!&gt; </pre> <h3>subroutine zlarfb (character side, character trans, character direct, character storev, integer m, integer n, integer k, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>ZLARFB</b> applies a block reflector or its conjugate-transpose to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARFB applies a complex block reflector H or its transpose H**H to a
!&gt; complex M-by-N matrix C, from either the left or the right.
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
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Indicates how the vectors which define the elementary
!&gt;          reflectors are stored:
!&gt;          = 'C': Columnwise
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
!&gt;          If SIDE = 'L', M &gt;= K &gt;= 0;
!&gt;          if SIDE = 'R', N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension
!&gt;                                (LDV,K) if STOREV = 'C'
!&gt;                                (LDV,M) if STOREV = 'R' and SIDE = 'L'
!&gt;                                (LDV,N) if STOREV = 'R' and SIDE = 'R'
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C' and SIDE = 'L', LDV &gt;= max(1,M);
!&gt;          if STOREV = 'C' and SIDE = 'R', LDV &gt;= max(1,N);
!&gt;          if STOREV = 'R', LDV &gt;= K.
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The shape of the matrix V and the storage of the vectors which define
!&gt;  the H(i) is best illustrated by the following example with n = 5 and
!&gt;  k = 3. The triangular part of V (including its diagonal) is not
!&gt;  referenced.
!&gt;
!&gt;  DIRECT = 'F' and STOREV = 'C':         DIRECT = 'F' and STOREV = 'R':
!&gt;
!&gt;               V = (  1       )                 V = (  1 v1 v1 v1 v1 )
!&gt;                   ( v1  1    )                     (     1 v2 v2 v2 )
!&gt;                   ( v1 v2  1 )                     (        1 v3 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;
!&gt;  DIRECT = 'B' and STOREV = 'C':         DIRECT = 'B' and STOREV = 'R':
!&gt;
!&gt;               V = ( v1 v2 v3 )                 V = ( v1 v1  1       )
!&gt;                   ( v1 v2 v3 )                     ( v2 v2 v2  1    )
!&gt;                   (  1 v2 v3 )                     ( v3 v3 v3 v3  1 )
!&gt;                   (     1 v3 )
!&gt;                   (        1 )
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
