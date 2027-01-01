---
title: "tptri(3)"
name: "tptri"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tptri/"
description: "tptri – tptri: triangular inverse"
---

<p>tptri – tptri: triangular inverse</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctptri (uplo, diag, n, ap, info) CTPTRI subroutine dtptri (uplo, diag, n, ap, info) DTPTRI subroutine stptri (uplo, diag, n, ap, info) STPTRI subroutine ztptri (uplo, diag, n, ap, info) ZTPTRI</p> <h2>Function Documentation</h2> <h3>subroutine ctptri (character uplo, character diag, integer n, complex, dimension( * ) ap, integer info)</h3>
<p><b>CTPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPTRI computes the inverse of a complex upper or lower triangular
!&gt; matrix A stored in packed format.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangular matrix A, stored
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*((2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;          On exit, the (triangular) inverse of the original matrix, in
!&gt;          the same packed storage format.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, A(i,i) is exactly zero.  The triangular
!&gt;                matrix is singular and its inverse can not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  A triangular matrix A can be transferred to packed storage using one
!&gt;  of the following program segments:
!&gt;
!&gt;  UPLO = 'U':                      UPLO = 'L':
!&gt;
!&gt;        JC = 1                           JC = 1
!&gt;        DO 2 J = 1, N                    DO 2 J = 1, N
!&gt;           DO 1 I = 1, J                    DO 1 I = J, N
!&gt;              AP(JC+I-1) = A(I,J)              AP(JC+I-J) = A(I,J)
!&gt;      1    CONTINUE                    1    CONTINUE
!&gt;           JC = JC + J                      JC = JC + N - J + 1
!&gt;      2 CONTINUE                       2 CONTINUE
!&gt; </pre> <h3>subroutine dtptri (character uplo, character diag, integer n, double precision, dimension( * ) ap, integer info)</h3>
<p><b>DTPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPTRI computes the inverse of a real upper or lower triangular
!&gt; matrix A stored in packed format.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangular matrix A, stored
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*((2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;          On exit, the (triangular) inverse of the original matrix, in
!&gt;          the same packed storage format.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, A(i,i) is exactly zero.  The triangular
!&gt;                matrix is singular and its inverse can not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  A triangular matrix A can be transferred to packed storage using one
!&gt;  of the following program segments:
!&gt;
!&gt;  UPLO = 'U':                      UPLO = 'L':
!&gt;
!&gt;        JC = 1                           JC = 1
!&gt;        DO 2 J = 1, N                    DO 2 J = 1, N
!&gt;           DO 1 I = 1, J                    DO 1 I = J, N
!&gt;              AP(JC+I-1) = A(I,J)              AP(JC+I-J) = A(I,J)
!&gt;      1    CONTINUE                    1    CONTINUE
!&gt;           JC = JC + J                      JC = JC + N - J + 1
!&gt;      2 CONTINUE                       2 CONTINUE
!&gt; </pre> <h3>subroutine stptri (character uplo, character diag, integer n, real, dimension( * ) ap, integer info)</h3>
<p><b>STPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPTRI computes the inverse of a real upper or lower triangular
!&gt; matrix A stored in packed format.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangular matrix A, stored
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*((2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;          On exit, the (triangular) inverse of the original matrix, in
!&gt;          the same packed storage format.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, A(i,i) is exactly zero.  The triangular
!&gt;                matrix is singular and its inverse can not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  A triangular matrix A can be transferred to packed storage using one
!&gt;  of the following program segments:
!&gt;
!&gt;  UPLO = 'U':                      UPLO = 'L':
!&gt;
!&gt;        JC = 1                           JC = 1
!&gt;        DO 2 J = 1, N                    DO 2 J = 1, N
!&gt;           DO 1 I = 1, J                    DO 1 I = J, N
!&gt;              AP(JC+I-1) = A(I,J)              AP(JC+I-J) = A(I,J)
!&gt;      1    CONTINUE                    1    CONTINUE
!&gt;           JC = JC + J                      JC = JC + N - J + 1
!&gt;      2 CONTINUE                       2 CONTINUE
!&gt; </pre> <h3>subroutine ztptri (character uplo, character diag, integer n, complex*16, dimension( * ) ap, integer info)</h3>
<p><b>ZTPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPTRI computes the inverse of a complex upper or lower triangular
!&gt; matrix A stored in packed format.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangular matrix A, stored
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*((2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;          On exit, the (triangular) inverse of the original matrix, in
!&gt;          the same packed storage format.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, A(i,i) is exactly zero.  The triangular
!&gt;                matrix is singular and its inverse can not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  A triangular matrix A can be transferred to packed storage using one
!&gt;  of the following program segments:
!&gt;
!&gt;  UPLO = 'U':                      UPLO = 'L':
!&gt;
!&gt;        JC = 1                           JC = 1
!&gt;        DO 2 J = 1, N                    DO 2 J = 1, N
!&gt;           DO 1 I = 1, J                    DO 1 I = J, N
!&gt;              AP(JC+I-1) = A(I,J)              AP(JC+I-J) = A(I,J)
!&gt;      1    CONTINUE                    1    CONTINUE
!&gt;           JC = JC + J                      JC = JC + N - J + 1
!&gt;      2 CONTINUE                       2 CONTINUE
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
