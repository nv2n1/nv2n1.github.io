---
title: "gemlq(3)"
name: "gemlq"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gemlq/"
description: "gemlq – gemlq: multiply by Q from gelq"
---

<p>gemlq – gemlq: multiply by Q from gelq</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgemlq (side, trans, m, n, k, a, lda, t, tsize, c, ldc, work, lwork, info) CGEMLQ subroutine dgemlq (side, trans, m, n, k, a, lda, t, tsize, c, ldc, work, lwork, info) DGEMLQ subroutine sgemlq (side, trans, m, n, k, a, lda, t, tsize, c, ldc, work, lwork, info) SGEMLQ subroutine zgemlq (side, trans, m, n, k, a, lda, t, tsize, c, ldc, work, lwork, info) ZGEMLQ</p> <h2>Function Documentation</h2> <h3>subroutine cgemlq (character side, character trans, integer m, integer n, integer k, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) t, integer tsize, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGEMLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;     CGEMLQ overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                      SIDE = 'L'     SIDE = 'R'
!&gt;      TRANS = 'N':      Q * C          C * Q
!&gt;      TRANS = 'C':      Q**H * C       C * Q**H
!&gt;      where Q is a complex unitary matrix defined as the product
!&gt;      of blocked elementary reflectors computed by short wide
!&gt;      LQ factorization (CGELQ)
!&gt;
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
!&gt;          The number of rows of the matrix A.  M &gt;=0.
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
!&gt;          Part of the data structure to represent Q as returned by CGELQ.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (MAX(5,TSIZE)).
!&gt;          Part of the data structure to represent Q as returned by CGELQ.
!&gt; </pre>
<p><i>TSIZE</i></p>

<pre>!&gt;          TSIZE is INTEGER
!&gt;          The dimension of the array T. TSIZE &gt;= 5.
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

<pre>!&gt;          (workspace) COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1, then a workspace query is assumed. The routine
!&gt;          only calculates the size of the WORK array, returns this
!&gt;          value as WORK(1), and no error message related to WORK
!&gt;          is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details</b></p> 

<pre>!&gt;
!&gt; These details are particular for this LAPACK implementation. Users should not
!&gt; take them for granted. These details may change in the future, and are not likely
!&gt; true for another LAPACK implementation. These details are relevant if one wants
!&gt; to try to understand the code. They are not part of the interface.
!&gt;
!&gt; In this version,
!&gt;
!&gt;          T(2): row block size (MB)
!&gt;          T(3): column block size (NB)
!&gt;          T(6:TSIZE): data structure needed for Q, computed by
!&gt;                           CLASWQR or CGELQT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, CGELQ will use either
!&gt;  CLASWLQ (if the matrix is wide-and-short) or CGELQT to compute
!&gt;  the LQ factorization.
!&gt;  This version of CGEMLQ will use either CLAMSWLQ or CGEMLQT to
!&gt;  multiply matrix Q by another matrix.
!&gt;  Further Details in CLAMSWLQ or CGEMLQT.
!&gt; </pre> <h3>subroutine dgemlq (character side, character trans, integer m, integer n, integer k, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) t, integer tsize, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGEMLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;     DGEMLQ overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                    SIDE = 'L'     SIDE = 'R'
!&gt;    TRANS = 'N':      Q * C          C * Q
!&gt;    TRANS = 'T':      Q**T * C       C * Q**T
!&gt;    where Q is a real orthogonal matrix defined as the product
!&gt;    of blocked elementary reflectors computed by short wide LQ
!&gt;    factorization (DGELQ)
!&gt;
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
!&gt;          The number of rows of the matrix A.  M &gt;=0.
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
!&gt;
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension
!&gt;                               (LDA,M) if SIDE = 'L',
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          Part of the data structure to represent Q as returned by DGELQ.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (MAX(5,TSIZE)).
!&gt;          Part of the data structure to represent Q as returned by DGELQ.
!&gt; </pre>
<p><i>TSIZE</i></p>

<pre>!&gt;          TSIZE is INTEGER
!&gt;          The dimension of the array T. TSIZE &gt;= 5.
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

<pre>!&gt;          (workspace) DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1, then a workspace query is assumed. The routine
!&gt;          only calculates the size of the WORK array, returns this
!&gt;          value as WORK(1), and no error message related to WORK
!&gt;          is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details</b></p> 

