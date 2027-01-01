---
title: "tpmqrt(3)"
name: "tpmqrt"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmqrt/"
description: "tpmqrt – tpmqrt: applies Q"
---

<p>tpmqrt – tpmqrt: applies Q</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctpmqrt (side, trans, m, n, k, l, nb, v, ldv, t, ldt, a, lda, b, ldb, work, info) CTPMQRT subroutine dtpmqrt (side, trans, m, n, k, l, nb, v, ldv, t, ldt, a, lda, b, ldb, work, info) DTPMQRT subroutine stpmqrt (side, trans, m, n, k, l, nb, v, ldv, t, ldt, a, lda, b, ldb, work, info) STPMQRT subroutine ztpmqrt (side, trans, m, n, k, l, nb, v, ldv, t, ldt, a, lda, b, ldb, work, info) ZTPMQRT</p> <h2>Function Documentation</h2> <h3>subroutine ctpmqrt (character side, character trans, integer m, integer n, integer k, integer l, integer nb, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) work, integer info)</h3>
<p><b>CTPMQRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPMQRT applies a complex orthogonal matrix Q obtained from a
!&gt;  complex block reflector H to a general
!&gt; complex matrix C, which consists of two blocks A and B.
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
!&gt;          The number of rows of the matrix B. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The order of the trapezoidal part of V.
!&gt;          K &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The block size used for the storage of T.  K &gt;= NB &gt;= 1.
!&gt;          This must be the same value of NB used to generate T
!&gt;          in CTPQRT.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,K)
!&gt;          The i-th column must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          CTPQRT in B.  See Further Details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If SIDE = 'L', LDV &gt;= max(1,M);
!&gt;          if SIDE = 'R', LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,K)
!&gt;          The upper triangular factors of the block reflectors
!&gt;          as returned by CTPQRT, stored as a NB-by-K matrix.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension
!&gt;          (LDA,N) if SIDE = 'L' or
!&gt;          (LDA,K) if SIDE = 'R'
!&gt;          On entry, the K-by-N or M-by-K matrix A.
!&gt;          On exit, A is overwritten by the corresponding block of
!&gt;          Q*C or Q**H*C or C*Q or C*Q**H.  See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDC &gt;= max(1,K);
!&gt;          If SIDE = 'R', LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the M-by-N matrix B.
!&gt;          On exit, B is overwritten by the corresponding block of
!&gt;          Q*C or Q**H*C or C*Q or C*Q**H.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.
!&gt;          LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array. The dimension of WORK is
!&gt;           N*NB if SIDE = 'L', or  M*NB if SIDE = 'R'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The columns of the pentagonal matrix V contain the elementary reflectors
!&gt;  H(1), H(2), ..., H(K); V is composed of a rectangular block V1 and a
!&gt;  trapezoidal block V2:
!&gt;
!&gt;        V = [V1]
!&gt;            [V2].
!&gt;
!&gt;  The size of the trapezoidal block V2 is determined by the parameter L,
!&gt;  where 0 &lt;= L &lt;= K; V2 is upper trapezoidal, consisting of the first L
!&gt;  rows of a K-by-K upper triangular matrix.  If L=K, V2 is upper triangular;
!&gt;  if L=0, there is no trapezoidal block, hence V = V1 is rectangular.
!&gt;
!&gt;  If SIDE = 'L':  C = [A]  where A is K-by-N,  B is M-by-N and V is M-by-K.
!&gt;                      [B]
!&gt;
!&gt;  If SIDE = 'R':  C = [A B]  where A is M-by-K, B is M-by-N and V is N-by-K.
!&gt;
!&gt;  The complex orthogonal matrix Q is formed from V and T.
!&gt;
!&gt;  If TRANS='N' and SIDE='L', C is on exit replaced with Q * C.
!&gt;
!&gt;  If TRANS='C' and SIDE='L', C is on exit replaced with Q**H * C.
!&gt;
!&gt;  If TRANS='N' and SIDE='R', C is on exit replaced with C * Q.
!&gt;
!&gt;  If TRANS='C' and SIDE='R', C is on exit replaced with C * Q**H.
!&gt; </pre> <h3>subroutine dtpmqrt (character side, character trans, integer m, integer n, integer k, integer l, integer nb, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) work, integer info)</h3>
<p><b>DTPMQRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPMQRT applies a real orthogonal matrix Q obtained from a
!&gt;  real block reflector H to a general
!&gt; real matrix C, which consists of two blocks A and B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**T from the Left;
!&gt;          = 'R': apply Q or Q**T from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q;
!&gt;          = 'T':  Transpose, apply Q**T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The order of the trapezoidal part of V.
!&gt;          K &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The block size used for the storage of T.  K &gt;= NB &gt;= 1.
!&gt;          This must be the same value of NB used to generate T
!&gt;          in CTPQRT.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,K)
!&gt;          The i-th column must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          CTPQRT in B.  See Further Details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If SIDE = 'L', LDV &gt;= max(1,M);
!&gt;          if SIDE = 'R', LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,K)
!&gt;          The upper triangular factors of the block reflectors
!&gt;          as returned by CTPQRT, stored as a NB-by-K matrix.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension
!&gt;          (LDA,N) if SIDE = 'L' or
!&gt;          (LDA,K) if SIDE = 'R'
!&gt;          On entry, the K-by-N or M-by-K matrix A.
!&gt;          On exit, A is overwritten by the corresponding block of
!&gt;          Q*C or Q**T*C or C*Q or C*Q**T.  See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDC &gt;= max(1,K);
!&gt;          If SIDE = 'R', LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the M-by-N matrix B.
!&gt;          On exit, B is overwritten by the corresponding block of
!&gt;          Q*C or Q**T*C or C*Q or C*Q**T.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.
!&gt;          LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array. The dimension of WORK is
!&gt;           N*NB if SIDE = 'L', or  M*NB if SIDE = 'R'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The columns of the pentagonal matrix V contain the elementary reflectors
!&gt;  H(1), H(2), ..., H(K); V is composed of a rectangular block V1 and a
!&gt;  trapezoidal block V2:
!&gt;
!&gt;        V = [V1]
!&gt;            [V2].
!&gt;
!&gt;  The size of the trapezoidal block V2 is determined by the parameter L,
!&gt;  where 0 &lt;= L &lt;= K; V2 is upper trapezoidal, consisting of the first L
!&gt;  rows of a K-by-K upper triangular matrix.  If L=K, V2 is upper triangular;
!&gt;  if L=0, there is no trapezoidal block, hence V = V1 is rectangular.
!&gt;
!&gt;  If SIDE = 'L':  C = [A]  where A is K-by-N,  B is M-by-N and V is M-by-K.
!&gt;                      [B]
!&gt;
!&gt;  If SIDE = 'R':  C = [A B]  where A is M-by-K, B is M-by-N and V is N-by-K.
!&gt;
!&gt;  The real orthogonal matrix Q is formed from V and T.
!&gt;
!&gt;  If TRANS='N' and SIDE='L', C is on exit replaced with Q * C.
!&gt;
!&gt;  If TRANS='T' and SIDE='L', C is on exit replaced with Q**T * C.
!&gt;
!&gt;  If TRANS='N' and SIDE='R', C is on exit replaced with C * Q.
!&gt;
!&gt;  If TRANS='T' and SIDE='R', C is on exit replaced with C * Q**T.
!&gt; </pre> <h3>subroutine stpmqrt (character side, character trans, integer m, integer n, integer k, integer l, integer nb, real, dimension( ldv, * ) v, integer ldv, real, dimension( ldt, * ) t, integer ldt, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) work, integer info)</h3>
<p><b>STPMQRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPMQRT applies a real orthogonal matrix Q obtained from a
!&gt;  real block reflector H to a general
!&gt; real matrix C, which consists of two blocks A and B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q^T from the Left;
!&gt;          = 'R': apply Q or Q^T from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q;
!&gt;          = 'T':  Transpose, apply Q^T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The order of the trapezoidal part of V.
!&gt;          K &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The block size used for the storage of T.  K &gt;= NB &gt;= 1.
!&gt;          This must be the same value of NB used to generate T
!&gt;          in CTPQRT.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,K)
!&gt;          The i-th column must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          CTPQRT in B.  See Further Details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If SIDE = 'L', LDV &gt;= max(1,M);
!&gt;          if SIDE = 'R', LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,K)
!&gt;          The upper triangular factors of the block reflectors
!&gt;          as returned by CTPQRT, stored as a NB-by-K matrix.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension
!&gt;          (LDA,N) if SIDE = 'L' or
!&gt;          (LDA,K) if SIDE = 'R'
!&gt;          On entry, the K-by-N or M-by-K matrix A.
!&gt;          On exit, A is overwritten by the corresponding block of
!&gt;          Q*C or Q^T*C or C*Q or C*Q^T.  See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDC &gt;= max(1,K);
!&gt;          If SIDE = 'R', LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the M-by-N matrix B.
!&gt;          On exit, B is overwritten by the corresponding block of
!&gt;          Q*C or Q^T*C or C*Q or C*Q^T.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.
!&gt;          LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array. The dimension of WORK is
!&gt;           N*NB if SIDE = 'L', or  M*NB if SIDE = 'R'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The columns of the pentagonal matrix V contain the elementary reflectors
!&gt;  H(1), H(2), ..., H(K); V is composed of a rectangular block V1 and a
!&gt;  trapezoidal block V2:
!&gt;
!&gt;        V = [V1]
!&gt;            [V2].
!&gt;
!&gt;  The size of the trapezoidal block V2 is determined by the parameter L,
!&gt;  where 0 &lt;= L &lt;= K; V2 is upper trapezoidal, consisting of the first L
!&gt;  rows of a K-by-K upper triangular matrix.  If L=K, V2 is upper triangular;
!&gt;  if L=0, there is no trapezoidal block, hence V = V1 is rectangular.
!&gt;
!&gt;  If SIDE = 'L':  C = [A]  where A is K-by-N,  B is M-by-N and V is M-by-K.
!&gt;                      [B]
!&gt;
!&gt;  If SIDE = 'R':  C = [A B]  where A is M-by-K, B is M-by-N and V is N-by-K.
!&gt;
!&gt;  The real orthogonal matrix Q is formed from V and T.
!&gt;
!&gt;  If TRANS='N' and SIDE='L', C is on exit replaced with Q * C.
!&gt;
!&gt;  If TRANS='T' and SIDE='L', C is on exit replaced with Q^T * C.
!&gt;
!&gt;  If TRANS='N' and SIDE='R', C is on exit replaced with C * Q.
!&gt;
!&gt;  If TRANS='T' and SIDE='R', C is on exit replaced with C * Q^T.
!&gt; </pre> <h3>subroutine ztpmqrt (character side, character trans, integer m, integer n, integer k, integer l, integer nb, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZTPMQRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPMQRT applies a complex orthogonal matrix Q obtained from a
!&gt;  complex block reflector H to a general
!&gt; complex matrix C, which consists of two blocks A and B.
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
!&gt;          The number of rows of the matrix B. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The order of the trapezoidal part of V.
!&gt;          K &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The block size used for the storage of T.  K &gt;= NB &gt;= 1.
!&gt;          This must be the same value of NB used to generate T
!&gt;          in CTPQRT.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,K)
!&gt;          The i-th column must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          CTPQRT in B.  See Further Details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If SIDE = 'L', LDV &gt;= max(1,M);
!&gt;          if SIDE = 'R', LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,K)
!&gt;          The upper triangular factors of the block reflectors
!&gt;          as returned by CTPQRT, stored as a NB-by-K matrix.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension
!&gt;          (LDA,N) if SIDE = 'L' or
!&gt;          (LDA,K) if SIDE = 'R'
!&gt;          On entry, the K-by-N or M-by-K matrix A.
!&gt;          On exit, A is overwritten by the corresponding block of
!&gt;          Q*C or Q**H*C or C*Q or C*Q**H.  See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDC &gt;= max(1,K);
!&gt;          If SIDE = 'R', LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the M-by-N matrix B.
!&gt;          On exit, B is overwritten by the corresponding block of
!&gt;          Q*C or Q**H*C or C*Q or C*Q**H.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.
!&gt;          LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array. The dimension of WORK is
!&gt;           N*NB if SIDE = 'L', or  M*NB if SIDE = 'R'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The columns of the pentagonal matrix V contain the elementary reflectors
!&gt;  H(1), H(2), ..., H(K); V is composed of a rectangular block V1 and a
!&gt;  trapezoidal block V2:
!&gt;
!&gt;        V = [V1]
!&gt;            [V2].
!&gt;
!&gt;  The size of the trapezoidal block V2 is determined by the parameter L,
!&gt;  where 0 &lt;= L &lt;= K; V2 is upper trapezoidal, consisting of the first L
!&gt;  rows of a K-by-K upper triangular matrix.  If L=K, V2 is upper triangular;
!&gt;  if L=0, there is no trapezoidal block, hence V = V1 is rectangular.
!&gt;
!&gt;  If SIDE = 'L':  C = [A]  where A is K-by-N,  B is M-by-N and V is M-by-K.
!&gt;                      [B]
!&gt;
!&gt;  If SIDE = 'R':  C = [A B]  where A is M-by-K, B is M-by-N and V is N-by-K.
!&gt;
!&gt;  The complex orthogonal matrix Q is formed from V and T.
!&gt;
!&gt;  If TRANS='N' and SIDE='L', C is on exit replaced with Q * C.
!&gt;
!&gt;  If TRANS='C' and SIDE='L', C is on exit replaced with Q**H * C.
!&gt;
!&gt;  If TRANS='N' and SIDE='R', C is on exit replaced with C * Q.
!&gt;
!&gt;  If TRANS='C' and SIDE='R', C is on exit replaced with C * Q**H.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
