---
title: "ungr2(3)"
name: "ungr2"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ungr2/"
description: "ungr2 – {un,or}gr2: step in ungrq"
---

<p>ungr2 – {un,or}gr2: step in ungrq</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cungr2 (m, n, k, a, lda, tau, work, info) CUNGR2 generates all or part of the unitary matrix Q from an RQ factorization determined by cgerqf (unblocked algorithm). subroutine dorgr2 (m, n, k, a, lda, tau, work, info) DORGR2 generates all or part of the orthogonal matrix Q from an RQ factorization determined by sgerqf (unblocked algorithm). subroutine sorgr2 (m, n, k, a, lda, tau, work, info) SORGR2 generates all or part of the orthogonal matrix Q from an RQ factorization determined by sgerqf (unblocked algorithm). subroutine zungr2 (m, n, k, a, lda, tau, work, info) ZUNGR2 generates all or part of the unitary matrix Q from an RQ factorization determined by cgerqf (unblocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine cungr2 (integer m, integer n, integer k, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer info)</h3>
<p><b>CUNGR2</b> generates all or part of the unitary matrix Q from an RQ factorization determined by cgerqf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNGR2 generates an m by n complex matrix Q with orthonormal rows,
!&gt; which is defined as the last m rows of a product of k elementary
!&gt; reflectors of order n
!&gt;
!&gt;       Q  =  H(1)**H H(2)**H . . . H(k)**H
!&gt;
!&gt; as returned by CGERQF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q. N &gt;= M.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines the
!&gt;          matrix Q. M &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the (m-k+i)-th row must contain the vector which
!&gt;          defines the elementary reflector H(i), for i = 1,2,...,k, as
!&gt;          returned by CGERQF in the last k rows of its array argument
!&gt;          A.
!&gt;          On exit, the m-by-n matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The first dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by CGERQF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (M)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument has an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dorgr2 (integer m, integer n, integer k, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer info)</h3>
<p><b>DORGR2</b> generates all or part of the orthogonal matrix Q from an RQ factorization determined by sgerqf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORGR2 generates an m by n real matrix Q with orthonormal rows,
!&gt; which is defined as the last m rows of a product of k elementary
!&gt; reflectors of order n
!&gt;
!&gt;       Q  =  H(1) H(2) . . . H(k)
!&gt;
!&gt; as returned by DGERQF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q. N &gt;= M.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines the
!&gt;          matrix Q. M &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the (m-k+i)-th row must contain the vector which
!&gt;          defines the elementary reflector H(i), for i = 1,2,...,k, as
!&gt;          returned by DGERQF in the last k rows of its array argument
!&gt;          A.
!&gt;          On exit, the m by n matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The first dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by DGERQF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (M)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument has an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sorgr2 (integer m, integer n, integer k, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer info)</h3>
<p><b>SORGR2</b> generates all or part of the orthogonal matrix Q from an RQ factorization determined by sgerqf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORGR2 generates an m by n real matrix Q with orthonormal rows,
!&gt; which is defined as the last m rows of a product of k elementary
!&gt; reflectors of order n
!&gt;
!&gt;       Q  =  H(1) H(2) . . . H(k)
!&gt;
!&gt; as returned by SGERQF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q. N &gt;= M.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines the
!&gt;          matrix Q. M &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the (m-k+i)-th row must contain the vector which
!&gt;          defines the elementary reflector H(i), for i = 1,2,...,k, as
!&gt;          returned by SGERQF in the last k rows of its array argument
!&gt;          A.
!&gt;          On exit, the m by n matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The first dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by SGERQF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (M)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument has an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zungr2 (integer m, integer n, integer k, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZUNGR2</b> generates all or part of the unitary matrix Q from an RQ factorization determined by cgerqf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNGR2 generates an m by n complex matrix Q with orthonormal rows,
!&gt; which is defined as the last m rows of a product of k elementary
!&gt; reflectors of order n
!&gt;
!&gt;       Q  =  H(1)**H H(2)**H . . . H(k)**H
!&gt;
!&gt; as returned by ZGERQF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q. N &gt;= M.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines the
!&gt;          matrix Q. M &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the (m-k+i)-th row must contain the vector which
!&gt;          defines the elementary reflector H(i), for i = 1,2,...,k, as
!&gt;          returned by ZGERQF in the last k rows of its array argument
!&gt;          A.
!&gt;          On exit, the m-by-n matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The first dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by ZGERQF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (M)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument has an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
