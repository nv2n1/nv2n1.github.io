---
title: "tprfb(3)"
name: "tprfb"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tprfb/"
description: "tprfb – tprfb: applies Q (like larfb)"
---

<p>tprfb – tprfb: applies Q (like larfb)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctprfb (side, trans, direct, storev, m, n, k, l, v, ldv, t, ldt, a, lda, b, ldb, work, ldwork) CTPRFB applies a complex triangular-pentagonal"blockreflectortoacomplexmatrix,whichiscomposedoftwoblocks. subroutine dtprfb (side, trans, direct, storev, m, n, k, l, v, ldv, t, ldt, a, lda, b, ldb, work, ldwork) DTPRFB applies a real triangular-pentagonal"blockreflectortoarealmatrix,whichiscomposedoftwoblocks. subroutine stprfb (side, trans, direct, storev, m, n, k, l, v, ldv, t, ldt, a, lda, b, ldb, work, ldwork) STPRFB applies a real triangular-pentagonal"blockreflectortoarealmatrix,whichiscomposedoftwoblocks. subroutine ztprfb (side, trans, direct, storev, m, n, k, l, v, ldv, t, ldt, a, lda, b, ldb, work, ldwork) ZTPRFB applies a complex triangular-pentagonal"blockreflectortoacomplexmatrix,whichiscomposedoftwoblocks.</p> <h2>Function Documentation</h2> <h3>subroutine ctprfb (character side, character trans, character direct, character storev, integer m, integer n, integer k, integer l, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>CTPRFB</b> applies a complex &quot;triangular-pentagonal&quot; block reflector to a complex matrix, which is composed of two blocks.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPRFB applies a complex  block reflector H or its
!&gt; conjugate transpose H**H to a complex matrix C, which is composed of two
!&gt; blocks A and B, either from the left or right.
!&gt;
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
!&gt;          = 'C': Columns
!&gt;          = 'R': Rows
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the matrix T, i.e. the number of elementary
!&gt;          reflectors whose product defines the block reflector.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The order of the trapezoidal part of V.
!&gt;          K &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension
!&gt;                                (LDV,K) if STOREV = 'C'
!&gt;                                (LDV,M) if STOREV = 'R' and SIDE = 'L'
!&gt;                                (LDV,N) if STOREV = 'R' and SIDE = 'R'
!&gt;          The pentagonal matrix V, which contains the elementary reflectors
!&gt;          H(1), H(2), ..., H(K).  See Further Details.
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
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension
!&gt;          (LDA,N) if SIDE = 'L' or (LDA,K) if SIDE = 'R'
!&gt;          On entry, the K-by-N or M-by-K matrix A.
!&gt;          On exit, A is overwritten by the corresponding block of
!&gt;          H*C or H**H*C or C*H or C*H**H.  See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDA &gt;= max(1,K);
!&gt;          If SIDE = 'R', LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the M-by-N matrix B.
!&gt;          On exit, B is overwritten by the corresponding block of
!&gt;          H*C or H**H*C or C*H or C*H**H.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.
!&gt;          LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension
!&gt;          (LDWORK,N) if SIDE = 'L',
!&gt;          (LDWORK,K) if SIDE = 'R'.
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          If SIDE = 'L', LDWORK &gt;= K;
!&gt;          if SIDE = 'R', LDWORK &gt;= M.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix C is a composite matrix formed from blocks A and B.
!&gt;  The block B is of size M-by-N; if SIDE = 'R', A is of size M-by-K,
!&gt;  and if SIDE = 'L', A is of size K-by-N.
!&gt;
!&gt;  If SIDE = 'R' and DIRECT = 'F', C = [A B].
!&gt;
!&gt;  If SIDE = 'L' and DIRECT = 'F', C = [A]
!&gt;                                      [B].
!&gt;
!&gt;  If SIDE = 'R' and DIRECT = 'B', C = [B A].
!&gt;
!&gt;  If SIDE = 'L' and DIRECT = 'B', C = [B]
!&gt;                                      [A].
!&gt;
!&gt;  The pentagonal matrix V is composed of a rectangular block V1 and a
!&gt;  trapezoidal block V2.  The size of the trapezoidal block is determined by
!&gt;  the parameter L, where 0&lt;=L&lt;=K.  If L=K, the V2 block of V is triangular;
!&gt;  if L=0, there is no trapezoidal block, thus V = V1 is rectangular.
!&gt;
!&gt;  If DIRECT = 'F' and STOREV = 'C':  V = [V1]
!&gt;                                         [V2]
!&gt;     - V2 is upper trapezoidal (first L rows of K-by-K upper triangular)
!&gt;
!&gt;  If DIRECT = 'F' and STOREV = 'R':  V = [V1 V2]
!&gt;
!&gt;     - V2 is lower trapezoidal (first L columns of K-by-K lower triangular)
!&gt;
!&gt;  If DIRECT = 'B' and STOREV = 'C':  V = [V2]
!&gt;                                         [V1]
!&gt;     - V2 is lower trapezoidal (last L rows of K-by-K lower triangular)
!&gt;
!&gt;  If DIRECT = 'B' and STOREV = 'R':  V = [V2 V1]
!&gt;
!&gt;     - V2 is upper trapezoidal (last L columns of K-by-K upper triangular)
!&gt;
!&gt;  If STOREV = 'C' and SIDE = 'L', V is M-by-K with V2 L-by-K.
!&gt;
!&gt;  If STOREV = 'C' and SIDE = 'R', V is N-by-K with V2 L-by-K.
!&gt;
!&gt;  If STOREV = 'R' and SIDE = 'L', V is K-by-M with V2 K-by-L.
!&gt;
!&gt;  If STOREV = 'R' and SIDE = 'R', V is K-by-N with V2 K-by-L.
!&gt; </pre> <h3>subroutine dtprfb (character side, character trans, character direct, character storev, integer m, integer n, integer k, integer l, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>DTPRFB</b> applies a real &quot;triangular-pentagonal&quot; block reflector to a real matrix, which is composed of two blocks.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPRFB applies a real  block reflector H or its
!&gt; transpose H**T to a real matrix C, which is composed of two
!&gt; blocks A and B, either from the left or right.
!&gt;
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
!&gt;          = 'C': Columns
!&gt;          = 'R': Rows
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the matrix T, i.e. the number of elementary
!&gt;          reflectors whose product defines the block reflector.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The order of the trapezoidal part of V.
!&gt;          K &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension
!&gt;                                (LDV,K) if STOREV = 'C'
!&gt;                                (LDV,M) if STOREV = 'R' and SIDE = 'L'
!&gt;                                (LDV,N) if STOREV = 'R' and SIDE = 'R'
!&gt;          The pentagonal matrix V, which contains the elementary reflectors
!&gt;          H(1), H(2), ..., H(K).  See Further Details.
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
!&gt;          The triangular K-by-K matrix T in the representation of the
!&gt;          block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension
!&gt;          (LDA,N) if SIDE = 'L' or (LDA,K) if SIDE = 'R'
!&gt;          On entry, the K-by-N or M-by-K matrix A.
!&gt;          On exit, A is overwritten by the corresponding block of
!&gt;          H*C or H**T*C or C*H or C*H**T.  See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDA &gt;= max(1,K);
!&gt;          If SIDE = 'R', LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the M-by-N matrix B.
!&gt;          On exit, B is overwritten by the corresponding block of
!&gt;          H*C or H**T*C or C*H or C*H**T.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.
!&gt;          LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension
!&gt;          (LDWORK,N) if SIDE = 'L',
!&gt;          (LDWORK,K) if SIDE = 'R'.
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          If SIDE = 'L', LDWORK &gt;= K;
!&gt;          if SIDE = 'R', LDWORK &gt;= M.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix C is a composite matrix formed from blocks A and B.
!&gt;  The block B is of size M-by-N; if SIDE = 'R', A is of size M-by-K,
!&gt;  and if SIDE = 'L', A is of size K-by-N.
!&gt;
!&gt;  If SIDE = 'R' and DIRECT = 'F', C = [A B].
!&gt;
!&gt;  If SIDE = 'L' and DIRECT = 'F', C = [A]
!&gt;                                      [B].
!&gt;
!&gt;  If SIDE = 'R' and DIRECT = 'B', C = [B A].
!&gt;
!&gt;  If SIDE = 'L' and DIRECT = 'B', C = [B]
!&gt;                                      [A].
!&gt;
!&gt;  The pentagonal matrix V is composed of a rectangular block V1 and a
!&gt;  trapezoidal block V2.  The size of the trapezoidal block is determined by
!&gt;  the parameter L, where 0&lt;=L&lt;=K.  If L=K, the V2 block of V is triangular;
!&gt;  if L=0, there is no trapezoidal block, thus V = V1 is rectangular.
!&gt;
!&gt;  If DIRECT = 'F' and STOREV = 'C':  V = [V1]
!&gt;                                         [V2]
!&gt;     - V2 is upper trapezoidal (first L rows of K-by-K upper triangular)
!&gt;
!&gt;  If DIRECT = 'F' and STOREV = 'R':  V = [V1 V2]
!&gt;
!&gt;     - V2 is lower trapezoidal (first L columns of K-by-K lower triangular)
!&gt;
!&gt;  If DIRECT = 'B' and STOREV = 'C':  V = [V2]
!&gt;                                         [V1]
!&gt;     - V2 is lower trapezoidal (last L rows of K-by-K lower triangular)
!&gt;
!&gt;  If DIRECT = 'B' and STOREV = 'R':  V = [V2 V1]
!&gt;
!&gt;     - V2 is upper trapezoidal (last L columns of K-by-K upper triangular)
!&gt;
!&gt;  If STOREV = 'C' and SIDE = 'L', V is M-by-K with V2 L-by-K.
!&gt;
!&gt;  If STOREV = 'C' and SIDE = 'R', V is N-by-K with V2 L-by-K.
!&gt;
!&gt;  If STOREV = 'R' and SIDE = 'L', V is K-by-M with V2 K-by-L.
!&gt;
!&gt;  If STOREV = 'R' and SIDE = 'R', V is K-by-N with V2 K-by-L.
!&gt; </pre> <h3>subroutine stprfb (character side, character trans, character direct, character storev, integer m, integer n, integer k, integer l, real, dimension( ldv, * ) v, integer ldv, real, dimension( ldt, * ) t, integer ldt, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>STPRFB</b> applies a real &quot;triangular-pentagonal&quot; block reflector to a real matrix, which is composed of two blocks.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPRFB applies a real  block reflector H or its
!&gt; transpose H**T to a real matrix C, which is composed of two
!&gt; blocks A and B, either from the left or right.
!&gt;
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
!&gt;          = 'C': Columns
!&gt;          = 'R': Rows
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the matrix T, i.e. the number of elementary
!&gt;          reflectors whose product defines the block reflector.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The order of the trapezoidal part of V.
!&gt;          K &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension
!&gt;                                (LDV,K) if STOREV = 'C'
!&gt;                                (LDV,M) if STOREV = 'R' and SIDE = 'L'
!&gt;                                (LDV,N) if STOREV = 'R' and SIDE = 'R'
!&gt;          The pentagonal matrix V, which contains the elementary reflectors
!&gt;          H(1), H(2), ..., H(K).  See Further Details.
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
!&gt;          The triangular K-by-K matrix T in the representation of the
!&gt;          block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension
!&gt;          (LDA,N) if SIDE = 'L' or (LDA,K) if SIDE = 'R'
!&gt;          On entry, the K-by-N or M-by-K matrix A.
!&gt;          On exit, A is overwritten by the corresponding block of
!&gt;          H*C or H**T*C or C*H or C*H**T.  See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDA &gt;= max(1,K);
!&gt;          If SIDE = 'R', LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the M-by-N matrix B.
!&gt;          On exit, B is overwritten by the corresponding block of
!&gt;          H*C or H**T*C or C*H or C*H**T.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.
!&gt;          LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension
!&gt;          (LDWORK,N) if SIDE = 'L',
!&gt;          (LDWORK,K) if SIDE = 'R'.
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          If SIDE = 'L', LDWORK &gt;= K;
!&gt;          if SIDE = 'R', LDWORK &gt;= M.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix C is a composite matrix formed from blocks A and B.
!&gt;  The block B is of size M-by-N; if SIDE = 'R', A is of size M-by-K,
!&gt;  and if SIDE = 'L', A is of size K-by-N.
!&gt;
!&gt;  If SIDE = 'R' and DIRECT = 'F', C = [A B].
!&gt;
!&gt;  If SIDE = 'L' and DIRECT = 'F', C = [A]
!&gt;                                      [B].
!&gt;
!&gt;  If SIDE = 'R' and DIRECT = 'B', C = [B A].
!&gt;
!&gt;  If SIDE = 'L' and DIRECT = 'B', C = [B]
!&gt;                                      [A].
!&gt;
!&gt;  The pentagonal matrix V is composed of a rectangular block V1 and a
!&gt;  trapezoidal block V2.  The size of the trapezoidal block is determined by
!&gt;  the parameter L, where 0&lt;=L&lt;=K.  If L=K, the V2 block of V is triangular;
!&gt;  if L=0, there is no trapezoidal block, thus V = V1 is rectangular.
!&gt;
!&gt;  If DIRECT = 'F' and STOREV = 'C':  V = [V1]
!&gt;                                         [V2]
!&gt;     - V2 is upper trapezoidal (first L rows of K-by-K upper triangular)
!&gt;
!&gt;  If DIRECT = 'F' and STOREV = 'R':  V = [V1 V2]
!&gt;
!&gt;     - V2 is lower trapezoidal (first L columns of K-by-K lower triangular)
!&gt;
!&gt;  If DIRECT = 'B' and STOREV = 'C':  V = [V2]
!&gt;                                         [V1]
!&gt;     - V2 is lower trapezoidal (last L rows of K-by-K lower triangular)
!&gt;
!&gt;  If DIRECT = 'B' and STOREV = 'R':  V = [V2 V1]
!&gt;
!&gt;     - V2 is upper trapezoidal (last L columns of K-by-K upper triangular)
!&gt;
!&gt;  If STOREV = 'C' and SIDE = 'L', V is M-by-K with V2 L-by-K.
!&gt;
!&gt;  If STOREV = 'C' and SIDE = 'R', V is N-by-K with V2 L-by-K.
!&gt;
!&gt;  If STOREV = 'R' and SIDE = 'L', V is K-by-M with V2 K-by-L.
!&gt;
!&gt;  If STOREV = 'R' and SIDE = 'R', V is K-by-N with V2 K-by-L.
!&gt; </pre> <h3>subroutine ztprfb (character side, character trans, character direct, character storev, integer m, integer n, integer k, integer l, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>ZTPRFB</b> applies a complex &quot;triangular-pentagonal&quot; block reflector to a complex matrix, which is composed of two blocks.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPRFB applies a complex  block reflector H or its
!&gt; conjugate transpose H**H to a complex matrix C, which is composed of two
!&gt; blocks A and B, either from the left or right.
!&gt;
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
!&gt;          = 'C': Columns
!&gt;          = 'R': Rows
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the matrix T, i.e. the number of elementary
!&gt;          reflectors whose product defines the block reflector.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The order of the trapezoidal part of V.
!&gt;          K &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension
!&gt;                                (LDV,K) if STOREV = 'C'
!&gt;                                (LDV,M) if STOREV = 'R' and SIDE = 'L'
!&gt;                                (LDV,N) if STOREV = 'R' and SIDE = 'R'
!&gt;          The pentagonal matrix V, which contains the elementary reflectors
!&gt;          H(1), H(2), ..., H(K).  See Further Details.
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
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension
!&gt;          (LDA,N) if SIDE = 'L' or (LDA,K) if SIDE = 'R'
!&gt;          On entry, the K-by-N or M-by-K matrix A.
!&gt;          On exit, A is overwritten by the corresponding block of
!&gt;          H*C or H**H*C or C*H or C*H**H.  See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDA &gt;= max(1,K);
!&gt;          If SIDE = 'R', LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the M-by-N matrix B.
!&gt;          On exit, B is overwritten by the corresponding block of
!&gt;          H*C or H**H*C or C*H or C*H**H.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.
!&gt;          LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension
!&gt;          (LDWORK,N) if SIDE = 'L',
!&gt;          (LDWORK,K) if SIDE = 'R'.
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          If SIDE = 'L', LDWORK &gt;= K;
!&gt;          if SIDE = 'R', LDWORK &gt;= M.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix C is a composite matrix formed from blocks A and B.
!&gt;  The block B is of size M-by-N; if SIDE = 'R', A is of size M-by-K,
!&gt;  and if SIDE = 'L', A is of size K-by-N.
!&gt;
!&gt;  If SIDE = 'R' and DIRECT = 'F', C = [A B].
!&gt;
!&gt;  If SIDE = 'L' and DIRECT = 'F', C = [A]
!&gt;                                      [B].
!&gt;
!&gt;  If SIDE = 'R' and DIRECT = 'B', C = [B A].
!&gt;
!&gt;  If SIDE = 'L' and DIRECT = 'B', C = [B]
!&gt;                                      [A].
!&gt;
!&gt;  The pentagonal matrix V is composed of a rectangular block V1 and a
!&gt;  trapezoidal block V2.  The size of the trapezoidal block is determined by
!&gt;  the parameter L, where 0&lt;=L&lt;=K.  If L=K, the V2 block of V is triangular;
!&gt;  if L=0, there is no trapezoidal block, thus V = V1 is rectangular.
!&gt;
!&gt;  If DIRECT = 'F' and STOREV = 'C':  V = [V1]
!&gt;                                         [V2]
!&gt;     - V2 is upper trapezoidal (first L rows of K-by-K upper triangular)
!&gt;
!&gt;  If DIRECT = 'F' and STOREV = 'R':  V = [V1 V2]
!&gt;
!&gt;     - V2 is lower trapezoidal (first L columns of K-by-K lower triangular)
!&gt;
!&gt;  If DIRECT = 'B' and STOREV = 'C':  V = [V2]
!&gt;                                         [V1]
!&gt;     - V2 is lower trapezoidal (last L rows of K-by-K lower triangular)
!&gt;
!&gt;  If DIRECT = 'B' and STOREV = 'R':  V = [V2 V1]
!&gt;
!&gt;     - V2 is upper trapezoidal (last L columns of K-by-K upper triangular)
!&gt;
!&gt;  If STOREV = 'C' and SIDE = 'L', V is M-by-K with V2 L-by-K.
!&gt;
!&gt;  If STOREV = 'C' and SIDE = 'R', V is N-by-K with V2 L-by-K.
!&gt;
!&gt;  If STOREV = 'R' and SIDE = 'L', V is K-by-M with V2 K-by-L.
!&gt;
!&gt;  If STOREV = 'R' and SIDE = 'R', V is K-by-N with V2 K-by-L.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