<pre>!&gt;
!&gt; These details are particular for this LAPACK implementation. Users should not
!&gt; take them for granted. These details may change in the future, and are not likely
!&gt; true for another LAPACK implementation. These details are relevant if one wants
!&gt; to try to understand the code. They are not part of the interface.
!&gt;
!&gt; In this version,
!&gt;
!&gt;          T(2): row block size (MB)
!&gt;          T(3): column block size (NB)
!&gt;          T(6:TSIZE): data structure needed for Q, computed by
!&gt;                           DLASWLQ or DGELQT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, DGELQ will use either
!&gt;  DLASWLQ (if the matrix is wide-and-short) or DGELQT to compute
!&gt;  the LQ factorization.
!&gt;  This version of DGEMLQ will use either DLAMSWLQ or DGEMLQT to
!&gt;  multiply matrix Q by another matrix.
!&gt;  Further Details in DLAMSWLQ or DGEMLQT.
!&gt; </pre> <h3>subroutine sgemlq (character side, character trans, integer m, integer n, integer k, real, dimension( lda, * ) a, integer lda, real, dimension( * ) t, integer tsize, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGEMLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;     SGEMLQ overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                    SIDE = 'L'     SIDE = 'R'
!&gt;    TRANS = 'N':      Q * C          C * Q
!&gt;    TRANS = 'T':      Q**T * C       C * Q**T
!&gt;    where Q is a real orthogonal matrix defined as the product
!&gt;    of blocked elementary reflectors computed by short wide LQ
!&gt;    factorization (SGELQ)
!&gt;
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
!&gt;          The number of rows of the matrix A.  M &gt;=0.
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
!&gt;          Part of the data structure to represent Q as returned by SGELQ.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (MAX(5,TSIZE)).
!&gt;          Part of the data structure to represent Q as returned by SGELQ.
!&gt; </pre>
<p><i>TSIZE</i></p>

<pre>!&gt;          TSIZE is INTEGER
!&gt;          The dimension of the array T. TSIZE &gt;= 5.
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

<pre>!&gt;          (workspace) DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1, then a workspace query is assumed. The routine
!&gt;          only calculates the size of the WORK array, returns this
!&gt;          value as WORK(1), and no error message related to WORK
!&gt;          is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details</b></p> 

<pre>!&gt;
!&gt; These details are particular for this LAPACK implementation. Users should not
!&gt; take them for granted. These details may change in the future, and are not likely
!&gt; true for another LAPACK implementation. These details are relevant if one wants
!&gt; to try to understand the code. They are not part of the interface.
!&gt;
!&gt; In this version,
!&gt;
!&gt;          T(2): row block size (MB)
!&gt;          T(3): column block size (NB)
!&gt;          T(6:TSIZE): data structure needed for Q, computed by
!&gt;                           SLASWLQ or SGELQT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, SGELQ will use either
!&gt;  SLASWLQ (if the matrix is wide-and-short) or SGELQT to compute
!&gt;  the LQ factorization.
!&gt;  This version of SGEMLQ will use either SLAMSWLQ or SGEMLQT to
!&gt;  multiply matrix Q by another matrix.
!&gt;  Further Details in SLAMSWLQ or SGEMLQT.
!&gt; </pre> <h3>subroutine zgemlq (character side, character trans, integer m, integer n, integer k, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) t, integer tsize, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGEMLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;     ZGEMLQ overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                      SIDE = 'L'     SIDE = 'R'
!&gt;      TRANS = 'N':      Q * C          C * Q
!&gt;      TRANS = 'C':      Q**H * C       C * Q**H
!&gt;      where Q is a complex unitary matrix defined as the product
!&gt;      of blocked elementary reflectors computed by short wide
!&gt;      LQ factorization (ZGELQ)
!&gt;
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
!&gt;          The number of rows of the matrix A.  M &gt;=0.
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
!&gt;
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension
!&gt;                               (LDA,M) if SIDE = 'L',
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          Part of the data structure to represent Q as returned by ZGELQ.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (MAX(5,TSIZE)).
!&gt;          Part of the data structure to represent Q as returned by ZGELQ.
!&gt; </pre>
<p><i>TSIZE</i></p>

<pre>!&gt;          TSIZE is INTEGER
!&gt;          The dimension of the array T. TSIZE &gt;= 5.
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

<pre>!&gt;          (workspace) COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1, then a workspace query is assumed. The routine
!&gt;          only calculates the size of the WORK array, returns this
!&gt;          value as WORK(1), and no error message related to WORK
!&gt;          is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details</b></p> 

<pre>!&gt;
!&gt; These details are particular for this LAPACK implementation. Users should not
!&gt; take them for granted. These details may change in the future, and are not likely
!&gt; true for another LAPACK implementation. These details are relevant if one wants
!&gt; to try to understand the code. They are not part of the interface.
!&gt;
!&gt; In this version,
!&gt;
!&gt;          T(2): row block size (MB)
!&gt;          T(3): column block size (NB)
!&gt;          T(6:TSIZE): data structure needed for Q, computed by
!&gt;                           ZLASWLQ or ZGELQT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, ZGELQ will use either
!&gt;  ZLASWLQ (if the matrix is wide-and-short) or ZGELQT to compute
!&gt;  the LQ factorization.
!&gt;  This version of ZGEMLQ will use either ZLAMSWLQ or ZGEMLQT to
!&gt;  multiply matrix Q by another matrix.
!&gt;  Further Details in ZLAMSWLQ or ZGEMLQT.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
