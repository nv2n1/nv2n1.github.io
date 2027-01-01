---
title: "tpqrt(3)"
name: "tpqrt"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpqrt/"
description: "tpqrt – tpqrt: QR factor"
---

<p>tpqrt – tpqrt: QR factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctpqrt (m, n, l, nb, a, lda, b, ldb, t, ldt, work, info) CTPQRT subroutine dtpqrt (m, n, l, nb, a, lda, b, ldb, t, ldt, work, info) DTPQRT subroutine stpqrt (m, n, l, nb, a, lda, b, ldb, t, ldt, work, info) STPQRT subroutine ztpqrt (m, n, l, nb, a, lda, b, ldb, t, ldt, work, info) ZTPQRT</p> <h2>Function Documentation</h2> <h3>subroutine ctpqrt (integer m, integer n, integer l, integer nb, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( * ) work, integer info)</h3>
<p><b>CTPQRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPQRT computes a blocked QR factorization of a complex
!&gt;  matrix C, which is composed of a
!&gt; triangular block A and pentagonal block B, using the compact
!&gt; WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B, and the order of the
!&gt;          triangular matrix A.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the upper trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The block size to be used in the blocked QR.  N &gt;= NB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the upper triangular N-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the upper triangular matrix R.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the pentagonal M-by-N matrix B.  The first M-L rows
!&gt;          are rectangular, and the last L rows are upper trapezoidal.
!&gt;          On exit, B contains the pentagonal matrix V.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,N)
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (NB*N)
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
!&gt;  The input matrix C is a (N+M)-by-N matrix
!&gt;
!&gt;               C = [ A ]
!&gt;                   [ B ]
!&gt;
!&gt;  where A is an upper triangular N-by-N matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a (M-L)-by-N rectangular matrix B1 on top of a L-by-N
!&gt;  upper trapezoidal matrix B2:
!&gt;
!&gt;               B = [ B1 ]  &lt;- (M-L)-by-N rectangular
!&gt;                   [ B2 ]  &lt;-     L-by-N upper trapezoidal.
!&gt;
!&gt;  The upper trapezoidal matrix B2 consists of the first L rows of a
!&gt;  N-by-N upper triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is upper triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th column
!&gt;  below the diagonal (of A) in the (N+M)-by-N input matrix C
!&gt;
!&gt;               C = [ A ]  &lt;- upper triangular N-by-N
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;
!&gt;               W = [ I ]  &lt;- identity, N-by-N
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;
!&gt;               V = [ V1 ] &lt;- (M-L)-by-N rectangular
!&gt;                   [ V2 ] &lt;-     L-by-N upper trapezoidal.
!&gt;
!&gt;  The columns of V represent the vectors which define the H(i)'s.
!&gt;
!&gt;  The number of blocks is B = ceiling(N/NB), where each
!&gt;  block is of order NB except for the last block, which is of order
!&gt;  IB = N - (B-1)*NB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The NB-by-NB (and IB-by-IB
!&gt;  for the last block) T's are stored in the NB-by-N matrix T as
!&gt;
!&gt;               T = [T1 T2 ... TB].
!&gt; </pre> <h3>subroutine dtpqrt (integer m, integer n, integer l, integer nb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( * ) work, integer info)</h3>
<p><b>DTPQRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPQRT computes a blocked QR factorization of a real
!&gt;  matrix C, which is composed of a
!&gt; triangular block A and pentagonal block B, using the compact
!&gt; WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B, and the order of the
!&gt;          triangular matrix A.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the upper trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The block size to be used in the blocked QR.  N &gt;= NB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the upper triangular N-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the upper triangular matrix R.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the pentagonal M-by-N matrix B.  The first M-L rows
!&gt;          are rectangular, and the last L rows are upper trapezoidal.
!&gt;          On exit, B contains the pentagonal matrix V.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,N)
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (NB*N)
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
!&gt;  The input matrix C is a (N+M)-by-N matrix
!&gt;
!&gt;               C = [ A ]
!&gt;                   [ B ]
!&gt;
!&gt;  where A is an upper triangular N-by-N matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a (M-L)-by-N rectangular matrix B1 on top of a L-by-N
!&gt;  upper trapezoidal matrix B2:
!&gt;
!&gt;               B = [ B1 ]  &lt;- (M-L)-by-N rectangular
!&gt;                   [ B2 ]  &lt;-     L-by-N upper trapezoidal.
!&gt;
!&gt;  The upper trapezoidal matrix B2 consists of the first L rows of a
!&gt;  N-by-N upper triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is upper triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th column
!&gt;  below the diagonal (of A) in the (N+M)-by-N input matrix C
!&gt;
!&gt;               C = [ A ]  &lt;- upper triangular N-by-N
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;
!&gt;               W = [ I ]  &lt;- identity, N-by-N
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;
!&gt;               V = [ V1 ] &lt;- (M-L)-by-N rectangular
!&gt;                   [ V2 ] &lt;-     L-by-N upper trapezoidal.
!&gt;
!&gt;  The columns of V represent the vectors which define the H(i)'s.
!&gt;
!&gt;  The number of blocks is B = ceiling(N/NB), where each
!&gt;  block is of order NB except for the last block, which is of order
!&gt;  IB = N - (B-1)*NB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The NB-by-NB (and IB-by-IB
!&gt;  for the last block) T's are stored in the NB-by-N matrix T as
!&gt;
!&gt;               T = [T1 T2 ... TB].
!&gt; </pre> <h3>subroutine stpqrt (integer m, integer n, integer l, integer nb, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldt, * ) t, integer ldt, real, dimension( * ) work, integer info)</h3>
<p><b>STPQRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPQRT computes a blocked QR factorization of a real
!&gt;  matrix C, which is composed of a
!&gt; triangular block A and pentagonal block B, using the compact
!&gt; WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B, and the order of the
!&gt;          triangular matrix A.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the upper trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The block size to be used in the blocked QR.  N &gt;= NB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the upper triangular N-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the upper triangular matrix R.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the pentagonal M-by-N matrix B.  The first M-L rows
!&gt;          are rectangular, and the last L rows are upper trapezoidal.
!&gt;          On exit, B contains the pentagonal matrix V.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,N)
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (NB*N)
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
!&gt;  The input matrix C is a (N+M)-by-N matrix
!&gt;
!&gt;               C = [ A ]
!&gt;                   [ B ]
!&gt;
!&gt;  where A is an upper triangular N-by-N matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a (M-L)-by-N rectangular matrix B1 on top of a L-by-N
!&gt;  upper trapezoidal matrix B2:
!&gt;
!&gt;               B = [ B1 ]  &lt;- (M-L)-by-N rectangular
!&gt;                   [ B2 ]  &lt;-     L-by-N upper trapezoidal.
!&gt;
!&gt;  The upper trapezoidal matrix B2 consists of the first L rows of a
!&gt;  N-by-N upper triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is upper triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th column
!&gt;  below the diagonal (of A) in the (N+M)-by-N input matrix C
!&gt;
!&gt;               C = [ A ]  &lt;- upper triangular N-by-N
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;
!&gt;               W = [ I ]  &lt;- identity, N-by-N
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;
!&gt;               V = [ V1 ] &lt;- (M-L)-by-N rectangular
!&gt;                   [ V2 ] &lt;-     L-by-N upper trapezoidal.
!&gt;
!&gt;  The columns of V represent the vectors which define the H(i)'s.
!&gt;
!&gt;  The number of blocks is B = ceiling(N/NB), where each
!&gt;  block is of order NB except for the last block, which is of order
!&gt;  IB = N - (B-1)*NB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The NB-by-NB (and IB-by-IB
!&gt;  for the last block) T's are stored in the NB-by-N matrix T as
!&gt;
!&gt;               T = [T1 T2 ... TB].
!&gt; </pre> <h3>subroutine ztpqrt (integer m, integer n, integer l, integer nb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZTPQRT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPQRT computes a blocked QR factorization of a complex
!&gt;  matrix C, which is composed of a
!&gt; triangular block A and pentagonal block B, using the compact
!&gt; WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B, and the order of the
!&gt;          triangular matrix A.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the upper trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The block size to be used in the blocked QR.  N &gt;= NB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the upper triangular N-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the upper triangular matrix R.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the pentagonal M-by-N matrix B.  The first M-L rows
!&gt;          are rectangular, and the last L rows are upper trapezoidal.
!&gt;          On exit, B contains the pentagonal matrix V.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,N)
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (NB*N)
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
!&gt;  The input matrix C is a (N+M)-by-N matrix
!&gt;
!&gt;               C = [ A ]
!&gt;                   [ B ]
!&gt;
!&gt;  where A is an upper triangular N-by-N matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a (M-L)-by-N rectangular matrix B1 on top of a L-by-N
!&gt;  upper trapezoidal matrix B2:
!&gt;
!&gt;               B = [ B1 ]  &lt;- (M-L)-by-N rectangular
!&gt;                   [ B2 ]  &lt;-     L-by-N upper trapezoidal.
!&gt;
!&gt;  The upper trapezoidal matrix B2 consists of the first L rows of a
!&gt;  N-by-N upper triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is upper triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th column
!&gt;  below the diagonal (of A) in the (N+M)-by-N input matrix C
!&gt;
!&gt;               C = [ A ]  &lt;- upper triangular N-by-N
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;
!&gt;               W = [ I ]  &lt;- identity, N-by-N
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;
!&gt;               V = [ V1 ] &lt;- (M-L)-by-N rectangular
!&gt;                   [ V2 ] &lt;-     L-by-N upper trapezoidal.
!&gt;
!&gt;  The columns of V represent the vectors which define the H(i)'s.
!&gt;
!&gt;  The number of blocks is B = ceiling(N/NB), where each
!&gt;  block is of order NB except for the last block, which is of order
!&gt;  IB = N - (B-1)*NB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The NB-by-NB (and IB-by-IB
!&gt;  for the last block) T's are stored in the NB-by-N matrix T as
!&gt;
!&gt;               T = [T1 T2 ... TB].
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
