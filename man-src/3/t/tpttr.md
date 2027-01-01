---
title: "tpttr(3)"
name: "tpttr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpttr/"
description: "tpttr – tpttr: triangular matrix, packed (tp) to full (tr)"
---

<p>tpttr – tpttr: triangular matrix, packed (tp) to full (tr)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctpttr (uplo, n, ap, a, lda, info) CTPTTR copies a triangular matrix from the standard packed format (TP) to the standard full format (TR). subroutine dtpttr (uplo, n, ap, a, lda, info) DTPTTR copies a triangular matrix from the standard packed format (TP) to the standard full format (TR). subroutine stpttr (uplo, n, ap, a, lda, info) STPTTR copies a triangular matrix from the standard packed format (TP) to the standard full format (TR). subroutine ztpttr (uplo, n, ap, a, lda, info) ZTPTTR copies a triangular matrix from the standard packed format (TP) to the standard full format (TR).</p> <h2>Function Documentation</h2> <h3>subroutine ctpttr (character uplo, integer n, complex, dimension( * ) ap, complex, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>CTPTTR</b> copies a triangular matrix from the standard packed format (TP) to the standard full format (TR).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPTTR copies a triangular matrix A from standard packed format (TP)
!&gt; to standard full format (TR).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular.
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension ( N*(N+1)/2 ),
!&gt;          On entry, the upper or lower triangular matrix A, packed
!&gt;          columnwise in a linear array. The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;          On exit, the triangular matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dtpttr (character uplo, integer n, double precision, dimension( * ) ap, double precision, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>DTPTTR</b> copies a triangular matrix from the standard packed format (TP) to the standard full format (TR).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPTTR copies a triangular matrix A from standard packed format (TP)
!&gt; to standard full format (TR).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular.
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension ( N*(N+1)/2 ),
!&gt;          On entry, the upper or lower triangular matrix A, packed
!&gt;          columnwise in a linear array. The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, N )
!&gt;          On exit, the triangular matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine stpttr (character uplo, integer n, real, dimension( * ) ap, real, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>STPTTR</b> copies a triangular matrix from the standard packed format (TP) to the standard full format (TR).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPTTR copies a triangular matrix A from standard packed format (TP)
!&gt; to standard full format (TR).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular.
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension ( N*(N+1)/2 ),
!&gt;          On entry, the upper or lower triangular matrix A, packed
!&gt;          columnwise in a linear array. The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, N )
!&gt;          On exit, the triangular matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ztpttr (character uplo, integer n, complex*16, dimension( * ) ap, complex*16, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>ZTPTTR</b> copies a triangular matrix from the standard packed format (TP) to the standard full format (TR).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPTTR copies a triangular matrix A from standard packed format (TP)
!&gt; to standard full format (TR).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular.
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension ( N*(N+1)/2 ),
!&gt;          On entry, the upper or lower triangular matrix A, packed
!&gt;          columnwise in a linear array. The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;          On exit, the triangular matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
