---
title: "lamswlq(3)"
name: "lamswlq"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lamswlq/"
description: "lamswlq – lamswlq: multiply by Q from laswlq"
---

<p>lamswlq – lamswlq: multiply by Q from laswlq</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clamswlq (side, trans, m, n, k, mb, nb, a, lda, t, ldt, c, ldc, work, lwork, info) CLAMSWLQ subroutine dlamswlq (side, trans, m, n, k, mb, nb, a, lda, t, ldt, c, ldc, work, lwork, info) DLAMSWLQ subroutine slamswlq (side, trans, m, n, k, mb, nb, a, lda, t, ldt, c, ldc, work, lwork, info) SLAMSWLQ subroutine zlamswlq (side, trans, m, n, k, mb, nb, a, lda, t, ldt, c, ldc, work, lwork, info) ZLAMSWLQ</p> <h2>Function Documentation</h2> <h3>subroutine clamswlq (character side, character trans, integer m, integer n, integer k, integer mb, integer nb, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CLAMSWLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLAMSWLQ overwrites the general complex M-by-N matrix C with
!&gt;
!&gt;
!&gt;                    SIDE = 'L'     SIDE = 'R'
!&gt;    TRANS = 'N':      Q * C          C * Q
!&gt;    TRANS = 'T':      Q**H * C       C * Q**H
!&gt;    where Q is a complex unitary matrix defined as the product of blocked
!&gt;    elementary reflectors computed by short wide LQ
!&gt;    factorization (CLASWLQ)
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
!&gt;          The number of rows of the matrix C.  M &gt;=0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt;          M &gt;= K &gt;= 0;
!&gt;
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked LQ.
!&gt;          M &gt;= MB &gt;= 1
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked LQ.
!&gt;          NB &gt; M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension
!&gt;                               (LDA,M) if SIDE = 'L',
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the blocked
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          CLASWLQ in the first k rows of its array argument A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA =&gt; max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension
!&gt;          ( M * Number of blocks(CEIL(N-K/NB-K)),
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See below
!&gt;          for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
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
!&gt;          The dimension of the array WORK.
!&gt;          If MIN(M,N,K) = 0, LWORK &gt;= 1.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,NB*MB).
!&gt;          If SIDE = 'R', LWORK &gt;= max(1,M*MB).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the minimal size of the WORK array, returns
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; Short-Wide LQ (SWLQ) performs LQ by a sequence of unitary transformations,
!&gt; representing Q as a product of other unitary matrices
!&gt;   Q = Q(1) * Q(2) * . . . * Q(k)
!&gt; where each Q(i) zeros out upper diagonal entries of a block of NB rows of A:
!&gt;   Q(1) zeros out the upper diagonal entries of rows 1:NB of A
!&gt;   Q(2) zeros out the bottom MB-N rows of rows [1:M,NB+1:2*NB-M] of A
!&gt;   Q(3) zeros out the bottom MB-N rows of rows [1:M,2*NB-M+1:3*NB-2*M] of A
!&gt;   . . .
!&gt;
!&gt; Q(1) is computed by GELQT, which represents Q(1) by Householder vectors
!&gt; stored under the diagonal of rows 1:MB of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,1:N).
!&gt; For more information see Further Details in GELQT.
!&gt;
!&gt; Q(i) for i&gt;1 is computed by TPLQT, which represents Q(i) by Householder vectors
!&gt; stored in columns [(i-1)*(NB-M)+M+1:i*(NB-M)+M] of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,(i-1)*M+1:i*M).
!&gt; The last Q(k) may use fewer rows.
!&gt; For more information see Further Details in TPLQT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h3>subroutine dlamswlq (character side, character trans, integer m, integer n, integer k, integer mb, integer nb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DLAMSWLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DLAMSWLQ overwrites the general real M-by-N matrix C with
!&gt;
!&gt;
!&gt;                    SIDE = 'L'     SIDE = 'R'
!&gt;    TRANS = 'N':      Q * C          C * Q
!&gt;    TRANS = 'T':      Q**T * C       C * Q**T
!&gt;    where Q is a real orthogonal matrix defined as the product of blocked
!&gt;    elementary reflectors computed by short wide LQ
!&gt;    factorization (DLASWLQ)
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
!&gt;          The number of rows of the matrix C.  M &gt;=0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt;          M &gt;= K &gt;= 0;
!&gt;
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked LQ.
!&gt;          M &gt;= MB &gt;= 1
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked LQ.
!&gt;          NB &gt; M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension
!&gt;                               (LDA,M) if SIDE = 'L',
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the blocked
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          DLASWLQ in the first k rows of its array argument A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension
!&gt;          ( M * Number of blocks(CEIL(N-K/NB-K)),
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See below
!&gt;          for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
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
!&gt;          The dimension of the array WORK.
!&gt;
!&gt;          If MIN(M,N,K) = 0, LWORK &gt;= 1.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,NB*MB).
!&gt;          If SIDE = 'R', LWORK &gt;= max(1,M*MB).
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the minimal size of the WORK array, returns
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; Short-Wide LQ (SWLQ) performs LQ by a sequence of orthogonal transformations,
!&gt; representing Q as a product of other orthogonal matrices
!&gt;   Q = Q(1) * Q(2) * . . . * Q(k)
!&gt; where each Q(i) zeros out upper diagonal entries of a block of NB rows of A:
!&gt;   Q(1) zeros out the upper diagonal entries of rows 1:NB of A
!&gt;   Q(2) zeros out the bottom MB-N rows of rows [1:M,NB+1:2*NB-M] of A
!&gt;   Q(3) zeros out the bottom MB-N rows of rows [1:M,2*NB-M+1:3*NB-2*M] of A
!&gt;   . . .
!&gt;
!&gt; Q(1) is computed by GELQT, which represents Q(1) by Householder vectors
!&gt; stored under the diagonal of rows 1:MB of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,1:N).
!&gt; For more information see Further Details in GELQT.
!&gt;
!&gt; Q(i) for i&gt;1 is computed by TPLQT, which represents Q(i) by Householder vectors
!&gt; stored in columns [(i-1)*(NB-M)+M+1:i*(NB-M)+M] of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,(i-1)*M+1:i*M).
!&gt; The last Q(k) may use fewer rows.
!&gt; For more information see Further Details in TPLQT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h3>subroutine slamswlq (character side, character trans, integer m, integer n, integer k, integer mb, integer nb, real, dimension( lda, * ) a, integer lda, real, dimension( ldt, * ) t, integer ldt, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SLAMSWLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SLAMSWLQ overwrites the general real M-by-N matrix C with
!&gt;
!&gt;
!&gt;                    SIDE = 'L'     SIDE = 'R'
!&gt;    TRANS = 'N':      Q * C          C * Q
!&gt;    TRANS = 'T':      Q**T * C       C * Q**T
!&gt;    where Q is a real orthogonal matrix defined as the product of blocked
!&gt;    elementary reflectors computed by short wide LQ
!&gt;    factorization (SLASWLQ)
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
!&gt;          The number of rows of the matrix C.  M &gt;=0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt;          M &gt;= K &gt;= 0;
!&gt;
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked LQ.
!&gt;          M &gt;= MB &gt;= 1
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked LQ.
!&gt;          NB &gt; M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension
!&gt;                               (LDA,M) if SIDE = 'L',
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the blocked
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          SLASWLQ in the first k rows of its array argument A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension
!&gt;          ( M * Number of blocks(CEIL(N-K/NB-K)),
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See below
!&gt;          for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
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

<pre>!&gt;          (workspace) REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;
!&gt;          If MIN(M,N,K) = 0, LWORK &gt;= 1.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,NB*MB).
!&gt;          If SIDE = 'R', LWORK &gt;= max(1,M*MB).
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the minimal size of the WORK array, returns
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; Short-Wide LQ (SWLQ) performs LQ by a sequence of orthogonal transformations,
!&gt; representing Q as a product of other orthogonal matrices
!&gt;   Q = Q(1) * Q(2) * . . . * Q(k)
!&gt; where each Q(i) zeros out upper diagonal entries of a block of NB rows of A:
!&gt;   Q(1) zeros out the upper diagonal entries of rows 1:NB of A
!&gt;   Q(2) zeros out the bottom MB-N rows of rows [1:M,NB+1:2*NB-M] of A
!&gt;   Q(3) zeros out the bottom MB-N rows of rows [1:M,2*NB-M+1:3*NB-2*M] of A
!&gt;   . . .
!&gt;
!&gt; Q(1) is computed by GELQT, which represents Q(1) by Householder vectors
!&gt; stored under the diagonal of rows 1:MB of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,1:N).
!&gt; For more information see Further Details in GELQT.
!&gt;
!&gt; Q(i) for i&gt;1 is computed by TPLQT, which represents Q(i) by Householder vectors
!&gt; stored in columns [(i-1)*(NB-M)+M+1:i*(NB-M)+M] of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,(i-1)*M+1:i*M).
!&gt; The last Q(k) may use fewer rows.
!&gt; For more information see Further Details in TPLQT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h3>subroutine zlamswlq (character side, character trans, integer m, integer n, integer k, integer mb, integer nb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZLAMSWLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLAMSWLQ overwrites the general complex M-by-N matrix C with
!&gt;
!&gt;
!&gt;                    SIDE = 'L'     SIDE = 'R'
!&gt;    TRANS = 'N':      Q * C          C * Q
!&gt;    TRANS = 'C':      Q**H * C       C * Q**H
!&gt;    where Q is a complex unitary matrix defined as the product of blocked
!&gt;    elementary reflectors computed by short wide LQ
!&gt;    factorization (ZLASWLQ)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left;
!&gt;          = 'R': apply Q or Q**H from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  No transpose, apply Q;
!&gt;          = 'C':  Conjugate Transpose, apply Q**H.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C.  M &gt;=0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines
!&gt;          the matrix Q.
!&gt;          M &gt;= K &gt;= 0;
!&gt;
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked LQ.
!&gt;          M &gt;= MB &gt;= 1
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked LQ.
!&gt;          NB &gt; M.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension
!&gt;                               (LDA,M) if SIDE = 'L',
!&gt;                               (LDA,N) if SIDE = 'R'
!&gt;          The i-th row must contain the vector which defines the blocked
!&gt;          elementary reflector H(i), for i = 1,2,...,k, as returned by
!&gt;          ZLASWLQ in the first k rows of its array argument A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= MAX(1,K).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension
!&gt;          ( M * Number of blocks(CEIL(N-K/NB-K)),
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See below
!&gt;          for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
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
!&gt;          The dimension of the array WORK.
!&gt;          If MIN(M,N,K) = 0, LWORK &gt;= 1.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,NB*MB).
!&gt;          If SIDE = 'R', LWORK &gt;= max(1,M*MB).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the minimal size of the WORK array, returns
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; Short-Wide LQ (SWLQ) performs LQ by a sequence of unitary transformations,
!&gt; representing Q as a product of other unitary matrices
!&gt;   Q = Q(1) * Q(2) * . . . * Q(k)
!&gt; where each Q(i) zeros out upper diagonal entries of a block of NB rows of A:
!&gt;   Q(1) zeros out the upper diagonal entries of rows 1:NB of A
!&gt;   Q(2) zeros out the bottom MB-N rows of rows [1:M,NB+1:2*NB-M] of A
!&gt;   Q(3) zeros out the bottom MB-N rows of rows [1:M,2*NB-M+1:3*NB-2*M] of A
!&gt;   . . .
!&gt;
!&gt; Q(1) is computed by GELQT, which represents Q(1) by Householder vectors
!&gt; stored under the diagonal of rows 1:MB of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,1:N).
!&gt; For more information see Further Details in GELQT.
!&gt;
!&gt; Q(i) for i&gt;1 is computed by TPLQT, which represents Q(i) by Householder vectors
!&gt; stored in columns [(i-1)*(NB-M)+M+1:i*(NB-M)+M] of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,(i-1)*M+1:i*M).
!&gt; The last Q(k) may use fewer rows.
!&gt; For more information see Further Details in TPLQT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
