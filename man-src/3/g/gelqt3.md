---
title: "gelqt3(3)"
name: "gelqt3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelqt3/"
description: "gelqt3 – gelqt3: LQ factor, with T, recursive"
---

<p>gelqt3 – gelqt3: LQ factor, with T, recursive</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>recursive subroutine cgelqt3 (m, n, a, lda, t, ldt, info) CGELQT3 recursive subroutine dgelqt3 (m, n, a, lda, t, ldt, info) DGELQT3 recursively computes a LQ factorization of a general real or complex matrix using the compact WY representation of Q. recursive subroutine sgelqt3 (m, n, a, lda, t, ldt, info) SGELQT3 recursive subroutine zgelqt3 (m, n, a, lda, t, ldt, info) ZGELQT3 recursively computes a LQ factorization of a general real or complex matrix using the compact WY representation of Q.</p> <h2>Function Documentation</h2> <h3>recursive subroutine cgelqt3 (integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>CGELQT3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGELQT3 recursively computes a LQ factorization of a complex M-by-N
!&gt; matrix A, using the compact WY representation of Q.
!&gt;
!&gt; Based on the algorithm of Elmroth and Gustavson,
!&gt; IBM J. Res. Develop. Vol 44 No. 4 July 2000.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M =&lt; N.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the complex M-by-N matrix A.  On exit, the elements on and
!&gt;          below the diagonal contain the N-by-N lower triangular matrix L; the
!&gt;          elements above the diagonal are the rows of V.  See below for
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1  v1 v1 v1 v1 )
!&gt;                   (     1  v2 v2 v2 )
!&gt;                   (     1  v3 v3 v3 )
!&gt;
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.  The
!&gt;  block reflector H is then given by
!&gt;
!&gt;               H = I - V * T * V**T
!&gt;
!&gt;  where V**T is the transpose of V.
!&gt;
!&gt;  For details of the algorithm, see Elmroth and Gustavson (cited above).
!&gt; </pre> <h3>recursive subroutine dgelqt3 (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>DGELQT3</b> recursively computes a LQ factorization of a general real or complex matrix using the compact WY representation of Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGELQT3 recursively computes a LQ factorization of a real M-by-N
!&gt; matrix A, using the compact WY representation of Q.
!&gt;
!&gt; Based on the algorithm of Elmroth and Gustavson,
!&gt; IBM J. Res. Develop. Vol 44 No. 4 July 2000.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M =&lt; N.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the real M-by-N matrix A.  On exit, the elements on and
!&gt;          below the diagonal contain the N-by-N lower triangular matrix L; the
!&gt;          elements above the diagonal are the rows of V.  See below for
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1  v1 v1 v1 v1 )
!&gt;                   (     1  v2 v2 v2 )
!&gt;                   (     1  v3 v3 v3 )
!&gt;
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.  The
!&gt;  block reflector H is then given by
!&gt;
!&gt;               H = I - V * T * V**T
!&gt;
!&gt;  where V**T is the transpose of V.
!&gt;
!&gt;  For details of the algorithm, see Elmroth and Gustavson (cited above).
!&gt; </pre> <h3>recursive subroutine sgelqt3 (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>SGELQT3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGELQT3 recursively computes a LQ factorization of a real M-by-N
!&gt; matrix A, using the compact WY representation of Q.
!&gt;
!&gt; Based on the algorithm of Elmroth and Gustavson,
!&gt; IBM J. Res. Develop. Vol 44 No. 4 July 2000.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M =&lt; N.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the real M-by-N matrix A.  On exit, the elements on and
!&gt;          below the diagonal contain the N-by-N lower triangular matrix L; the
!&gt;          elements above the diagonal are the rows of V.  See below for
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1  v1 v1 v1 v1 )
!&gt;                   (     1  v2 v2 v2 )
!&gt;                   (     1  v3 v3 v3 )
!&gt;
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.  The
!&gt;  block reflector H is then given by
!&gt;
!&gt;               H = I - V * T * V**T
!&gt;
!&gt;  where V**T is the transpose of V.
!&gt;
!&gt;  For details of the algorithm, see Elmroth and Gustavson (cited above).
!&gt; </pre> <h3>recursive subroutine zgelqt3 (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldt, * ) t, integer ldt, integer info)</h3>
<p><b>ZGELQT3</b> recursively computes a LQ factorization of a general real or complex matrix using the compact WY representation of Q.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGELQT3 recursively computes a LQ factorization of a complex M-by-N
!&gt; matrix A, using the compact WY representation of Q.
!&gt;
!&gt; Based on the algorithm of Elmroth and Gustavson,
!&gt; IBM J. Res. Develop. Vol 44 No. 4 July 2000.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M =&lt; N.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the complex M-by-N matrix A.  On exit, the elements on and
!&gt;          below the diagonal contain the N-by-N lower triangular matrix L; the
!&gt;          elements above the diagonal are the rows of V.  See below for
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
!&gt;  The matrix V stores the elementary reflectors H(i) in the i-th row
!&gt;  above the diagonal. For example, if M=5 and N=3, the matrix V is
!&gt;
!&gt;               V = (  1  v1 v1 v1 v1 )
!&gt;                   (     1  v2 v2 v2 )
!&gt;                   (     1  v3 v3 v3 )
!&gt;
!&gt;
!&gt;  where the vi's represent the vectors which define H(i), which are returned
!&gt;  in the matrix A.  The 1's along the diagonal of V are not stored in A.  The
!&gt;  block reflector H is then given by
!&gt;
!&gt;               H = I - V * T * V**T
!&gt;
!&gt;  where V**T is the transpose of V.
!&gt;
!&gt;  For details of the algorithm, see Elmroth and Gustavson (cited above).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
