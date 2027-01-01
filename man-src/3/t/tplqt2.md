---
title: "tplqt2(3)"
name: "tplqt2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tplqt2/"
description: "tplqt2 – tplqt2: QR factor, level 2"
---

<p>tplqt2 – tplqt2: QR factor, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctplqt2 (m, n, l, a, lda, b, ldb, t, ldt, info) CTPLQT2 subroutine dtplqt2 (m, n, l, a, lda, b, ldb, t, ldt, info) DTPLQT2 computes a LQ factorization of a real or complex triangular-pentagonal"matrix,whichiscomposedofatriangularblockandapentagonalblock,usingthecompactWYrepresentationforQ. subroutine stplqt2 (m, n, l, a, lda, b, ldb, t, ldt, info) STPLQT2 computes a LQ factorization of a real or complex triangular-pentagonal"matrix,whichiscomposedofatriangularblockandapentagonalblock,usingthecompactWYrepresentationforQ. subroutine ztplqt2 (m, n, l, a, lda, b, ldb, t, ldt, info) ZTPLQT2 computes a LQ factorization of a real or complex triangular-pentagonal"matrix,whichiscomposedofatriangularblockandapentagonalblock,usingthecompactWYrepresentationforQ.</p> <h2>Function Documentation</h2> <h3>subroutine ctplqt2 (integer m, integer n, integer l, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>CTPLQT2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPLQT2 computes a LQ a factorization of a complex 
!&gt; matrix C, which is composed of a triangular block A and pentagonal block B,
!&gt; using the compact WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The total number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B, and the order of
!&gt;          the triangular matrix A.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the lower trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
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

