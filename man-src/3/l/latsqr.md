---
title: "latsqr(3)"
name: "latsqr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latsqr/"
description: "latsqr – latsqr: tall-skinny QR factor"
---

<p>latsqr – latsqr: tall-skinny QR factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clatsqr (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) CLATSQR subroutine dlatsqr (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) DLATSQR subroutine slatsqr (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) SLATSQR subroutine zlatsqr (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) ZLATSQR</p> <h2>Function Documentation</h2> <h3>subroutine clatsqr (integer m, integer n, integer mb, integer nb, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CLATSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLATSQR computes a blocked Tall-Skinny QR factorization of
!&gt; a complex M-by-N matrix A for M &gt;= N:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a M-by-M orthogonal matrix, stored on exit in an implicit
!&gt;    form in the elements below the diagonal of the array A and in
!&gt;    the elements of the array T;
!&gt;
!&gt;    R is an upper-triangular N-by-N matrix, stored on exit in
!&gt;    the elements on and above the diagonal of the array A.
!&gt;
!&gt;    0 is a (M-N)-by-N zero matrix, and is not stored.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked QR.
!&gt;          MB &gt; N.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked QR.
!&gt;          N &gt;= NB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal
!&gt;          of the array contain the N-by-N upper triangular matrix R;
!&gt;          the elements below the diagonal represent Q by the columns
!&gt;          of blocked V (see Further Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array,
!&gt;          dimension (LDT, N * Number_of_row_blocks)
!&gt;          where Number_of_row_blocks = CEIL((M-N)/(MB-N))
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt;          See Further Details below.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= NB*N, otherwise.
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

<pre>!&gt; Tall-Skinny QR (TSQR) performs QR by a sequence of orthogonal transformations,
!&gt; representing Q as a product of other orthogonal matrices
!&gt;   Q = Q(1) * Q(2) * . . . * Q(k)
!&gt; where each Q(i) zeros out subdiagonal entries of a block of MB rows of A:
!&gt;   Q(1) zeros out the subdiagonal entries of rows 1:MB of A
!&gt;   Q(2) zeros out the bottom MB-N rows of rows [1:N,MB+1:2*MB-N] of A
!&gt;   Q(3) zeros out the bottom MB-N rows of rows [1:N,2*MB-N+1:3*MB-2*N] of A
!&gt;   . . .
!&gt;
!&gt; Q(1) is computed by GEQRT, which represents Q(1) by Householder vectors
!&gt; stored under the diagonal of rows 1:MB of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,1:N).
!&gt; For more information see Further Details in GEQRT.
!&gt;
!&gt; Q(i) for i&gt;1 is computed by TPQRT, which represents Q(i) by Householder vectors
!&gt; stored in rows [(i-1)*(MB-N)+N+1:i*(MB-N)+N] of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,(i-1)*N+1:i*N).
!&gt; The last Q(k) may use fewer rows.
!&gt; For more information see Further Details in TPQRT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h3>subroutine dlatsqr (integer m, integer n, integer mb, integer nb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DLATSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATSQR computes a blocked Tall-Skinny QR factorization of
!&gt; a real M-by-N matrix A for M &gt;= N:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a M-by-M orthogonal matrix, stored on exit in an implicit
!&gt;    form in the elements below the diagonal of the array A and in
!&gt;    the elements of the array T;
!&gt;
!&gt;    R is an upper-triangular N-by-N matrix, stored on exit in
!&gt;    the elements on and above the diagonal of the array A.
!&gt;
!&gt;    0 is a (M-N)-by-N zero matrix, and is not stored.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked QR.
!&gt;          MB &gt; 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked QR.
!&gt;          N &gt;= NB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal
!&gt;          of the array contain the N-by-N upper triangular matrix R;
!&gt;          the elements below the diagonal represent Q by the columns
!&gt;          of blocked V (see Further Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array,
!&gt;          dimension (LDT, N * Number_of_row_blocks)
!&gt;          where Number_of_row_blocks = CEIL((M-N)/(MB-N))
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt;          See Further Details below.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= NB*N, otherwise.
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

<pre>!&gt; Tall-Skinny QR (TSQR) performs QR by a sequence of orthogonal transformations,
!&gt; representing Q as a product of other orthogonal matrices
!&gt;   Q = Q(1) * Q(2) * . . . * Q(k)
!&gt; where each Q(i) zeros out subdiagonal entries of a block of MB rows of A:
!&gt;   Q(1) zeros out the subdiagonal entries of rows 1:MB of A
!&gt;   Q(2) zeros out the bottom MB-N rows of rows [1:N,MB+1:2*MB-N] of A
!&gt;   Q(3) zeros out the bottom MB-N rows of rows [1:N,2*MB-N+1:3*MB-2*N] of A
!&gt;   . . .
!&gt;
!&gt; Q(1) is computed by GEQRT, which represents Q(1) by Householder vectors
!&gt; stored under the diagonal of rows 1:MB of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,1:N).
!&gt; For more information see Further Details in GEQRT.
!&gt;
!&gt; Q(i) for i&gt;1 is computed by TPQRT, which represents Q(i) by Householder vectors
!&gt; stored in rows [(i-1)*(MB-N)+N+1:i*(MB-N)+N] of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,(i-1)*N+1:i*N).
!&gt; The last Q(k) may use fewer rows.
!&gt; For more information see Further Details in TPQRT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h3>subroutine slatsqr (integer m, integer n, integer mb, integer nb, real, dimension( lda, * ) a, integer lda, real, dimension( ldt, * ) t, integer ldt, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SLATSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLATSQR computes a blocked Tall-Skinny QR factorization of
!&gt; a real M-by-N matrix A for M &gt;= N:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a M-by-M orthogonal matrix, stored on exit in an implicit
!&gt;    form in the elements below the diagonal of the array A and in
!&gt;    the elements of the array T;
!&gt;
!&gt;    R is an upper-triangular N-by-N matrix, stored on exit in
!&gt;    the elements on and above the diagonal of the array A.
!&gt;
!&gt;    0 is a (M-N)-by-N zero matrix, and is not stored.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked QR.
!&gt;          MB &gt; N.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked QR.
!&gt;          N &gt;= NB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal
!&gt;          of the array contain the N-by-N upper triangular matrix R;
!&gt;          the elements below the diagonal represent Q by the columns
!&gt;          of blocked V (see Further Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array,
!&gt;          dimension (LDT, N * Number_of_row_blocks)
!&gt;          where Number_of_row_blocks = CEIL((M-N)/(MB-N))
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt;          See Further Details below.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= NB*N, otherwise.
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

<pre>!&gt; Tall-Skinny QR (TSQR) performs QR by a sequence of orthogonal transformations,
!&gt; representing Q as a product of other orthogonal matrices
!&gt;   Q = Q(1) * Q(2) * . . . * Q(k)
!&gt; where each Q(i) zeros out subdiagonal entries of a block of MB rows of A:
!&gt;   Q(1) zeros out the subdiagonal entries of rows 1:MB of A
!&gt;   Q(2) zeros out the bottom MB-N rows of rows [1:N,MB+1:2*MB-N] of A
!&gt;   Q(3) zeros out the bottom MB-N rows of rows [1:N,2*MB-N+1:3*MB-2*N] of A
!&gt;   . . .
!&gt;
!&gt; Q(1) is computed by GEQRT, which represents Q(1) by Householder vectors
!&gt; stored under the diagonal of rows 1:MB of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,1:N).
!&gt; For more information see Further Details in GEQRT.
!&gt;
!&gt; Q(i) for i&gt;1 is computed by TPQRT, which represents Q(i) by Householder vectors
!&gt; stored in rows [(i-1)*(MB-N)+N+1:i*(MB-N)+N] of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,(i-1)*N+1:i*N).
!&gt; The last Q(k) may use fewer rows.
!&gt; For more information see Further Details in TPQRT.
!&gt;
!&gt; For more details of the overall algorithm, see the description of
!&gt; Sequential TSQR in Section 2.2 of [1].
!&gt;
!&gt; [1] “Communication-Optimal Parallel and Sequential QR and LU Factorizations,”
!&gt;     J. Demmel, L. Grigori, M. Hoemmen, J. Langou,
!&gt;     SIAM J. Sci. Comput, vol. 34, no. 1, 2012
!&gt; </pre> <h3>subroutine zlatsqr (integer m, integer n, integer mb, integer nb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZLATSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLATSQR computes a blocked Tall-Skinny QR factorization of
!&gt; a complex M-by-N matrix A for M &gt;= N:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a M-by-M orthogonal matrix, stored on exit in an implicit
!&gt;    form in the elements below the diagonal of the array A and in
!&gt;    the elements of the array T;
!&gt;
!&gt;    R is an upper-triangular N-by-N matrix, stored on exit in
!&gt;    the elements on and above the diagonal of the array A.
!&gt;
!&gt;    0 is a (M-N)-by-N zero matrix, and is not stored.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size to be used in the blocked QR.
!&gt;          MB &gt; N.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the blocked QR.
!&gt;          N &gt;= NB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal
!&gt;          of the array contain the N-by-N upper triangular matrix R;
!&gt;          the elements below the diagonal represent Q by the columns
!&gt;          of blocked V (see Further Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array,
!&gt;          dimension (LDT, N * Number_of_row_blocks)
!&gt;          where Number_of_row_blocks = CEIL((M-N)/(MB-N))
!&gt;          The blocked upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt;          See Further Details below.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the minimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= NB*N, otherwise.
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

<pre>!&gt; Tall-Skinny QR (TSQR) performs QR by a sequence of orthogonal transformations,
!&gt; representing Q as a product of other orthogonal matrices
!&gt;   Q = Q(1) * Q(2) * . . . * Q(k)
!&gt; where each Q(i) zeros out subdiagonal entries of a block of MB rows of A:
!&gt;   Q(1) zeros out the subdiagonal entries of rows 1:MB of A
!&gt;   Q(2) zeros out the bottom MB-N rows of rows [1:N,MB+1:2*MB-N] of A
!&gt;   Q(3) zeros out the bottom MB-N rows of rows [1:N,2*MB-N+1:3*MB-2*N] of A
!&gt;   . . .
!&gt;
!&gt; Q(1) is computed by GEQRT, which represents Q(1) by Householder vectors
!&gt; stored under the diagonal of rows 1:MB of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,1:N).
!&gt; For more information see Further Details in GEQRT.
!&gt;
!&gt; Q(i) for i&gt;1 is computed by TPQRT, which represents Q(i) by Householder vectors
!&gt; stored in rows [(i-1)*(MB-N)+N+1:i*(MB-N)+N] of A, and by upper triangular
!&gt; block reflectors, stored in array T(1:LDT,(i-1)*N+1:i*N).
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
