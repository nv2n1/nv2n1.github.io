---
title: "tplqt(3)"
name: "tplqt"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tplqt/"
description: "tplqt – tplqt: QR factor"
---

<p>tplqt – tplqt: QR factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctplqt (m, n, l, mb, a, lda, b, ldb, t, ldt, work, info) CTPLQT subroutine dtplqt (m, n, l, mb, a, lda, b, ldb, t, ldt, work, info) DTPLQT subroutine stplqt (m, n, l, mb, a, lda, b, ldb, t, ldt, work, info) STPLQT subroutine ztplqt (m, n, l, mb, a, lda, b, ldb, t, ldt, work, info) ZTPLQT</p> <h2>Function Documentation</h2> <h3>subroutine ctplqt (integer m, integer n, integer l, integer mb, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( * ) work, integer info)</h3>
<p><b>CTPLQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPLQT computes a blocked LQ factorization of a complex
!&gt;  matrix C, which is composed of a
!&gt; triangular block A and pentagonal block B, using the compact
!&gt; WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B, and the order of the
!&gt;          triangular matrix A.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the lower trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size to be used in the blocked QR.  M &gt;= MB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,M)
!&gt;          On entry, the lower triangular M-by-M matrix A.
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the lower triangular matrix L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the pentagonal M-by-N matrix B.  The first N-L columns
!&gt;          are rectangular, and the last L columns are lower trapezoidal.
!&gt;          On exit, B contains the pentagonal matrix V.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,N)
!&gt;          The lower triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MB*M)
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
!&gt;  The input matrix C is a M-by-(M+N) matrix
!&gt;
!&gt;               C = [ A ] [ B ]
!&gt;
!&gt;
!&gt;  where A is an lower triangular M-by-M matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a M-by-(N-L) rectangular matrix B1 on left of a M-by-L
!&gt;  upper trapezoidal matrix B2:
!&gt;          [ B ] = [ B1 ] [ B2 ]
!&gt;                   [ B1 ]  &lt;- M-by-(N-L) rectangular
!&gt;                   [ B2 ]  &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The lower trapezoidal matrix B2 consists of the first L columns of a
!&gt;  M-by-M lower triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is lower triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal (of A) in the M-by-(M+N) input matrix C
!&gt;            [ C ] = [ A ] [ B ]
!&gt;                   [ A ]  &lt;- lower triangular M-by-M
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;            [ W ] = [ I ] [ V ]
!&gt;                   [ I ]  &lt;- identity, M-by-M
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;            [ V ] = [ V1 ] [ V2 ]
!&gt;                   [ V1 ] &lt;- M-by-(N-L) rectangular
!&gt;                   [ V2 ] &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The rows of V represent the vectors which define the H(i)'s.
!&gt;
!&gt;  The number of blocks is B = ceiling(M/MB), where each
!&gt;  block is of order MB except for the last block, which is of order
!&gt;  IB = M - (M-1)*MB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The MB-by-MB (and IB-by-IB
!&gt;  for the last block) T's are stored in the MB-by-N matrix T as
!&gt;
!&gt;               T = [T1 T2 ... TB].
!&gt; </pre> <h3>subroutine dtplqt (integer m, integer n, integer l, integer mb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( * ) work, integer info)</h3>
<p><b>DTPLQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPLQT computes a blocked LQ factorization of a real
!&gt;  matrix C, which is composed of a
!&gt; triangular block A and pentagonal block B, using the compact
!&gt; WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B, and the order of the
!&gt;          triangular matrix A.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the lower trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size to be used in the blocked QR.  M &gt;= MB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,M)
!&gt;          On entry, the lower triangular M-by-M matrix A.
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the lower triangular matrix L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the pentagonal M-by-N matrix B.  The first N-L columns
!&gt;          are rectangular, and the last L columns are lower trapezoidal.
!&gt;          On exit, B contains the pentagonal matrix V.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,N)
!&gt;          The lower triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MB*M)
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
!&gt;  The input matrix C is a M-by-(M+N) matrix
!&gt;
!&gt;               C = [ A ] [ B ]
!&gt;
!&gt;
!&gt;  where A is an lower triangular M-by-M matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a M-by-(N-L) rectangular matrix B1 on left of a M-by-L
!&gt;  upper trapezoidal matrix B2:
!&gt;          [ B ] = [ B1 ] [ B2 ]
!&gt;                   [ B1 ]  &lt;- M-by-(N-L) rectangular
!&gt;                   [ B2 ]  &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The lower trapezoidal matrix B2 consists of the first L columns of a
!&gt;  M-by-M lower triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is lower triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal (of A) in the M-by-(M+N) input matrix C
!&gt;            [ C ] = [ A ] [ B ]
!&gt;                   [ A ]  &lt;- lower triangular M-by-M
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;            [ W ] = [ I ] [ V ]
!&gt;                   [ I ]  &lt;- identity, M-by-M
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;            [ V ] = [ V1 ] [ V2 ]
!&gt;                   [ V1 ] &lt;- M-by-(N-L) rectangular
!&gt;                   [ V2 ] &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The rows of V represent the vectors which define the H(i)'s.
!&gt;
!&gt;  The number of blocks is B = ceiling(M/MB), where each
!&gt;  block is of order MB except for the last block, which is of order
!&gt;  IB = M - (M-1)*MB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The MB-by-MB (and IB-by-IB
!&gt;  for the last block) T's are stored in the MB-by-N matrix T as
!&gt;
!&gt;               T = [T1 T2 ... TB].
!&gt; </pre> <h3>subroutine stplqt (integer m, integer n, integer l, integer mb, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldt, * ) t, integer ldt, real, dimension( * ) work, integer info)</h3>
<p><b>STPLQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPLQT computes a blocked LQ factorization of a real
!&gt;  matrix C, which is composed of a
!&gt; triangular block A and pentagonal block B, using the compact
!&gt; WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B, and the order of the
!&gt;          triangular matrix A.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the lower trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size to be used in the blocked QR.  M &gt;= MB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,M)
!&gt;          On entry, the lower triangular M-by-M matrix A.
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the lower triangular matrix L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the pentagonal M-by-N matrix B.  The first N-L columns
!&gt;          are rectangular, and the last L columns are lower trapezoidal.
!&gt;          On exit, B contains the pentagonal matrix V.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,N)
!&gt;          The lower triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MB*M)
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
!&gt;  The input matrix C is a M-by-(M+N) matrix
!&gt;
!&gt;               C = [ A ] [ B ]
!&gt;
!&gt;
!&gt;  where A is an lower triangular M-by-M matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a M-by-(N-L) rectangular matrix B1 on left of a M-by-L
!&gt;  upper trapezoidal matrix B2:
!&gt;          [ B ] = [ B1 ] [ B2 ]
!&gt;                   [ B1 ]  &lt;- M-by-(N-L) rectangular
!&gt;                   [ B2 ]  &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The lower trapezoidal matrix B2 consists of the first L columns of a
!&gt;  M-by-M lower triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is lower triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal (of A) in the M-by-(M+N) input matrix C
!&gt;            [ C ] = [ A ] [ B ]
!&gt;                   [ A ]  &lt;- lower triangular M-by-M
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;            [ W ] = [ I ] [ V ]
!&gt;                   [ I ]  &lt;- identity, M-by-M
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;            [ V ] = [ V1 ] [ V2 ]
!&gt;                   [ V1 ] &lt;- M-by-(N-L) rectangular
!&gt;                   [ V2 ] &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The rows of V represent the vectors which define the H(i)'s.
!&gt;
!&gt;  The number of blocks is B = ceiling(M/MB), where each
!&gt;  block is of order MB except for the last block, which is of order
!&gt;  IB = M - (M-1)*MB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The MB-by-MB (and IB-by-IB
!&gt;  for the last block) T's are stored in the MB-by-N matrix T as
!&gt;
!&gt;               T = [T1 T2 ... TB].
!&gt; </pre> <h3>subroutine ztplqt (integer m, integer n, integer l, integer mb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZTPLQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPLQT computes a blocked LQ factorization of a complex
!&gt;  matrix C, which is composed of a
!&gt; triangular block A and pentagonal block B, using the compact
!&gt; WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B, and the order of the
!&gt;          triangular matrix A.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the lower trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size to be used in the blocked QR.  M &gt;= MB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,M)
!&gt;          On entry, the lower triangular M-by-M matrix A.
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the lower triangular matrix L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the pentagonal M-by-N matrix B.  The first N-L columns
!&gt;          are rectangular, and the last L columns are lower trapezoidal.
!&gt;          On exit, B contains the pentagonal matrix V.  See Further Details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,N)
!&gt;          The lower triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MB*M)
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
!&gt;  The input matrix C is a M-by-(M+N) matrix
!&gt;
!&gt;               C = [ A ] [ B ]
!&gt;
!&gt;
!&gt;  where A is an lower triangular M-by-M matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a M-by-(N-L) rectangular matrix B1 on left of a M-by-L
!&gt;  upper trapezoidal matrix B2:
!&gt;          [ B ] = [ B1 ] [ B2 ]
!&gt;                   [ B1 ]  &lt;- M-by-(N-L) rectangular
!&gt;                   [ B2 ]  &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The lower trapezoidal matrix B2 consists of the first L columns of a
!&gt;  M-by-M lower triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is lower triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal (of A) in the M-by-(M+N) input matrix C
!&gt;            [ C ] = [ A ] [ B ]
!&gt;                   [ A ]  &lt;- lower triangular M-by-M
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;            [ W ] = [ I ] [ V ]
!&gt;                   [ I ]  &lt;- identity, M-by-M
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;            [ V ] = [ V1 ] [ V2 ]
!&gt;                   [ V1 ] &lt;- M-by-(N-L) rectangular
!&gt;                   [ V2 ] &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The rows of V represent the vectors which define the H(i)'s.
!&gt;
!&gt;  The number of blocks is B = ceiling(M/MB), where each
!&gt;  block is of order MB except for the last block, which is of order
!&gt;  IB = M - (M-1)*MB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The MB-by-MB (and IB-by-IB
!&gt;  for the last block) T's are stored in the MB-by-N matrix T as
!&gt;
!&gt;               T = [T1 T2 ... TB].
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
