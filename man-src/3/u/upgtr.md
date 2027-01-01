---
title: "upgtr(3)"
name: "upgtr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upgtr/"
description: "upgtr – {up,op}gtr: generate Q from hetrd"
---

<p>upgtr – {up,op}gtr: generate Q from hetrd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cupgtr (uplo, n, ap, tau, q, ldq, work, info) CUPGTR subroutine dopgtr (uplo, n, ap, tau, q, ldq, work, info) DOPGTR subroutine sopgtr (uplo, n, ap, tau, q, ldq, work, info) SOPGTR subroutine zupgtr (uplo, n, ap, tau, q, ldq, work, info) ZUPGTR</p> <h2>Function Documentation</h2> <h3>subroutine cupgtr (character uplo, integer n, complex, dimension( * ) ap, complex, dimension( * ) tau, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( * ) work, integer info)</h3>
<p><b>CUPGTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUPGTR generates a complex unitary matrix Q which is defined as the
!&gt; product of n-1 elementary reflectors H(i) of order n, as returned by
!&gt; CHPTRD using packed storage:
!&gt;
!&gt; if UPLO = 'U', Q = H(n-1) . . . H(2) H(1),
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(n-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangular packed storage used in previous
!&gt;                 call to CHPTRD;
!&gt;          = 'L': Lower triangular packed storage used in previous
!&gt;                 call to CHPTRD.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix Q. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by CHPTRD.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (N-1)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by CHPTRD.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;          The N-by-N unitary matrix Q.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N-1)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dopgtr (character uplo, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) tau, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( * ) work, integer info)</h3>
<p><b>DOPGTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DOPGTR generates a real orthogonal matrix Q which is defined as the
!&gt; product of n-1 elementary reflectors H(i) of order n, as returned by
!&gt; DSPTRD using packed storage:
!&gt;
!&gt; if UPLO = 'U', Q = H(n-1) . . . H(2) H(1),
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(n-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangular packed storage used in previous
!&gt;                 call to DSPTRD;
!&gt;          = 'L': Lower triangular packed storage used in previous
!&gt;                 call to DSPTRD.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix Q. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by DSPTRD.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by DSPTRD.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          The N-by-N orthogonal matrix Q.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N-1)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sopgtr (character uplo, integer n, real, dimension( * ) ap, real, dimension( * ) tau, real, dimension( ldq, * ) q, integer ldq, real, dimension( * ) work, integer info)</h3>
<p><b>SOPGTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SOPGTR generates a real orthogonal matrix Q which is defined as the
!&gt; product of n-1 elementary reflectors H(i) of order n, as returned by
!&gt; SSPTRD using packed storage:
!&gt;
!&gt; if UPLO = 'U', Q = H(n-1) . . . H(2) H(1),
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(n-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangular packed storage used in previous
!&gt;                 call to SSPTRD;
!&gt;          = 'L': Lower triangular packed storage used in previous
!&gt;                 call to SSPTRD.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix Q. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by SSPTRD.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (N-1)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by SSPTRD.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          The N-by-N orthogonal matrix Q.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N-1)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zupgtr (character uplo, integer n, complex*16, dimension( * ) ap, complex*16, dimension( * ) tau, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZUPGTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUPGTR generates a complex unitary matrix Q which is defined as the
!&gt; product of n-1 elementary reflectors H(i) of order n, as returned by
!&gt; ZHPTRD using packed storage:
!&gt;
!&gt; if UPLO = 'U', Q = H(n-1) . . . H(2) H(1),
!&gt;
!&gt; if UPLO = 'L', Q = H(1) H(2) . . . H(n-1).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U': Upper triangular packed storage used in previous
!&gt;                 call to ZHPTRD;
!&gt;          = 'L': Lower triangular packed storage used in previous
!&gt;                 call to ZHPTRD.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix Q. N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The vectors which define the elementary reflectors, as
!&gt;          returned by ZHPTRD.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (N-1)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i), as returned by ZHPTRD.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;          The N-by-N unitary matrix Q.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N-1)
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
