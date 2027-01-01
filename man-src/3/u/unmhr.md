---
title: "unmhr(3)"
name: "unmhr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unmhr/"
description: "unmhr – {un,or}mhr: multiply by Q from gehrd"
---

<p>unmhr – {un,or}mhr: multiply by Q from gehrd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cunmhr (side, trans, m, n, ilo, ihi, a, lda, tau, c, ldc, work, lwork, info) CUNMHR subroutine dormhr (side, trans, m, n, ilo, ihi, a, lda, tau, c, ldc, work, lwork, info) DORMHR subroutine sormhr (side, trans, m, n, ilo, ihi, a, lda, tau, c, ldc, work, lwork, info) SORMHR subroutine zunmhr (side, trans, m, n, ilo, ihi, a, lda, tau, c, ldc, work, lwork, info) ZUNMHR</p> <h2>Function Documentation</h2> <h3>subroutine cunmhr (character side, character trans, integer m, integer n, integer ilo, integer ihi, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CUNMHR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNMHR overwrites the general complex M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'C':      Q**H * C       C * Q**H
!&gt;
!&gt; where Q is a complex unitary matrix of order nq, with nq = m if
!&gt; SIDE = 'L' and nq = n if SIDE = 'R'. Q is defined as the product of
!&gt; IHI-ILO elementary reflectors, as returned by CGEHRD:
!&gt;
!&gt; Q = H(ilo) H(ilo+1) . . . H(ihi-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left;
!&gt;          = 'R': apply Q or Q**H from the Right.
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
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          ILO and IHI must have the same values as in the previous call
!&gt;          of CGEHRD. Q is equal to the unit matrix except in the
!&gt;          submatrix Q(ilo+1:ihi,ilo+1:ihi).
!&gt;          If SIDE = 'L', then 1 &lt;= ILO &lt;= IHI &lt;= M, if M &gt; 0, and
!&gt;          ILO = 1 and IHI = 0, if M = 0;
!&gt;          if SIDE = 'R', then 1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0, and
!&gt;          ILO = 1 and IHI = 0, if N = 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension
!&gt;                               (LDA,M) if SIDE = 'L'
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by CGEHRD.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          LDA &gt;= max(1,M) if SIDE = 'L'; LDA &gt;= max(1,N) if SIDE = 'R'.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension
!&gt;                               (M-1) if SIDE = 'L'
!&gt;                               (N-1) if SIDE = 'R'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by CGEHRD.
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

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LWORK &gt;= max(1,M).
!&gt;          For optimum performance LWORK &gt;= N*NB if SIDE = 'L', and
!&gt;          LWORK &gt;= M*NB if SIDE = 'R', where NB is the optimal
!&gt;          blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dormhr (character side, character trans, integer m, integer n, integer ilo, integer ihi, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DORMHR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORMHR overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'T':      Q**T * C       C * Q**T
!&gt;
!&gt; where Q is a real orthogonal matrix of order nq, with nq = m if
!&gt; SIDE = 'L' and nq = n if SIDE = 'R'. Q is defined as the product of
!&gt; IHI-ILO elementary reflectors, as returned by DGEHRD:
!&gt;
!&gt; Q = H(ilo) H(ilo+1) . . . H(ihi-1).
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
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          ILO and IHI must have the same values as in the previous call
!&gt;          of DGEHRD. Q is equal to the unit matrix except in the
!&gt;          submatrix Q(ilo+1:ihi,ilo+1:ihi).
!&gt;          If SIDE = 'L', then 1 &lt;= ILO &lt;= IHI &lt;= M, if M &gt; 0, and
!&gt;          ILO = 1 and IHI = 0, if M = 0;
!&gt;          if SIDE = 'R', then 1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0, and
!&gt;          ILO = 1 and IHI = 0, if N = 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension
!&gt;                               (LDA,M) if SIDE = 'L'
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by DGEHRD.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          LDA &gt;= max(1,M) if SIDE = 'L'; LDA &gt;= max(1,N) if SIDE = 'R'.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension
!&gt;                               (M-1) if SIDE = 'L'
!&gt;                               (N-1) if SIDE = 'R'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by DGEHRD.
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LWORK &gt;= max(1,M).
!&gt;          For optimum performance LWORK &gt;= N*NB if SIDE = 'L', and
!&gt;          LWORK &gt;= M*NB if SIDE = 'R', where NB is the optimal
!&gt;          blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sormhr (character side, character trans, integer m, integer n, integer ilo, integer ihi, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SORMHR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORMHR overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'T':      Q**T * C       C * Q**T
!&gt;
!&gt; where Q is a real orthogonal matrix of order nq, with nq = m if
!&gt; SIDE = 'L' and nq = n if SIDE = 'R'. Q is defined as the product of
!&gt; IHI-ILO elementary reflectors, as returned by SGEHRD:
!&gt;
!&gt; Q = H(ilo) H(ilo+1) . . . H(ihi-1).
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
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          ILO and IHI must have the same values as in the previous call
!&gt;          of SGEHRD. Q is equal to the unit matrix except in the
!&gt;          submatrix Q(ilo+1:ihi,ilo+1:ihi).
!&gt;          If SIDE = 'L', then 1 &lt;= ILO &lt;= IHI &lt;= M, if M &gt; 0, and
!&gt;          ILO = 1 and IHI = 0, if M = 0;
!&gt;          if SIDE = 'R', then 1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0, and
!&gt;          ILO = 1 and IHI = 0, if N = 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension
!&gt;                               (LDA,M) if SIDE = 'L'
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by SGEHRD.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          LDA &gt;= max(1,M) if SIDE = 'L'; LDA &gt;= max(1,N) if SIDE = 'R'.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension
!&gt;                               (M-1) if SIDE = 'L'
!&gt;                               (N-1) if SIDE = 'R'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by SGEHRD.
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

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LWORK &gt;= max(1,M).
!&gt;          For optimum performance LWORK &gt;= N*NB if SIDE = 'L', and
!&gt;          LWORK &gt;= M*NB if SIDE = 'R', where NB is the optimal
!&gt;          blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zunmhr (character side, character trans, integer m, integer n, integer ilo, integer ihi, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZUNMHR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNMHR overwrites the general complex M-by-N matrix C with
!&gt;
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'C':      Q**H * C       C * Q**H
!&gt;
!&gt; where Q is a complex unitary matrix of order nq, with nq = m if
!&gt; SIDE = 'L' and nq = n if SIDE = 'R'. Q is defined as the product of
!&gt; IHI-ILO elementary reflectors, as returned by ZGEHRD:
!&gt;
!&gt; Q = H(ilo) H(ilo+1) . . . H(ihi-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left;
!&gt;          = 'R': apply Q or Q**H from the Right.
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
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          ILO and IHI must have the same values as in the previous call
!&gt;          of ZGEHRD. Q is equal to the unit matrix except in the
!&gt;          submatrix Q(ilo+1:ihi,ilo+1:ihi).
!&gt;          If SIDE = 'L', then 1 &lt;= ILO &lt;= IHI &lt;= M, if M &gt; 0, and
!&gt;          ILO = 1 and IHI = 0, if M = 0;
!&gt;          if SIDE = 'R', then 1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0, and
!&gt;          ILO = 1 and IHI = 0, if N = 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension
!&gt;                               (LDA,M) if SIDE = 'L'
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by ZGEHRD.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          LDA &gt;= max(1,M) if SIDE = 'L'; LDA &gt;= max(1,N) if SIDE = 'R'.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension
!&gt;                               (M-1) if SIDE = 'L'
!&gt;                               (N-1) if SIDE = 'R'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by ZGEHRD.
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LWORK &gt;= max(1,M).
!&gt;          For optimum performance LWORK &gt;= N*NB if SIDE = 'L', and
!&gt;          LWORK &gt;= M*NB if SIDE = 'R', where NB is the optimal
!&gt;          blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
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
