---
title: "gelqt(3)"
name: "gelqt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelqt/"
description: "gelqt – gelqt: LQ factor, with T"
---

<p>gelqt – gelqt: LQ factor, with T</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgelqt (m, n, mb, a, lda, t, ldt, work, info) CGELQT subroutine dgelqt (m, n, mb, a, lda, t, ldt, work, info) DGELQT subroutine sgelqt (m, n, mb, a, lda, t, ldt, work, info) SGELQT subroutine zgelqt (m, n, mb, a, lda, t, ldt, work, info) ZGELQT</p> <h2>Function Documentation</h2> <h3>subroutine cgelqt (integer m, integer n, integer mb, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( * ) work, integer info)</h3>
<p><b>CGELQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGELQT computes a blocked LQ factorization of a complex M-by-N matrix A
!&gt; using the compact WY representation of Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size to be used in the blocked QR.  MIN(M,N) &gt;= MB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the M-by-MIN(M,N) lower trapezoidal matrix L (L is
!&gt;          lower triangular if M &lt;= N); the elements above the diagonal
!&gt;          are the rows of V.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,MIN(M,N))
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See below
!&gt;          for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MB*N)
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1  v1 v1 v1 v1 )
!&gt;                   (     1  v2 v2 v2 )
!&gt;                   (         1 v3 v3 )
!&gt;
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.
!&gt;  Let K=MIN(M,N).  The number of blocks is B = ceiling(K/MB), where each
!&gt;  block is of order MB except for the last block, which is of order
!&gt;  IB = K - (B-1)*MB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The MB-by-MB (and IB-by-IB
!&gt;  for the last block) T's are stored in the MB-by-K matrix T as
!&gt;
!&gt;               T = (T1 T2 ... TB).
!&gt; </pre> <h3>subroutine dgelqt (integer m, integer n, integer mb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( * ) work, integer info)</h3>
<p><b>DGELQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGELQT computes a blocked LQ factorization of a real M-by-N matrix A
!&gt; using the compact WY representation of Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size to be used in the blocked QR.  MIN(M,N) &gt;= MB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the M-by-MIN(M,N) lower trapezoidal matrix L (L is
!&gt;          lower triangular if M &lt;= N); the elements above the diagonal
!&gt;          are the rows of V.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,MIN(M,N))
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See below
!&gt;          for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MB*N)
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1  v1 v1 v1 v1 )
!&gt;                   (     1  v2 v2 v2 )
!&gt;                   (         1 v3 v3 )
!&gt;
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.
!&gt;  Let K=MIN(M,N).  The number of blocks is B = ceiling(K/MB), where each
!&gt;  block is of order MB except for the last block, which is of order
!&gt;  IB = K - (B-1)*MB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The MB-by-MB (and IB-by-IB
!&gt;  for the last block) T's are stored in the MB-by-K matrix T as
!&gt;
!&gt;               T = (T1 T2 ... TB).
!&gt; </pre> <h3>subroutine sgelqt (integer m, integer n, integer mb, real, dimension( lda, * ) a, integer lda, real, dimension( ldt, * ) t, integer ldt, real, dimension( * ) work, integer info)</h3>
<p><b>SGELQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGELQT computes a blocked LQ factorization of a real M-by-N matrix A
!&gt; using the compact WY representation of Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size to be used in the blocked QR.  MIN(M,N) &gt;= MB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the M-by-MIN(M,N) lower trapezoidal matrix L (L is
!&gt;          lower triangular if M &lt;= N); the elements above the diagonal
!&gt;          are the rows of V.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,MIN(M,N))
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See below
!&gt;          for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MB*N)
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1  v1 v1 v1 v1 )
!&gt;                   (     1  v2 v2 v2 )
!&gt;                   (         1 v3 v3 )
!&gt;
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.
!&gt;  Let K=MIN(M,N).  The number of blocks is B = ceiling(K/MB), where each
!&gt;  block is of order MB except for the last block, which is of order
!&gt;  IB = K - (B-1)*MB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The MB-by-MB (and IB-by-IB
!&gt;  for the last block) T's are stored in the MB-by-K matrix T as
!&gt;
!&gt;               T = (T1 T2 ... TB).
!&gt; </pre> <h3>subroutine zgelqt (integer m, integer n, integer mb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZGELQT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGELQT computes a blocked LQ factorization of a complex M-by-N matrix A
!&gt; using the compact WY representation of Q.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The block size to be used in the blocked QR.  MIN(M,N) &gt;= MB &gt;= 1.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and below the diagonal of the array
!&gt;          contain the M-by-MIN(M,N) lower trapezoidal matrix L (L is
!&gt;          lower triangular if M &lt;= N); the elements above the diagonal
!&gt;          are the rows of V.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,MIN(M,N))
!&gt;          The upper triangular block reflectors stored in compact form
!&gt;          as a sequence of upper triangular blocks.  See below
!&gt;          for further details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= MB.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MB*N)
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1  v1 v1 v1 v1 )
!&gt;                   (     1  v2 v2 v2 )
!&gt;                   (         1 v3 v3 )
!&gt;
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.
!&gt;  Let K=MIN(M,N).  The number of blocks is B = ceiling(K/MB), where each
!&gt;  block is of order MB except for the last block, which is of order
!&gt;  IB = K - (B-1)*MB.  For each of the B blocks, a upper triangular block
!&gt;  reflector factor is computed: T1, T2, ..., TB.  The MB-by-MB (and IB-by-IB
!&gt;  for the last block) T's are stored in the MB-by-K matrix T as
!&gt;
!&gt;               T = (T1 T2 ... TB).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
