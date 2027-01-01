---
title: "unmbr(3)"
name: "unmbr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unmbr/"
description: "unmbr – {un,or}mbr: multiply by Q, P from gebrd"
---

<p>unmbr – {un,or}mbr: multiply by Q, P from gebrd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cunmbr (vect, side, trans, m, n, k, a, lda, tau, c, ldc, work, lwork, info) CUNMBR subroutine dormbr (vect, side, trans, m, n, k, a, lda, tau, c, ldc, work, lwork, info) DORMBR subroutine sormbr (vect, side, trans, m, n, k, a, lda, tau, c, ldc, work, lwork, info) SORMBR subroutine zunmbr (vect, side, trans, m, n, k, a, lda, tau, c, ldc, work, lwork, info) ZUNMBR</p> <h2>Function Documentation</h2> <h3>subroutine cunmbr (character vect, character side, character trans, integer m, integer n, integer k, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CUNMBR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; If VECT = 'Q', CUNMBR overwrites the general complex M-by-N matrix C
!&gt; with
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'C':      Q**H * C       C * Q**H
!&gt;
!&gt; If VECT = 'P', CUNMBR overwrites the general complex M-by-N matrix C
!&gt; with
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      P * C          C * P
!&gt; TRANS = 'C':      P**H * C       C * P**H
!&gt;
!&gt; Here Q and P**H are the unitary matrices determined by CGEBRD when
!&gt; reducing a complex matrix A to bidiagonal form: A = Q * B * P**H. Q
!&gt; and P**H are defined as products of elementary reflectors H(i) and
!&gt; G(i) respectively.
!&gt;
!&gt; Let nq = m if SIDE = 'L' and nq = n if SIDE = 'R'. Thus nq is the
!&gt; order of the unitary matrix Q or P**H that is applied.
!&gt;
!&gt; If VECT = 'Q', A is assumed to have been an NQ-by-K matrix:
!&gt; if nq &gt;= k, Q = H(1) H(2) . . . H(k);
!&gt; if nq &lt; k, Q = H(1) H(2) . . . H(nq-1).
!&gt;
!&gt; If VECT = 'P', A is assumed to have been a K-by-NQ matrix:
!&gt; if k &lt; nq, P = G(1) G(2) . . . G(k);
!&gt; if k &gt;= nq, P = G(1) G(2) . . . G(nq-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'Q': apply Q or Q**H;
!&gt;          = 'P': apply P or P**H.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q, Q**H, P or P**H from the Left;
!&gt;          = 'R': apply Q, Q**H, P or P**H from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q or P;
!&gt;          = 'C':  Conjugate transpose, apply Q**H or P**H.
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
!&gt;          If VECT = 'Q', the number of columns in the original
!&gt;          matrix reduced by CGEBRD.
!&gt;          If VECT = 'P', the number of rows in the original
!&gt;          matrix reduced by CGEBRD.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension
!&gt;                                (LDA,min(nq,K)) if VECT = 'Q'
!&gt;                                (LDA,nq)        if VECT = 'P'
!&gt;          The vectors which define the elementary reflectors H(i) and
!&gt;          G(i), whose products determine the matrices Q and P, as
!&gt;          returned by CGEBRD.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If VECT = 'Q', LDA &gt;= max(1,nq);
!&gt;          if VECT = 'P', LDA &gt;= max(1,min(nq,K)).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (min(nq,K))
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i) or G(i) which determines Q or P, as returned
!&gt;          by CGEBRD in the array argument TAUQ or TAUP.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**H*C or C*Q**H or C*Q
!&gt;          or P*C or P**H*C or C*P or C*P**H.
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
!&gt;          if SIDE = 'R', LWORK &gt;= max(1,M);
!&gt;          if N = 0 or M = 0, LWORK &gt;= 1.
!&gt;          For optimum performance LWORK &gt;= max(1,N*NB) if SIDE = 'L',
!&gt;          and LWORK &gt;= max(1,M*NB) if SIDE = 'R', where NB is the
!&gt;          optimal blocksize. (NB = 0 if M = 0 or N = 0.)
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

<p>NAG Ltd.</p> <h3>subroutine dormbr (character vect, character side, character trans, integer m, integer n, integer k, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DORMBR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; If VECT = 'Q', DORMBR overwrites the general real M-by-N matrix C
!&gt; with
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'T':      Q**T * C       C * Q**T
!&gt;
!&gt; If VECT = 'P', DORMBR overwrites the general real M-by-N matrix C
!&gt; with
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      P * C          C * P
!&gt; TRANS = 'T':      P**T * C       C * P**T
!&gt;
!&gt; Here Q and P**T are the orthogonal matrices determined by DGEBRD when
!&gt; reducing a real matrix A to bidiagonal form: A = Q * B * P**T. Q and
!&gt; P**T are defined as products of elementary reflectors H(i) and G(i)
!&gt; respectively.
!&gt;
!&gt; Let nq = m if SIDE = 'L' and nq = n if SIDE = 'R'. Thus nq is the
!&gt; order of the orthogonal matrix Q or P**T that is applied.
!&gt;
!&gt; If VECT = 'Q', A is assumed to have been an NQ-by-K matrix:
!&gt; if nq &gt;= k, Q = H(1) H(2) . . . H(k);
!&gt; if nq &lt; k, Q = H(1) H(2) . . . H(nq-1).
!&gt;
!&gt; If VECT = 'P', A is assumed to have been a K-by-NQ matrix:
!&gt; if k &lt; nq, P = G(1) G(2) . . . G(k);
!&gt; if k &gt;= nq, P = G(1) G(2) . . . G(nq-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'Q': apply Q or Q**T;
!&gt;          = 'P': apply P or P**T.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q, Q**T, P or P**T from the Left;
!&gt;          = 'R': apply Q, Q**T, P or P**T from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q  or P;
!&gt;          = 'T':  Transpose, apply Q**T or P**T.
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
!&gt;          If VECT = 'Q', the number of columns in the original
!&gt;          matrix reduced by DGEBRD.
!&gt;          If VECT = 'P', the number of rows in the original
!&gt;          matrix reduced by DGEBRD.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension
!&gt;                                (LDA,min(nq,K)) if VECT = 'Q'
!&gt;                                (LDA,nq)        if VECT = 'P'
!&gt;          The vectors which define the elementary reflectors H(i) and
!&gt;          G(i), whose products determine the matrices Q and P, as
!&gt;          returned by DGEBRD.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If VECT = 'Q', LDA &gt;= max(1,nq);
!&gt;          if VECT = 'P', LDA &gt;= max(1,min(nq,K)).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (min(nq,K))
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i) or G(i) which determines Q or P, as returned
!&gt;          by DGEBRD in the array argument TAUQ or TAUP.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**T*C or C*Q**T or C*Q
!&gt;          or P*C or P**T*C or C*P or C*P**T.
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

<p>NAG Ltd.</p> <h3>subroutine sormbr (character vect, character side, character trans, integer m, integer n, integer k, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SORMBR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; If VECT = 'Q', SORMBR overwrites the general real M-by-N matrix C
!&gt; with
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'T':      Q**T * C       C * Q**T
!&gt;
!&gt; If VECT = 'P', SORMBR overwrites the general real M-by-N matrix C
!&gt; with
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      P * C          C * P
!&gt; TRANS = 'T':      P**T * C       C * P**T
!&gt;
!&gt; Here Q and P**T are the orthogonal matrices determined by SGEBRD when
!&gt; reducing a real matrix A to bidiagonal form: A = Q * B * P**T. Q and
!&gt; P**T are defined as products of elementary reflectors H(i) and G(i)
!&gt; respectively.
!&gt;
!&gt; Let nq = m if SIDE = 'L' and nq = n if SIDE = 'R'. Thus nq is the
!&gt; order of the orthogonal matrix Q or P**T that is applied.
!&gt;
!&gt; If VECT = 'Q', A is assumed to have been an NQ-by-K matrix:
!&gt; if nq &gt;= k, Q = H(1) H(2) . . . H(k);
!&gt; if nq &lt; k, Q = H(1) H(2) . . . H(nq-1).
!&gt;
!&gt; If VECT = 'P', A is assumed to have been a K-by-NQ matrix:
!&gt; if k &lt; nq, P = G(1) G(2) . . . G(k);
!&gt; if k &gt;= nq, P = G(1) G(2) . . . G(nq-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'Q': apply Q or Q**T;
!&gt;          = 'P': apply P or P**T.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q, Q**T, P or P**T from the Left;
!&gt;          = 'R': apply Q, Q**T, P or P**T from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q  or P;
!&gt;          = 'T':  Transpose, apply Q**T or P**T.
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
!&gt;          If VECT = 'Q', the number of columns in the original
!&gt;          matrix reduced by SGEBRD.
!&gt;          If VECT = 'P', the number of rows in the original
!&gt;          matrix reduced by SGEBRD.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension
!&gt;                                (LDA,min(nq,K)) if VECT = 'Q'
!&gt;                                (LDA,nq)        if VECT = 'P'
!&gt;          The vectors which define the elementary reflectors H(i) and
!&gt;          G(i), whose products determine the matrices Q and P, as
!&gt;          returned by SGEBRD.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If VECT = 'Q', LDA &gt;= max(1,nq);
!&gt;          if VECT = 'P', LDA &gt;= max(1,min(nq,K)).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (min(nq,K))
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i) or G(i) which determines Q or P, as returned
!&gt;          by SGEBRD in the array argument TAUQ or TAUP.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**T*C or C*Q**T or C*Q
!&gt;          or P*C or P**T*C or C*P or C*P**T.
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

<p>NAG Ltd.</p> <h3>subroutine zunmbr (character vect, character side, character trans, integer m, integer n, integer k, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZUNMBR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; If VECT = 'Q', ZUNMBR overwrites the general complex M-by-N matrix C
!&gt; with
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      Q * C          C * Q
!&gt; TRANS = 'C':      Q**H * C       C * Q**H
!&gt;
!&gt; If VECT = 'P', ZUNMBR overwrites the general complex M-by-N matrix C
!&gt; with
!&gt;                 SIDE = 'L'     SIDE = 'R'
!&gt; TRANS = 'N':      P * C          C * P
!&gt; TRANS = 'C':      P**H * C       C * P**H
!&gt;
!&gt; Here Q and P**H are the unitary matrices determined by ZGEBRD when
!&gt; reducing a complex matrix A to bidiagonal form: A = Q * B * P**H. Q
!&gt; and P**H are defined as products of elementary reflectors H(i) and
!&gt; G(i) respectively.
!&gt;
!&gt; Let nq = m if SIDE = 'L' and nq = n if SIDE = 'R'. Thus nq is the
!&gt; order of the unitary matrix Q or P**H that is applied.
!&gt;
!&gt; If VECT = 'Q', A is assumed to have been an NQ-by-K matrix:
!&gt; if nq &gt;= k, Q = H(1) H(2) . . . H(k);
!&gt; if nq &lt; k, Q = H(1) H(2) . . . H(nq-1).
!&gt;
!&gt; If VECT = 'P', A is assumed to have been a K-by-NQ matrix:
!&gt; if k &lt; nq, P = G(1) G(2) . . . G(k);
!&gt; if k &gt;= nq, P = G(1) G(2) . . . G(nq-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'Q': apply Q or Q**H;
!&gt;          = 'P': apply P or P**H.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q, Q**H, P or P**H from the Left;
!&gt;          = 'R': apply Q, Q**H, P or P**H from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q or P;
!&gt;          = 'C':  Conjugate transpose, apply Q**H or P**H.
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
!&gt;          If VECT = 'Q', the number of columns in the original
!&gt;          matrix reduced by ZGEBRD.
!&gt;          If VECT = 'P', the number of rows in the original
!&gt;          matrix reduced by ZGEBRD.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension
!&gt;                                (LDA,min(nq,K)) if VECT = 'Q'
!&gt;                                (LDA,nq)        if VECT = 'P'
!&gt;          The vectors which define the elementary reflectors H(i) and
!&gt;          G(i), whose products determine the matrices Q and P, as
!&gt;          returned by ZGEBRD.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If VECT = 'Q', LDA &gt;= max(1,nq);
!&gt;          if VECT = 'P', LDA &gt;= max(1,min(nq,K)).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (min(nq,K))
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i) or G(i) which determines Q or P, as returned
!&gt;          by ZGEBRD in the array argument TAUQ or TAUP.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**H*C or C*Q**H or C*Q
!&gt;          or P*C or P**H*C or C*P or C*P**H.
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
!&gt;          if SIDE = 'R', LWORK &gt;= max(1,M);
!&gt;          if N = 0 or M = 0, LWORK &gt;= 1.
!&gt;          For optimum performance LWORK &gt;= max(1,N*NB) if SIDE = 'L',
!&gt;          and LWORK &gt;= max(1,M*NB) if SIDE = 'R', where NB is the
!&gt;          optimal blocksize. (NB = 0 if M = 0 or N = 0.)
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
