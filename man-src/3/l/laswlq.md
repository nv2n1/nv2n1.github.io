---
title: "laswlq(3)"
name: "laswlq"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laswlq/"
description: "laswlq – laswlq: short-wide LQ factor"
---

<p>laswlq – laswlq: short-wide LQ factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claswlq (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) CLASWLQ subroutine dlaswlq (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) DLASWLQ subroutine slaswlq (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) SLASWLQ subroutine zlaswlq (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) ZLASWLQ</p> <h2>Function Documentation</h2> <h3>subroutine claswlq (integer m, integer n, integer mb, integer nb, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CLASWLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLASWLQ computes a blocked Tall-Skinny LQ factorization of
!&gt; a complex M-by-N matrix A for M &lt;= N:
!&gt;
!&gt;    A = ( L 0 ) *  Q,
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a n-by-N orthogonal matrix, stored on exit in an implicit
!&gt;    form in the elements above the diagonal of the array A and in
!&gt;    the elements of the array T;
!&gt;    L is a lower-triangular M-by-M matrix stored on exit in
!&gt;    the elements on and below the diagonal of the array A.
!&gt;    0 is a M-by-(N-M) zero matrix, if M &lt; N, and is not stored.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= M &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked QR.
!&gt;          M &gt;= MB &gt;= 1
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked QR.
!&gt;          NB &gt; 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and below the diagonal
!&gt;          of the array contain the N-by-N lower triangular matrix L;
!&gt;          the elements above the diagonal represent Q by the rows
!&gt;          of blocked V (see Further Details).
!&gt;
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array,
!&gt;          dimension (LDT, N * Number_of_row_blocks)
!&gt;          where Number_of_row_blocks = CEIL((N-M)/(NB-M))
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt;          See Further Details below.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= MB*M, otherwise.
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
!&gt; For more information see Further Details in TPQRT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h3>subroutine dlaswlq (integer m, integer n, integer mb, integer nb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DLASWLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASWLQ computes a blocked Tall-Skinny LQ factorization of
!&gt; a real M-by-N matrix A for M &lt;= N:
!&gt;
!&gt;    A = ( L 0 ) *  Q,
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a n-by-N orthogonal matrix, stored on exit in an implicit
!&gt;    form in the elements above the diagonal of the array A and in
!&gt;    the elements of the array T;
!&gt;    L is a lower-triangular M-by-M matrix stored on exit in
!&gt;    the elements on and below the diagonal of the array A.
!&gt;    0 is a M-by-(N-M) zero matrix, if M &lt; N, and is not stored.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= M &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked QR.
!&gt;          M &gt;= MB &gt;= 1
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked QR.
!&gt;          NB &gt; 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and below the diagonal
!&gt;          of the array contain the N-by-N lower triangular matrix L;
!&gt;          the elements above the diagonal represent Q by the rows
!&gt;          of blocked V (see Further Details).
!&gt;
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array,
!&gt;          dimension (LDT, N * Number_of_row_blocks)
!&gt;          where Number_of_row_blocks = CEIL((N-M)/(NB-M))
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt;          See Further Details below.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= MB*M, otherwise.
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
!&gt; For more information see Further Details in TPQRT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h3>subroutine slaswlq (integer m, integer n, integer mb, integer nb, real, dimension( lda, * ) a, integer lda, real, dimension( ldt, * ) t, integer ldt, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SLASWLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASWLQ computes a blocked Tall-Skinny LQ factorization of
!&gt; a real M-by-N matrix A for M &lt;= N:
!&gt;
!&gt;    A = ( L 0 ) *  Q,
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a n-by-N orthogonal matrix, stored on exit in an implicit
!&gt;    form in the elements above the diagonal of the array A and in
!&gt;    the elements of the array T;
!&gt;    L is a lower-triangular M-by-M matrix stored on exit in
!&gt;    the elements on and below the diagonal of the array A.
!&gt;    0 is a M-by-(N-M) zero matrix, if M &lt; N, and is not stored.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= M &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked QR.
!&gt;          M &gt;= MB &gt;= 1
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked QR.
!&gt;          NB &gt; 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and below the diagonal
!&gt;          of the array contain the N-by-N lower triangular matrix L;
!&gt;          the elements above the diagonal represent Q by the rows
!&gt;          of blocked V (see Further Details).
!&gt;
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array,
!&gt;          dimension (LDT, N * Number_of_row_blocks)
!&gt;          where Number_of_row_blocks = CEIL((N-M)/(NB-M))
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt;          See Further Details below.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= MB*M, otherwise.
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
!&gt; For more information see Further Details in TPQRT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h3>subroutine zlaswlq (integer m, integer n, integer mb, integer nb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZLASWLQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLASWLQ computes a blocked Tall-Skinny LQ factorization of
!&gt; a complexx M-by-N matrix A for M &lt;= N:
!&gt;
!&gt;    A = ( L 0 ) *  Q,
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a n-by-N orthogonal matrix, stored on exit in an implicit
!&gt;    form in the elements above the diagonal of the array A and in
!&gt;    the elements of the array T;
!&gt;    L is a lower-triangular M-by-M matrix stored on exit in
!&gt;    the elements on and below the diagonal of the array A.
!&gt;    0 is a M-by-(N-M) zero matrix, if M &lt; N, and is not stored.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= M &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked QR.
!&gt;          M &gt;= MB &gt;= 1
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked QR.
!&gt;          NB &gt; 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and below the diagonal
!&gt;          of the array contain the N-by-N lower triangular matrix L;
!&gt;          the elements above the diagonal represent Q by the rows
!&gt;          of blocked V (see Further Details).
!&gt;
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array,
!&gt;          dimension (LDT, N * Number_of_row_blocks)
!&gt;          where Number_of_row_blocks = CEIL((N-M)/(NB-M))
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt;          See Further Details below.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= MB*M, otherwise.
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
!&gt; For more information see Further Details in TPQRT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
