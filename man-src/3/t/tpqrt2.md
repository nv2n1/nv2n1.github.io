---
title: "tpqrt2(3)"
name: "tpqrt2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpqrt2/"
description: "tpqrt2 – tpqrt2: QR factor, level 2"
---

<p>tpqrt2 – tpqrt2: QR factor, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctpqrt2 (m, n, l, a, lda, b, ldb, t, ldt, info) CTPQRT2 computes a QR factorization of a real or complex triangular-pentagonal"matrix,whichiscomposedofatriangularblockandapentagonalblock,usingthecompactWYrepresentationforQ. subroutine dtpqrt2 (m, n, l, a, lda, b, ldb, t, ldt, info) DTPQRT2 computes a QR factorization of a real or complex triangular-pentagonal"matrix,whichiscomposedofatriangularblockandapentagonalblock,usingthecompactWYrepresentationforQ. subroutine stpqrt2 (m, n, l, a, lda, b, ldb, t, ldt, info) STPQRT2 computes a QR factorization of a real or complex triangular-pentagonal"matrix,whichiscomposedofatriangularblockandapentagonalblock,usingthecompactWYrepresentationforQ. subroutine ztpqrt2 (m, n, l, a, lda, b, ldb, t, ldt, info) ZTPQRT2 computes a QR factorization of a real or complex triangular-pentagonal"matrix,whichiscomposedofatriangularblockandapentagonalblock,usingthecompactWYrepresentationforQ.</p> <h2>Function Documentation</h2> <h3>subroutine ctpqrt2 (integer m, integer n, integer l, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>CTPQRT2</b> computes a QR factorization of a real or complex &quot;triangular-pentagonal&quot; matrix, which is composed of a triangular block and a pentagonal block, using the compact WY representation for Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPQRT2 computes a QR factorization of a complex 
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
!&gt;          The number of rows of the upper trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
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
!&gt;          The N-by-N upper triangular factor T of the block reflector.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,N)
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
!&gt;  The (M+N)-by-(M+N) block reflector H is then given by
!&gt;
!&gt;               H = I - W * T * W**H
!&gt;
!&gt;  where W**H is the conjugate transpose of W and T is the upper triangular
!&gt;  factor of the block reflector.
!&gt; </pre> <h3>subroutine dtpqrt2 (integer m, integer n, integer l, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>DTPQRT2</b> computes a QR factorization of a real or complex &quot;triangular-pentagonal&quot; matrix, which is composed of a triangular block and a pentagonal block, using the compact WY representation for Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPQRT2 computes a QR factorization of a real 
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
!&gt;          The number of rows of the upper trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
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
!&gt;          The N-by-N upper triangular factor T of the block reflector.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,N)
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
!&gt;  The (M+N)-by-(M+N) block reflector H is then given by
!&gt;
!&gt;               H = I - W * T * W**T
!&gt;
!&gt;  where W^H is the conjugate transpose of W and T is the upper triangular
!&gt;  factor of the block reflector.
!&gt; </pre> <h3>subroutine stpqrt2 (integer m, integer n, integer l, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>STPQRT2</b> computes a QR factorization of a real or complex &quot;triangular-pentagonal&quot; matrix, which is composed of a triangular block and a pentagonal block, using the compact WY representation for Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPQRT2 computes a QR factorization of a real 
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
!&gt;          The number of rows of the upper trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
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
!&gt;          The N-by-N upper triangular factor T of the block reflector.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,N)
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
!&gt;  The (M+N)-by-(M+N) block reflector H is then given by
!&gt;
!&gt;               H = I - W * T * W^H
!&gt;
!&gt;  where W^H is the conjugate transpose of W and T is the upper triangular
!&gt;  factor of the block reflector.
!&gt; </pre> <h3>subroutine ztpqrt2 (integer m, integer n, integer l, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>ZTPQRT2</b> computes a QR factorization of a real or complex &quot;triangular-pentagonal&quot; matrix, which is composed of a triangular block and a pentagonal block, using the compact WY representation for Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPQRT2 computes a QR factorization of a complex 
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
!&gt;          The number of rows of the upper trapezoidal part of B.
!&gt;          MIN(M,N) &gt;= L &gt;= 0.  See Further Details.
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
!&gt;          The N-by-N upper triangular factor T of the block reflector.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,N)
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
!&gt;  The (M+N)-by-(M+N) block reflector H is then given by
!&gt;
!&gt;               H = I - W * T * W**H
!&gt;
!&gt;  where W**H is the conjugate transpose of W and T is the upper triangular
!&gt;  factor of the block reflector.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
