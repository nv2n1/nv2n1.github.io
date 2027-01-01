---
title: "unml2(3)"
name: "unml2"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unml2/"
description: "unml2 – {un,or}ml2: multiply by Q, level 2, step in unmlq"
---

<p>unml2 – {un,or}ml2: multiply by Q, level 2, step in unmlq</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cunml2 (side, trans, m, n, k, a, lda, tau, c, ldc, work, info) CUNML2 multiplies a general matrix by the unitary matrix from a LQ factorization determined by cgelqf (unblocked algorithm). subroutine dorml2 (side, trans, m, n, k, a, lda, tau, c, ldc, work, info) DORML2 multiplies a general matrix by the orthogonal matrix from a LQ factorization determined by sgelqf (unblocked algorithm). subroutine sorml2 (side, trans, m, n, k, a, lda, tau, c, ldc, work, info) SORML2 multiplies a general matrix by the orthogonal matrix from a LQ factorization determined by sgelqf (unblocked algorithm). subroutine zunml2 (side, trans, m, n, k, a, lda, tau, c, ldc, work, info) ZUNML2 multiplies a general matrix by the unitary matrix from a LQ factorization determined by cgelqf (unblocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine cunml2 (character side, character trans, integer m, integer n, integer k, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work, integer info)</h3>
<p><b>CUNML2</b> multiplies a general matrix by the unitary matrix from a LQ factorization determined by cgelqf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNML2 overwrites the general complex m-by-n matrix C with
!&gt;
!&gt;       Q * C  if SIDE = 'L' and TRANS = 'N', or
!&gt;
!&gt;       Q**H* C  if SIDE = 'L' and TRANS = 'C', or
!&gt;
!&gt;       C * Q  if SIDE = 'R' and TRANS = 'N', or
!&gt;
!&gt;       C * Q**H if SIDE = 'R' and TRANS = 'C',
!&gt;
!&gt; where Q is a complex unitary matrix defined as the product of k
!&gt; elementary reflectors
!&gt;
!&gt;       Q = H(k)**H . . . H(2)**H H(1)**H
!&gt;
!&gt; as returned by CGELQF. Q is of order m if SIDE = 'L' and of order n
!&gt; if SIDE = 'R'.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left
!&gt;          = 'R': apply Q or Q**H from the Right
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': apply Q  (No transpose)
!&gt;          = 'C': apply Q**H (Conjugate transpose)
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension
!&gt;                               (LDA,M) if SIDE = 'L',
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          CGELQF in the first k rows of its array argument A.
!&gt;          A is modified by the routine but restored on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by CGELQF.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC,N)
!&gt;          On entry, the m-by-n matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**H*C or C*Q**H or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension
!&gt;                                   (N) if SIDE = 'L',
!&gt;                                   (M) if SIDE = 'R'
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dorml2 (character side, character trans, integer m, integer n, integer k, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer info)</h3>
<p><b>DORML2</b> multiplies a general matrix by the orthogonal matrix from a LQ factorization determined by sgelqf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORML2 overwrites the general real m by n matrix C with
!&gt;
!&gt;       Q * C  if SIDE = 'L' and TRANS = 'N', or
!&gt;
!&gt;       Q**T* C  if SIDE = 'L' and TRANS = 'T', or
!&gt;
!&gt;       C * Q  if SIDE = 'R' and TRANS = 'N', or
!&gt;
!&gt;       C * Q**T if SIDE = 'R' and TRANS = 'T',
!&gt;
!&gt; where Q is a real orthogonal matrix defined as the product of k
!&gt; elementary reflectors
!&gt;
!&gt;       Q = H(k) . . . H(2) H(1)
!&gt;
!&gt; as returned by DGELQF. Q is of order m if SIDE = 'L' and of order n
!&gt; if SIDE = 'R'.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**T from the Left
!&gt;          = 'R': apply Q or Q**T from the Right
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': apply Q  (No transpose)
!&gt;          = 'T': apply Q**T (Transpose)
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension
!&gt;                               (LDA,M) if SIDE = 'L',
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          DGELQF in the first k rows of its array argument A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by DGELQF.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC,N)
!&gt;          On entry, the m by n matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**T*C or C*Q**T or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension
!&gt;                                   (N) if SIDE = 'L',
!&gt;                                   (M) if SIDE = 'R'
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sorml2 (character side, character trans, integer m, integer n, integer k, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer info)</h3>
<p><b>SORML2</b> multiplies a general matrix by the orthogonal matrix from a LQ factorization determined by sgelqf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORML2 overwrites the general real m by n matrix C with
!&gt;
!&gt;       Q * C  if SIDE = 'L' and TRANS = 'N', or
!&gt;
!&gt;       Q**T* C  if SIDE = 'L' and TRANS = 'T', or
!&gt;
!&gt;       C * Q  if SIDE = 'R' and TRANS = 'N', or
!&gt;
!&gt;       C * Q**T if SIDE = 'R' and TRANS = 'T',
!&gt;
!&gt; where Q is a real orthogonal matrix defined as the product of k
!&gt; elementary reflectors
!&gt;
!&gt;       Q = H(k) . . . H(2) H(1)
!&gt;
!&gt; as returned by SGELQF. Q is of order m if SIDE = 'L' and of order n
!&gt; if SIDE = 'R'.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**T from the Left
!&gt;          = 'R': apply Q or Q**T from the Right
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': apply Q  (No transpose)
!&gt;          = 'T': apply Q**T (Transpose)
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension
!&gt;                               (LDA,M) if SIDE = 'L',
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          SGELQF in the first k rows of its array argument A.
!&gt;          A is modified by the routine but restored on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by SGELQF.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC,N)
!&gt;          On entry, the m by n matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**T*C or C*Q**T or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension
!&gt;                                   (N) if SIDE = 'L',
!&gt;                                   (M) if SIDE = 'R'
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zunml2 (character side, character trans, integer m, integer n, integer k, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZUNML2</b> multiplies a general matrix by the unitary matrix from a LQ factorization determined by cgelqf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNML2 overwrites the general complex m-by-n matrix C with
!&gt;
!&gt;       Q * C  if SIDE = 'L' and TRANS = 'N', or
!&gt;
!&gt;       Q**H* C  if SIDE = 'L' and TRANS = 'C', or
!&gt;
!&gt;       C * Q  if SIDE = 'R' and TRANS = 'N', or
!&gt;
!&gt;       C * Q**H if SIDE = 'R' and TRANS = 'C',
!&gt;
!&gt; where Q is a complex unitary matrix defined as the product of k
!&gt; elementary reflectors
!&gt;
!&gt;       Q = H(k)**H . . . H(2)**H H(1)**H
!&gt;
!&gt; as returned by ZGELQF. Q is of order m if SIDE = 'L' and of order n
!&gt; if SIDE = 'R'.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left
!&gt;          = 'R': apply Q or Q**H from the Right
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N': apply Q  (No transpose)
!&gt;          = 'C': apply Q**H (Conjugate transpose)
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension
!&gt;                               (LDA,M) if SIDE = 'L',
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          ZGELQF in the first k rows of its array argument A.
!&gt;          A is modified by the routine but restored on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by ZGELQF.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC,N)
!&gt;          On entry, the m-by-n matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**H*C or C*Q**H or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension
!&gt;                                   (N) if SIDE = 'L',
!&gt;                                   (M) if SIDE = 'R'
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