<pre>!&gt;          T is COMPLEX array, dimension (LDT,M)
!&gt;          The N-by-N upper triangular factor T of the block reflector.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,M)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The input matrix C is a M-by-(M+N) matrix
!&gt;
!&gt;               C = [ A ][ B ]
!&gt;
!&gt;
!&gt;  where A is an lower triangular M-by-M matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a M-by-(N-L) rectangular matrix B1 left of a M-by-L
!&gt;  upper trapezoidal matrix B2:
!&gt;
!&gt;               B = [ B1 ][ B2 ]
!&gt;                   [ B1 ]  &lt;-     M-by-(N-L) rectangular
!&gt;                   [ B2 ]  &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The lower trapezoidal matrix B2 consists of the first L columns of a
!&gt;  N-by-N lower triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is lower triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal (of A) in the M-by-(M+N) input matrix C
!&gt;
!&gt;               C = [ A ][ B ]
!&gt;                   [ A ]  &lt;- lower triangular M-by-M
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;
!&gt;               W = [ I ][ V ]
!&gt;                   [ I ]  &lt;- identity, M-by-M
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;
!&gt;               W = [ V1 ][ V2 ]
!&gt;                   [ V1 ] &lt;-     M-by-(N-L) rectangular
!&gt;                   [ V2 ] &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The rows of V represent the vectors which define the H(i)'s.
!&gt;  The (M+N)-by-(M+N) block reflector H is then given by
!&gt;
!&gt;               H = I - W**T * T * W
!&gt;
!&gt;  where W^H is the conjugate transpose of W and T is the upper triangular
!&gt;  factor of the block reflector.
!&gt; </pre> <h3>subroutine dtplqt2 (integer m, integer n, integer l, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>DTPLQT2</b> computes a LQ factorization of a real or complex &quot;triangular-pentagonal&quot; matrix, which is composed of a triangular block and a pentagonal block, using the compact WY representation for Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPLQT2 computes a LQ a factorization of a real 
!&gt; matrix C, which is composed of a triangular block A and pentagonal block B,
!&gt; using the compact WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The total number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B, and the order of
!&gt;          the triangular matrix A.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the lower trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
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

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,M)
!&gt;          The N-by-N upper triangular factor T of the block reflector.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,M)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The input matrix C is a M-by-(M+N) matrix
!&gt;
!&gt;               C = [ A ][ B ]
!&gt;
!&gt;
!&gt;  where A is an lower triangular M-by-M matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a M-by-(N-L) rectangular matrix B1 left of a M-by-L
!&gt;  upper trapezoidal matrix B2:
!&gt;
!&gt;               B = [ B1 ][ B2 ]
!&gt;                   [ B1 ]  &lt;-     M-by-(N-L) rectangular
!&gt;                   [ B2 ]  &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The lower trapezoidal matrix B2 consists of the first L columns of a
!&gt;  N-by-N lower triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is lower triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal (of A) in the M-by-(M+N) input matrix C
!&gt;
!&gt;               C = [ A ][ B ]
!&gt;                   [ A ]  &lt;- lower triangular M-by-M
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;
!&gt;               W = [ I ][ V ]
!&gt;                   [ I ]  &lt;- identity, M-by-M
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;
!&gt;               W = [ V1 ][ V2 ]
!&gt;                   [ V1 ] &lt;-     M-by-(N-L) rectangular
!&gt;                   [ V2 ] &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The rows of V represent the vectors which define the H(i)'s.
!&gt;  The (M+N)-by-(M+N) block reflector H is then given by
!&gt;
!&gt;               H = I - W**T * T * W
!&gt;
!&gt;  where W^H is the conjugate transpose of W and T is the upper triangular
!&gt;  factor of the block reflector.
!&gt; </pre> <h3>subroutine stplqt2 (integer m, integer n, integer l, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>STPLQT2</b> computes a LQ factorization of a real or complex &quot;triangular-pentagonal&quot; matrix, which is composed of a triangular block and a pentagonal block, using the compact WY representation for Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPLQT2 computes a LQ a factorization of a real 
!&gt; matrix C, which is composed of a triangular block A and pentagonal block B,
!&gt; using the compact WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The total number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B, and the order of
!&gt;          the triangular matrix A.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the lower trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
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

<pre>!&gt;          T is REAL array, dimension (LDT,M)
!&gt;          The N-by-N upper triangular factor T of the block reflector.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,M)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The input matrix C is a M-by-(M+N) matrix
!&gt;
!&gt;               C = [ A ][ B ]
!&gt;
!&gt;
!&gt;  where A is an lower triangular M-by-M matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a M-by-(N-L) rectangular matrix B1 left of a M-by-L
!&gt;  upper trapezoidal matrix B2:
!&gt;
!&gt;               B = [ B1 ][ B2 ]
!&gt;                   [ B1 ]  &lt;-     M-by-(N-L) rectangular
!&gt;                   [ B2 ]  &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The lower trapezoidal matrix B2 consists of the first L columns of a
!&gt;  N-by-N lower triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is lower triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal (of A) in the M-by-(M+N) input matrix C
!&gt;
!&gt;               C = [ A ][ B ]
!&gt;                   [ A ]  &lt;- lower triangular M-by-M
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;
!&gt;               W = [ I ][ V ]
!&gt;                   [ I ]  &lt;- identity, M-by-M
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;
!&gt;               W = [ V1 ][ V2 ]
!&gt;                   [ V1 ] &lt;-     M-by-(N-L) rectangular
!&gt;                   [ V2 ] &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The rows of V represent the vectors which define the H(i)'s.
!&gt;  The (M+N)-by-(M+N) block reflector H is then given by
!&gt;
!&gt;               H = I - W**T * T * W
!&gt;
!&gt;  where W^H is the conjugate transpose of W and T is the upper triangular
!&gt;  factor of the block reflector.
!&gt; </pre> <h3>subroutine ztplqt2 (integer m, integer n, integer l, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>ZTPLQT2</b> computes a LQ factorization of a real or complex &quot;triangular-pentagonal&quot; matrix, which is composed of a triangular block and a pentagonal block, using the compact WY representation for Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPLQT2 computes a LQ a factorization of a complex 
!&gt; matrix C, which is composed of a triangular block A and pentagonal block B,
!&gt; using the compact WY representation for Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The total number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix B, and the order of
!&gt;          the triangular matrix A.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of rows of the lower trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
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

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,M)
!&gt;          The N-by-N upper triangular factor T of the block reflector.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,M)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The input matrix C is a M-by-(M+N) matrix
!&gt;
!&gt;               C = [ A ][ B ]
!&gt;
!&gt;
!&gt;  where A is an lower triangular M-by-M matrix, and B is M-by-N pentagonal
!&gt;  matrix consisting of a M-by-(N-L) rectangular matrix B1 left of a M-by-L
!&gt;  upper trapezoidal matrix B2:
!&gt;
!&gt;               B = [ B1 ][ B2 ]
!&gt;                   [ B1 ]  &lt;-     M-by-(N-L) rectangular
!&gt;                   [ B2 ]  &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The lower trapezoidal matrix B2 consists of the first L columns of a
!&gt;  N-by-N lower triangular matrix, where 0 &lt;= L &lt;= MIN(M,N).  If L=0,
!&gt;  B is rectangular M-by-N; if M=L=N, B is lower triangular.
!&gt;
!&gt;  The matrix W stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal (of A) in the M-by-(M+N) input matrix C
!&gt;
!&gt;               C = [ A ][ B ]
!&gt;                   [ A ]  &lt;- lower triangular M-by-M
!&gt;                   [ B ]  &lt;- M-by-N pentagonal
!&gt;
!&gt;  so that W can be represented as
!&gt;
!&gt;               W = [ I ][ V ]
!&gt;                   [ I ]  &lt;- identity, M-by-M
!&gt;                   [ V ]  &lt;- M-by-N, same form as B.
!&gt;
!&gt;  Thus, all of information needed for W is contained on exit in B, which
!&gt;  we call V above.  Note that V has the same form as B; that is,
!&gt;
!&gt;               W = [ V1 ][ V2 ]
!&gt;                   [ V1 ] &lt;-     M-by-(N-L) rectangular
!&gt;                   [ V2 ] &lt;-     M-by-L lower trapezoidal.
!&gt;
!&gt;  The rows of V represent the vectors which define the H(i)'s.
!&gt;  The (M+N)-by-(M+N) block reflector H is then given by
!&gt;
!&gt;               H = I - W**T * T * W
!&gt;
!&gt;  where W^H is the conjugate transpose of W and T is the upper triangular
!&gt;  factor of the block reflector.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
