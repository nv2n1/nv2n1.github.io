---
title: "gemqr(3)"
name: "gemqr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gemqr/"
description: "gemqr – gemqr: multiply by Q from geqr"
---

<p>gemqr – gemqr: multiply by Q from geqr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgemqr (side, trans, m, n, k, a, lda, t, tsize, c, ldc, work, lwork, info) CGEMQR subroutine dgemqr (side, trans, m, n, k, a, lda, t, tsize, c, ldc, work, lwork, info) DGEMQR subroutine sgemqr (side, trans, m, n, k, a, lda, t, tsize, c, ldc, work, lwork, info) SGEMQR subroutine zgemqr (side, trans, m, n, k, a, lda, t, tsize, c, ldc, work, lwork, info) ZGEMQR</p> <h2>Function Documentation</h2> <h3>subroutine cgemqr (character side, character trans, integer m, integer n, integer k, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) t, integer tsize, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGEMQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEMQR overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                      SIDE = 'L'     SIDE = 'R'
!&gt;      TRANS = 'N':      Q * C          C * Q
!&gt;      TRANS = 'T':      Q**H * C       C * Q**H
!&gt;
!&gt; where Q is a complex unitary matrix defined as the product
!&gt; of blocked elementary reflectors computed by tall skinny
!&gt; QR factorization (CGEQR)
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

<pre>!&gt;          A is COMPLEX array, dimension (LDA,K)
!&gt;          Part of the data structure to represent Q as returned by CGEQR.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDA &gt;= max(1,M);
!&gt;          if SIDE = 'R', LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (MAX(5,TSIZE)).
!&gt;          Part of the data structure to represent Q as returned by CGEQR.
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
!&gt;                           CLATSQR or CGEQRT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, CGEQR will use either
!&gt;  CLATSQR (if the matrix is tall-and-skinny) or CGEQRT to compute
!&gt;  the QR factorization.
!&gt;  This version of CGEMQR will use either CLAMTSQR or CGEMQRT to
!&gt;  multiply matrix Q by another matrix.
!&gt;  Further Details in CLAMTSQR or CGEMQRT.
!&gt;
!&gt; </pre> <h3>subroutine dgemqr (character side, character trans, integer m, integer n, integer k, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) t, integer tsize, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGEMQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEMQR overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                      SIDE = 'L'     SIDE = 'R'
!&gt;      TRANS = 'N':      Q * C          C * Q
!&gt;      TRANS = 'T':      Q**T * C       C * Q**T
!&gt;
!&gt; where Q is a real orthogonal matrix defined as the product
!&gt; of blocked elementary reflectors computed by tall skinny
!&gt; QR factorization (DGEQR)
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

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,K)
!&gt;          Part of the data structure to represent Q as returned by DGEQR.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDA &gt;= max(1,M);
!&gt;          if SIDE = 'R', LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (MAX(5,TSIZE)).
!&gt;          Part of the data structure to represent Q as returned by DGEQR.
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
!&gt;                           DLATSQR or DGEQRT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, DGEQR will use either
!&gt;  DLATSQR (if the matrix is tall-and-skinny) or DGEQRT to compute
!&gt;  the QR factorization.
!&gt;  This version of DGEMQR will use either DLAMTSQR or DGEMQRT to
!&gt;  multiply matrix Q by another matrix.
!&gt;  Further Details in DLATMSQR or DGEMQRT.
!&gt;
!&gt; </pre> <h3>subroutine sgemqr (character side, character trans, integer m, integer n, integer k, real, dimension( lda, * ) a, integer lda, real, dimension( * ) t, integer tsize, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGEMQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEMQR overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                      SIDE = 'L'     SIDE = 'R'
!&gt;     TRANS = 'N':      Q * C          C * Q
!&gt;     TRANS = 'T':      Q**T * C       C * Q**T
!&gt;
!&gt; where Q is a real orthogonal matrix defined as the product
!&gt; of blocked elementary reflectors computed by tall skinny
!&gt; QR factorization (SGEQR)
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

<pre>!&gt;          A is REAL array, dimension (LDA,K)
!&gt;          Part of the data structure to represent Q as returned by SGEQR.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDA &gt;= max(1,M);
!&gt;          if SIDE = 'R', LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (MAX(5,TSIZE)).
!&gt;          Part of the data structure to represent Q as returned by SGEQR.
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

<pre>!&gt;         (workspace) REAL array, dimension (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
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
!&gt;                           SLATSQR or SGEQRT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, SGEQR will use either
!&gt;  SLATSQR (if the matrix is tall-and-skinny) or SGEQRT to compute
!&gt;  the QR factorization.
!&gt;  This version of SGEMQR will use either SLAMTSQR or SGEMQRT to
!&gt;  multiply matrix Q by another matrix.
!&gt;  Further Details in SLAMTSQR or SGEMQRT.
!&gt;
!&gt; </pre> <h3>subroutine zgemqr (character side, character trans, integer m, integer n, integer k, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) t, integer tsize, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGEMQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEMQR overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                      SIDE = 'L'     SIDE = 'R'
!&gt;      TRANS = 'N':      Q * C          C * Q
!&gt;      TRANS = 'T':      Q**H * C       C * Q**H
!&gt;
!&gt; where Q is a complex unitary matrix defined as the product
!&gt; of blocked elementary reflectors computed by tall skinny
!&gt; QR factorization (ZGEQR)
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

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,K)
!&gt;          Part of the data structure to represent Q as returned by ZGEQR.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If SIDE = 'L', LDA &gt;= max(1,M);
!&gt;          if SIDE = 'R', LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (MAX(5,TSIZE)).
!&gt;          Part of the data structure to represent Q as returned by ZGEQR.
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
!&gt;                           ZLATSQR or ZGEQRT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, ZGEQR will use either
!&gt;  ZLATSQR (if the matrix is tall-and-skinny) or ZGEQRT to compute
!&gt;  the QR factorization.
!&gt;  This version of ZGEMQR will use either ZLAMTSQR or ZGEMQRT to
!&gt;  multiply matrix Q by another matrix.
!&gt;  Further Details in ZLAMTSQR or ZGEMQRT.
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
