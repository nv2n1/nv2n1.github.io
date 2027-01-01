---
title: "geqrt2(3)"
name: "geqrt2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geqrt2/"
description: "geqrt2 – geqrt2: QR factor, with T, level 2"
---

<p>geqrt2 – geqrt2: QR factor, with T, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgeqrt2 (m, n, a, lda, t, ldt, info) CGEQRT2 computes a QR factorization of a general real or complex matrix using the compact WY representation of Q. subroutine dgeqrt2 (m, n, a, lda, t, ldt, info) DGEQRT2 computes a QR factorization of a general real or complex matrix using the compact WY representation of Q. subroutine sgeqrt2 (m, n, a, lda, t, ldt, info) SGEQRT2 computes a QR factorization of a general real or complex matrix using the compact WY representation of Q. subroutine zgeqrt2 (m, n, a, lda, t, ldt, info) ZGEQRT2 computes a QR factorization of a general real or complex matrix using the compact WY representation of Q.</p> <h2>Function Documentation</h2> <h3>subroutine cgeqrt2 (integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>CGEQRT2</b> computes a QR factorization of a general real or complex matrix using the compact WY representation of Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEQRT2 computes a QR factorization of a complex M-by-N matrix A,
!&gt; using the compact WY representation of Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= N.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the complex M-by-N matrix A.  On exit, the elements on and
!&gt;          above the diagonal contain the N-by-N upper triangular matrix R; the
!&gt;          elements below the diagonal are the columns of V.  See below for
!&gt;          further details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,N)
!&gt;          The N-by-N upper triangular factor of the block reflector.
!&gt;          The elements on and above the diagonal contain the block
!&gt;          reflector T; the elements below the diagonal are not used.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,N).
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th column
!&gt;  below the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1       )
!&gt;                   ( v1  1    )
!&gt;                   ( v1 v2  1 )
!&gt;                   ( v1 v2 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.  The
!&gt;  block reflector H is then given by
!&gt;
!&gt;               H = I - V * T * V**H
!&gt;
!&gt;  where V**H is the conjugate transpose of V.
!&gt; </pre> <h3>subroutine dgeqrt2 (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>DGEQRT2</b> computes a QR factorization of a general real or complex matrix using the compact WY representation of Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEQRT2 computes a QR factorization of a real M-by-N matrix A,
!&gt; using the compact WY representation of Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= N.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the real M-by-N matrix A.  On exit, the elements on and
!&gt;          above the diagonal contain the N-by-N upper triangular matrix R; the
!&gt;          elements below the diagonal are the columns of V.  See below for
!&gt;          further details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,N)
!&gt;          The N-by-N upper triangular factor of the block reflector.
!&gt;          The elements on and above the diagonal contain the block
!&gt;          reflector T; the elements below the diagonal are not used.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,N).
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th column
!&gt;  below the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1       )
!&gt;                   ( v1  1    )
!&gt;                   ( v1 v2  1 )
!&gt;                   ( v1 v2 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.  The
!&gt;  block reflector H is then given by
!&gt;
!&gt;               H = I - V * T * V**T
!&gt;
!&gt;  where V**T is the transpose of V.
!&gt; </pre> <h3>subroutine sgeqrt2 (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>SGEQRT2</b> computes a QR factorization of a general real or complex matrix using the compact WY representation of Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEQRT2 computes a QR factorization of a real M-by-N matrix A,
!&gt; using the compact WY representation of Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= N.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the real M-by-N matrix A.  On exit, the elements on and
!&gt;          above the diagonal contain the N-by-N upper triangular matrix R; the
!&gt;          elements below the diagonal are the columns of V.  See below for
!&gt;          further details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,N)
!&gt;          The N-by-N upper triangular factor of the block reflector.
!&gt;          The elements on and above the diagonal contain the block
!&gt;          reflector T; the elements below the diagonal are not used.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,N).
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th column
!&gt;  below the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1       )
!&gt;                   ( v1  1    )
!&gt;                   ( v1 v2  1 )
!&gt;                   ( v1 v2 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.  The
!&gt;  block reflector H is then given by
!&gt;
!&gt;               H = I - V * T * V**T
!&gt;
!&gt;  where V**T is the transpose of V.
!&gt; </pre> <h3>subroutine zgeqrt2 (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>ZGEQRT2</b> computes a QR factorization of a general real or complex matrix using the compact WY representation of Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEQRT2 computes a QR factorization of a complex M-by-N matrix A,
!&gt; using the compact WY representation of Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= N.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the complex M-by-N matrix A.  On exit, the elements on and
!&gt;          above the diagonal contain the N-by-N upper triangular matrix R; the
!&gt;          elements below the diagonal are the columns of V.  See below for
!&gt;          further details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,N)
!&gt;          The N-by-N upper triangular factor of the block reflector.
!&gt;          The elements on and above the diagonal contain the block
!&gt;          reflector T; the elements below the diagonal are not used.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max(1,N).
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th column
!&gt;  below the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1       )
!&gt;                   ( v1  1    )
!&gt;                   ( v1 v2  1 )
!&gt;                   ( v1 v2 v3 )
!&gt;                   ( v1 v2 v3 )
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.  The
!&gt;  block reflector H is then given by
!&gt;
!&gt;               H = I - V * T * V**H
!&gt;
!&gt;  where V**H is the conjugate transpose of V.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
