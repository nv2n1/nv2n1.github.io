---
title: "ungtr(3)"
name: "ungtr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ungtr/"
description: "ungtr – {un,or}gtr: generate Q from hetrd"
---

<p>ungtr – {un,or}gtr: generate Q from hetrd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cungtr (uplo, n, a, lda, tau, work, lwork, info) CUNGTR subroutine dorgtr (uplo, n, a, lda, tau, work, lwork, info) DORGTR subroutine sorgtr (uplo, n, a, lda, tau, work, lwork, info) SORGTR subroutine zungtr (uplo, n, a, lda, tau, work, lwork, info) ZUNGTR</p> <h2>Function Documentation</h2> <h3>subroutine cungtr (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CUNGTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNGTR generates a complex unitary matrix Q which is defined as the
!&gt; product of n-1 elementary reflectors of order N, as returned by
!&gt; CHETRD:
!&gt;
!&gt; if UPLO = 'U', Q = H(n-1) . . . H(2) H(1),
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(n-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangle of A contains elementary reflectors
!&gt;                 from CHETRD;
!&gt;          = 'L': Lower triangle of A contains elementary reflectors
!&gt;                 from CHETRD.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix Q. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the vectors which define the elementary reflectors,
!&gt;          as returned by CHETRD.
!&gt;          On exit, the N-by-N unitary matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= N.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (N-1)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by CHETRD.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= N-1.
!&gt;          For optimum performance LWORK &gt;= (N-1)*NB, where NB is
!&gt;          the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dorgtr (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DORGTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORGTR generates a real orthogonal matrix Q which is defined as the
!&gt; product of n-1 elementary reflectors of order N, as returned by
!&gt; DSYTRD:
!&gt;
!&gt; if UPLO = 'U', Q = H(n-1) . . . H(2) H(1),
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(n-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangle of A contains elementary reflectors
!&gt;                 from DSYTRD;
!&gt;          = 'L': Lower triangle of A contains elementary reflectors
!&gt;                 from DSYTRD.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix Q. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the vectors which define the elementary reflectors,
!&gt;          as returned by DSYTRD.
!&gt;          On exit, the N-by-N orthogonal matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by DSYTRD.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N-1).
!&gt;          For optimum performance LWORK &gt;= (N-1)*NB, where NB is
!&gt;          the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sorgtr (character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SORGTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORGTR generates a real orthogonal matrix Q which is defined as the
!&gt; product of n-1 elementary reflectors of order N, as returned by
!&gt; SSYTRD:
!&gt;
!&gt; if UPLO = 'U', Q = H(n-1) . . . H(2) H(1),
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(n-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangle of A contains elementary reflectors
!&gt;                 from SSYTRD;
!&gt;          = 'L': Lower triangle of A contains elementary reflectors
!&gt;                 from SSYTRD.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix Q. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the vectors which define the elementary reflectors,
!&gt;          as returned by SSYTRD.
!&gt;          On exit, the N-by-N orthogonal matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (N-1)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by SSYTRD.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N-1).
!&gt;          For optimum performance LWORK &gt;= (N-1)*NB, where NB is
!&gt;          the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zungtr (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZUNGTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNGTR generates a complex unitary matrix Q which is defined as the
!&gt; product of n-1 elementary reflectors of order N, as returned by
!&gt; ZHETRD:
!&gt;
!&gt; if UPLO = 'U', Q = H(n-1) . . . H(2) H(1),
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(n-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangle of A contains elementary reflectors
!&gt;                 from ZHETRD;
!&gt;          = 'L': Lower triangle of A contains elementary reflectors
!&gt;                 from ZHETRD.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix Q. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the vectors which define the elementary reflectors,
!&gt;          as returned by ZHETRD.
!&gt;          On exit, the N-by-N unitary matrix Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= N.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (N-1)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by ZHETRD.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= N-1.
!&gt;          For optimum performance LWORK &gt;= (N-1)*NB, where NB is
!&gt;          the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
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
