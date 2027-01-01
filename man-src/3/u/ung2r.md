---
title: "ung2r(3)"
name: "ung2r"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ung2r/"
description: "ung2r – {un,or}g2r: generate explicit Q from geqrf, level 2"
---

<p>ung2r – {un,or}g2r: generate explicit Q from geqrf, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cung2r (m, n, k, a, lda, tau, work, info) CUNG2R subroutine dorg2r (m, n, k, a, lda, tau, work, info) DORG2R generates all or part of the orthogonal matrix Q from a QR factorization determined by sgeqrf (unblocked algorithm). subroutine sorg2r (m, n, k, a, lda, tau, work, info) SORG2R generates all or part of the orthogonal matrix Q from a QR factorization determined by sgeqrf (unblocked algorithm). subroutine zung2r (m, n, k, a, lda, tau, work, info) ZUNG2R</p> <h2>Function Documentation</h2> <h3>subroutine cung2r (integer m, integer n, integer k, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer info)</h3>
<p><b>CUNG2R</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNG2R generates an m by n complex matrix Q with orthonormal columns,
!&gt; which is defined as the first n columns of a product of k elementary
!&gt; reflectors of order m
!&gt;
!&gt;       Q  =  H(1) H(2) . . . H(k)
!&gt;
!&gt; as returned by CGEQRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines the
!&gt;          matrix Q. N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the i-th column must contain the vector which
!&gt;          defines the elementary reflector H(i), for i = 1,2,...,k, as
!&gt;          returned by CGEQRF in the first k columns of its array
!&gt;          argument A.
!&gt;          On exit, the m by n matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The first dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by CGEQRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument has an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dorg2r (integer m, integer n, integer k, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer info)</h3>
<p><b>DORG2R</b> generates all or part of the orthogonal matrix Q from a QR factorization determined by sgeqrf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORG2R generates an m by n real matrix Q with orthonormal columns,
!&gt; which is defined as the first n columns of a product of k elementary
!&gt; reflectors of order m
!&gt;
!&gt;       Q  =  H(1) H(2) . . . H(k)
!&gt;
!&gt; as returned by DGEQRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines the
!&gt;          matrix Q. N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the i-th column must contain the vector which
!&gt;          defines the elementary reflector H(i), for i = 1,2,...,k, as
!&gt;          returned by DGEQRF in the first k columns of its array
!&gt;          argument A.
!&gt;          On exit, the m-by-n matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The first dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by DGEQRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument has an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sorg2r (integer m, integer n, integer k, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer info)</h3>
<p><b>SORG2R</b> generates all or part of the orthogonal matrix Q from a QR factorization determined by sgeqrf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORG2R generates an m by n real matrix Q with orthonormal columns,
!&gt; which is defined as the first n columns of a product of k elementary
!&gt; reflectors of order m
!&gt;
!&gt;       Q  =  H(1) H(2) . . . H(k)
!&gt;
!&gt; as returned by SGEQRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines the
!&gt;          matrix Q. N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the i-th column must contain the vector which
!&gt;          defines the elementary reflector H(i), for i = 1,2,...,k, as
!&gt;          returned by SGEQRF in the first k columns of its array
!&gt;          argument A.
!&gt;          On exit, the m-by-n matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The first dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by SGEQRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument has an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zung2r (integer m, integer n, integer k, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZUNG2R</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNG2R generates an m by n complex matrix Q with orthonormal columns,
!&gt; which is defined as the first n columns of a product of k elementary
!&gt; reflectors of order m
!&gt;
!&gt;       Q  =  H(1) H(2) . . . H(k)
!&gt;
!&gt; as returned by ZGEQRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of elementary reflectors whose product defines the
!&gt;          matrix Q. N &gt;= K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the i-th column must contain the vector which
!&gt;          defines the elementary reflector H(i), for i = 1,2,...,k, as
!&gt;          returned by ZGEQRF in the first k columns of its array
!&gt;          argument A.
!&gt;          On exit, the m by n matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The first dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by ZGEQRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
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
