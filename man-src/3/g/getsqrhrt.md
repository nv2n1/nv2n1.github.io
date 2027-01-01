---
title: "getsqrhrt(3)"
name: "getsqrhrt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getsqrhrt/"
description: "getsqrhrt – getsqrhrt: tall-skinny QR factor, with Householder reconstruction"
---

<p>getsqrhrt – getsqrhrt: tall-skinny QR factor, with Householder reconstruction</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgetsqrhrt (m, n, mb1, nb1, nb2, a, lda, t, ldt, work, lwork, info) CGETSQRHRT subroutine dgetsqrhrt (m, n, mb1, nb1, nb2, a, lda, t, ldt, work, lwork, info) DGETSQRHRT subroutine sgetsqrhrt (m, n, mb1, nb1, nb2, a, lda, t, ldt, work, lwork, info) SGETSQRHRT subroutine zgetsqrhrt (m, n, mb1, nb1, nb2, a, lda, t, ldt, work, lwork, info) ZGETSQRHRT</p> <h2>Function Documentation</h2> <h3>subroutine cgetsqrhrt (integer m, integer n, integer mb1, integer nb1, integer nb2, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGETSQRHRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGETSQRHRT computes a NB2-sized column blocked QR-factorization
!&gt; of a complex M-by-N matrix A with M &gt;= N,
!&gt;
!&gt;    A = Q * R.
!&gt;
!&gt; The routine uses internally a NB1-sized column blocked and MB1-sized
!&gt; row blocked TSQR-factorization and perfors the reconstruction
!&gt; of the Householder vectors from the TSQR output. The routine also
!&gt; converts the R_tsqr factor from the TSQR-factorization output into
!&gt; the R factor that corresponds to the Householder QR-factorization,
!&gt;
!&gt;    A = Q_tsqr * R_tsqr = Q * R.
!&gt;
!&gt; The output Q and R factors are stored in the same format as in CGEQRT
!&gt; (Q is in blocked compact WY-representation). See the documentation
!&gt; of CGEQRT for more details on the format.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB1</i></p>

<pre>!&gt;          MB1 is INTEGER
!&gt;          The row block size to be used in the blocked TSQR.
!&gt;          MB1 &gt; N.
!&gt; </pre>
<p><i>NB1</i></p>

<pre>!&gt;          NB1 is INTEGER
!&gt;          The column block size to be used in the blocked TSQR.
!&gt;          N &gt;= NB1 &gt;= 1.
!&gt; </pre>
<p><i>NB2</i></p>

<pre>!&gt;          NB2 is INTEGER
!&gt;          The block size to be used in the blocked QR that is
!&gt;          output. NB2 &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;
!&gt;          On entry: an M-by-N matrix A.
!&gt;
!&gt;          On exit:
!&gt;           a) the elements on and above the diagonal
!&gt;              of the array contain the N-by-N upper-triangular
!&gt;              matrix R corresponding to the Householder QR;
!&gt;           b) the elements below the diagonal represent Q by
!&gt;              the columns of blocked V (compact WY-representation).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,N))
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If MIN(M,N) = 0, LWORK &gt;= 1, else
!&gt;          LWORK &gt;= MAX( 1, LWT + LW1, MAX( LWT+N*N+LW2, LWT+N*N+N ) ),
!&gt;          where
!&gt;             NUM_ALL_ROW_BLOCKS = CEIL((M-N)/(MB1-N)),
!&gt;             NB1LOCAL = MIN(NB1,N).
!&gt;             LWT = NUM_ALL_ROW_BLOCKS * N * NB1LOCAL,
!&gt;             LW1 = NB1LOCAL * N,
!&gt;             LW2 = NB1LOCAL * MAX( NB1LOCAL, ( N - NB1LOCAL ) ).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed.
!&gt;          The routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2020, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine dgetsqrhrt (integer m, integer n, integer mb1, integer nb1, integer nb2, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGETSQRHRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGETSQRHRT computes a NB2-sized column blocked QR-factorization
!&gt; of a real M-by-N matrix A with M &gt;= N,
!&gt;
!&gt;    A = Q * R.
!&gt;
!&gt; The routine uses internally a NB1-sized column blocked and MB1-sized
!&gt; row blocked TSQR-factorization and perfors the reconstruction
!&gt; of the Householder vectors from the TSQR output. The routine also
!&gt; converts the R_tsqr factor from the TSQR-factorization output into
!&gt; the R factor that corresponds to the Householder QR-factorization,
!&gt;
!&gt;    A = Q_tsqr * R_tsqr = Q * R.
!&gt;
!&gt; The output Q and R factors are stored in the same format as in DGEQRT
!&gt; (Q is in blocked compact WY-representation). See the documentation
!&gt; of DGEQRT for more details on the format.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB1</i></p>

<pre>!&gt;          MB1 is INTEGER
!&gt;          The row block size to be used in the blocked TSQR.
!&gt;          MB1 &gt; N.
!&gt; </pre>
<p><i>NB1</i></p>

<pre>!&gt;          NB1 is INTEGER
!&gt;          The column block size to be used in the blocked TSQR.
!&gt;          N &gt;= NB1 &gt;= 1.
!&gt; </pre>
<p><i>NB2</i></p>

<pre>!&gt;          NB2 is INTEGER
!&gt;          The block size to be used in the blocked QR that is
!&gt;          output. NB2 &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;
!&gt;          On entry: an M-by-N matrix A.
!&gt;
!&gt;          On exit:
!&gt;           a) the elements on and above the diagonal
!&gt;              of the array contain the N-by-N upper-triangular
!&gt;              matrix R corresponding to the Householder QR;
!&gt;           b) the elements below the diagonal represent Q by
!&gt;              the columns of blocked V (compact WY-representation).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,N))
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If MIN(M,N) = 0, LWORK &gt;= 1, else
!&gt;          LWORK &gt;= MAX( 1, LWT + LW1, MAX( LWT+N*N+LW2, LWT+N*N+N ) ),
!&gt;          where
!&gt;             NUM_ALL_ROW_BLOCKS = CEIL((M-N)/(MB1-N)),
!&gt;             NB1LOCAL = MIN(NB1,N).
!&gt;             LWT = NUM_ALL_ROW_BLOCKS * N * NB1LOCAL,
!&gt;             LW1 = NB1LOCAL * N,
!&gt;             LW2 = NB1LOCAL * MAX( NB1LOCAL, ( N - NB1LOCAL ) ).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed.
!&gt;          The routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2020, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine sgetsqrhrt (integer m, integer n, integer mb1, integer nb1, integer nb2, real, dimension( lda, * ) a, integer lda, real, dimension( ldt, * ) t, integer ldt, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGETSQRHRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGETSQRHRT computes a NB2-sized column blocked QR-factorization
!&gt; of a complex M-by-N matrix A with M &gt;= N,
!&gt;
!&gt;    A = Q * R.
!&gt;
!&gt; The routine uses internally a NB1-sized column blocked and MB1-sized
!&gt; row blocked TSQR-factorization and perfors the reconstruction
!&gt; of the Householder vectors from the TSQR output. The routine also
!&gt; converts the R_tsqr factor from the TSQR-factorization output into
!&gt; the R factor that corresponds to the Householder QR-factorization,
!&gt;
!&gt;    A = Q_tsqr * R_tsqr = Q * R.
!&gt;
!&gt; The output Q and R factors are stored in the same format as in SGEQRT
!&gt; (Q is in blocked compact WY-representation). See the documentation
!&gt; of SGEQRT for more details on the format.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB1</i></p>

<pre>!&gt;          MB1 is INTEGER
!&gt;          The row block size to be used in the blocked TSQR.
!&gt;          MB1 &gt; N.
!&gt; </pre>
<p><i>NB1</i></p>

<pre>!&gt;          NB1 is INTEGER
!&gt;          The column block size to be used in the blocked TSQR.
!&gt;          N &gt;= NB1 &gt;= 1.
!&gt; </pre>
<p><i>NB2</i></p>

<pre>!&gt;          NB2 is INTEGER
!&gt;          The block size to be used in the blocked QR that is
!&gt;          output. NB2 &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;
!&gt;          On entry: an M-by-N matrix A.
!&gt;
!&gt;          On exit:
!&gt;           a) the elements on and above the diagonal
!&gt;              of the array contain the N-by-N upper-triangular
!&gt;              matrix R corresponding to the Householder QR;
!&gt;           b) the elements below the diagonal represent Q by
!&gt;              the columns of blocked V (compact WY-representation).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,N))
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If MIN(M,N) = 0, LWORK &gt;= 1, else
!&gt;          LWORK &gt;= MAX( 1, LWT + LW1, MAX( LWT+N*N+LW2, LWT+N*N+N ) ),
!&gt;          where
!&gt;             NUM_ALL_ROW_BLOCKS = CEIL((M-N)/(MB1-N)),
!&gt;             NB1LOCAL = MIN(NB1,N).
!&gt;             LWT = NUM_ALL_ROW_BLOCKS * N * NB1LOCAL,
!&gt;             LW1 = NB1LOCAL * N,
!&gt;             LW2 = NB1LOCAL * MAX( NB1LOCAL, ( N - NB1LOCAL ) ).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed.
!&gt;          The routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2020, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine zgetsqrhrt (integer m, integer n, integer mb1, integer nb1, integer nb2, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGETSQRHRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGETSQRHRT computes a NB2-sized column blocked QR-factorization
!&gt; of a complex M-by-N matrix A with M &gt;= N,
!&gt;
!&gt;    A = Q * R.
!&gt;
!&gt; The routine uses internally a NB1-sized column blocked and MB1-sized
!&gt; row blocked TSQR-factorization and perfors the reconstruction
!&gt; of the Householder vectors from the TSQR output. The routine also
!&gt; converts the R_tsqr factor from the TSQR-factorization output into
!&gt; the R factor that corresponds to the Householder QR-factorization,
!&gt;
!&gt;    A = Q_tsqr * R_tsqr = Q * R.
!&gt;
!&gt; The output Q and R factors are stored in the same format as in ZGEQRT
!&gt; (Q is in blocked compact WY-representation). See the documentation
!&gt; of ZGEQRT for more details on the format.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB1</i></p>

<pre>!&gt;          MB1 is INTEGER
!&gt;          The row block size to be used in the blocked TSQR.
!&gt;          MB1 &gt; N.
!&gt; </pre>
<p><i>NB1</i></p>

<pre>!&gt;          NB1 is INTEGER
!&gt;          The column block size to be used in the blocked TSQR.
!&gt;          N &gt;= NB1 &gt;= 1.
!&gt; </pre>
<p><i>NB2</i></p>

<pre>!&gt;          NB2 is INTEGER
!&gt;          The block size to be used in the blocked QR that is
!&gt;          output. NB2 &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;
!&gt;          On entry: an M-by-N matrix A.
!&gt;
!&gt;          On exit:
!&gt;           a) the elements on and above the diagonal
!&gt;              of the array contain the N-by-N upper-triangular
!&gt;              matrix R corresponding to the Householder QR;
!&gt;           b) the elements below the diagonal represent Q by
!&gt;              the columns of blocked V (compact WY-representation).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,N))
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If MIN(M,N) = 0, LWORK &gt;= 1, else
!&gt;          LWORK &gt;= MAX( 1, LWT + LW1, MAX( LWT+N*N+LW2, LWT+N*N+N ) ),
!&gt;          where
!&gt;             NUM_ALL_ROW_BLOCKS = CEIL((M-N)/(MB1-N)),
!&gt;             NB1LOCAL = MIN(NB1,N).
!&gt;             LWT = NUM_ALL_ROW_BLOCKS * N * NB1LOCAL,
!&gt;             LW1 = NB1LOCAL * N,
!&gt;             LW2 = NB1LOCAL * MAX( NB1LOCAL, ( N - NB1LOCAL ) ).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed.
!&gt;          The routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2020, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
