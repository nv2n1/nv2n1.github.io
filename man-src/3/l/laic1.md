---
title: "laic1(3)"
name: "laic1"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laic1/"
description: "laic1 – laic1: condition estimate, step in gelsy"
---

<p>laic1 – laic1: condition estimate, step in gelsy</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claic1 (job, j, x, sest, w, gamma, sestpr, s, c) CLAIC1 applies one step of incremental condition estimation. subroutine dlaic1 (job, j, x, sest, w, gamma, sestpr, s, c) DLAIC1 applies one step of incremental condition estimation. subroutine slaic1 (job, j, x, sest, w, gamma, sestpr, s, c) SLAIC1 applies one step of incremental condition estimation. subroutine zlaic1 (job, j, x, sest, w, gamma, sestpr, s, c) ZLAIC1 applies one step of incremental condition estimation.</p> <h2>Function Documentation</h2> <h3>subroutine claic1 (integer job, integer j, complex, dimension( j ) x, real sest, complex, dimension( j ) w, complex gamma, real sestpr, complex s, complex c)</h3>
<p><b>CLAIC1</b> applies one step of incremental condition estimation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAIC1 applies one step of incremental condition estimation in
!&gt; its simplest version:
!&gt;
!&gt; Let x, twonorm(x) = 1, be an approximate singular vector of an j-by-j
!&gt; lower triangular matrix L, such that
!&gt;          twonorm(L*x) = sest
!&gt; Then CLAIC1 computes sestpr, s, c such that
!&gt; the vector
!&gt;                 [ s*x ]
!&gt;          xhat = [  c  ]
!&gt; is an approximate singular vector of
!&gt;                 [ L      0  ]
!&gt;          Lhat = [ w**H gamma ]
!&gt; in the sense that
!&gt;          twonorm(Lhat*xhat) = sestpr.
!&gt;
!&gt; Depending on JOB, an estimate for the largest or smallest singular
!&gt; value is computed.
!&gt;
!&gt; Note that [s c]**H and sestpr**2 is an eigenpair of the system
!&gt;
!&gt;     diag(sest*sest, 0) + [alpha  gamma] * [ conjg(alpha) ]
!&gt;                                           [ conjg(gamma) ]
!&gt;
!&gt; where  alpha =  x**H*w.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is INTEGER
!&gt;          = 1: an estimate for the largest singular value is computed.
!&gt;          = 2: an estimate for the smallest singular value is computed.
!&gt; </pre>
<p><i>J</i></p>

<pre>!&gt;          J is INTEGER
!&gt;          Length of X and W
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (J)
!&gt;          The j-vector x.
!&gt; </pre>
<p><i>SEST</i></p>

<pre>!&gt;          SEST is REAL
!&gt;          Estimated singular value of j by j matrix L
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (J)
!&gt;          The j-vector w.
!&gt; </pre>
<p><i>GAMMA</i></p>

<pre>!&gt;          GAMMA is COMPLEX
!&gt;          The diagonal element gamma.
!&gt; </pre>
<p><i>SESTPR</i></p>

<pre>!&gt;          SESTPR is REAL
!&gt;          Estimated singular value of (j+1) by (j+1) matrix Lhat.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX
!&gt;          Sine needed in forming xhat.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX
!&gt;          Cosine needed in forming xhat.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlaic1 (integer job, integer j, double precision, dimension( j ) x, double precision sest, double precision, dimension( j ) w, double precision gamma, double precision sestpr, double precision s, double precision c)</h3>
<p><b>DLAIC1</b> applies one step of incremental condition estimation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAIC1 applies one step of incremental condition estimation in
!&gt; its simplest version:
!&gt;
!&gt; Let x, twonorm(x) = 1, be an approximate singular vector of an j-by-j
!&gt; lower triangular matrix L, such that
!&gt;          twonorm(L*x) = sest
!&gt; Then DLAIC1 computes sestpr, s, c such that
!&gt; the vector
!&gt;                 [ s*x ]
!&gt;          xhat = [  c  ]
!&gt; is an approximate singular vector of
!&gt;                 [ L       0  ]
!&gt;          Lhat = [ w**T gamma ]
!&gt; in the sense that
!&gt;          twonorm(Lhat*xhat) = sestpr.
!&gt;
!&gt; Depending on JOB, an estimate for the largest or smallest singular
!&gt; value is computed.
!&gt;
!&gt; Note that [s c]**T and sestpr**2 is an eigenpair of the system
!&gt;
!&gt;     diag(sest*sest, 0) + [alpha  gamma] * [ alpha ]
!&gt;                                           [ gamma ]
!&gt;
!&gt; where  alpha =  x**T*w.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is INTEGER
!&gt;          = 1: an estimate for the largest singular value is computed.
!&gt;          = 2: an estimate for the smallest singular value is computed.
!&gt; </pre>
<p><i>J</i></p>

<pre>!&gt;          J is INTEGER
!&gt;          Length of X and W
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (J)
!&gt;          The j-vector x.
!&gt; </pre>
<p><i>SEST</i></p>

<pre>!&gt;          SEST is DOUBLE PRECISION
!&gt;          Estimated singular value of j by j matrix L
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (J)
!&gt;          The j-vector w.
!&gt; </pre>
<p><i>GAMMA</i></p>

<pre>!&gt;          GAMMA is DOUBLE PRECISION
!&gt;          The diagonal element gamma.
!&gt; </pre>
<p><i>SESTPR</i></p>

<pre>!&gt;          SESTPR is DOUBLE PRECISION
!&gt;          Estimated singular value of (j+1) by (j+1) matrix Lhat.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION
!&gt;          Sine needed in forming xhat.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt;          Cosine needed in forming xhat.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slaic1 (integer job, integer j, real, dimension( j ) x, real sest, real, dimension( j ) w, real gamma, real sestpr, real s, real c)</h3>
<p><b>SLAIC1</b> applies one step of incremental condition estimation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAIC1 applies one step of incremental condition estimation in
!&gt; its simplest version:
!&gt;
!&gt; Let x, twonorm(x) = 1, be an approximate singular vector of an j-by-j
!&gt; lower triangular matrix L, such that
!&gt;          twonorm(L*x) = sest
!&gt; Then SLAIC1 computes sestpr, s, c such that
!&gt; the vector
!&gt;                 [ s*x ]
!&gt;          xhat = [  c  ]
!&gt; is an approximate singular vector of
!&gt;                 [ L      0  ]
!&gt;          Lhat = [ w**T gamma ]
!&gt; in the sense that
!&gt;          twonorm(Lhat*xhat) = sestpr.
!&gt;
!&gt; Depending on JOB, an estimate for the largest or smallest singular
!&gt; value is computed.
!&gt;
!&gt; Note that [s c]**T and sestpr**2 is an eigenpair of the system
!&gt;
!&gt;     diag(sest*sest, 0) + [alpha  gamma] * [ alpha ]
!&gt;                                           [ gamma ]
!&gt;
!&gt; where  alpha =  x**T*w.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is INTEGER
!&gt;          = 1: an estimate for the largest singular value is computed.
!&gt;          = 2: an estimate for the smallest singular value is computed.
!&gt; </pre>
<p><i>J</i></p>

<pre>!&gt;          J is INTEGER
!&gt;          Length of X and W
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (J)
!&gt;          The j-vector x.
!&gt; </pre>
<p><i>SEST</i></p>

<pre>!&gt;          SEST is REAL
!&gt;          Estimated singular value of j by j matrix L
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (J)
!&gt;          The j-vector w.
!&gt; </pre>
<p><i>GAMMA</i></p>

<pre>!&gt;          GAMMA is REAL
!&gt;          The diagonal element gamma.
!&gt; </pre>
<p><i>SESTPR</i></p>

<pre>!&gt;          SESTPR is REAL
!&gt;          Estimated singular value of (j+1) by (j+1) matrix Lhat.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL
!&gt;          Sine needed in forming xhat.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt;          Cosine needed in forming xhat.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlaic1 (integer job, integer j, complex*16, dimension( j ) x, double precision sest, complex*16, dimension( j ) w, complex*16 gamma, double precision sestpr, complex*16 s, complex*16 c)</h3>
<p><b>ZLAIC1</b> applies one step of incremental condition estimation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAIC1 applies one step of incremental condition estimation in
!&gt; its simplest version:
!&gt;
!&gt; Let x, twonorm(x) = 1, be an approximate singular vector of an j-by-j
!&gt; lower triangular matrix L, such that
!&gt;          twonorm(L*x) = sest
!&gt; Then ZLAIC1 computes sestpr, s, c such that
!&gt; the vector
!&gt;                 [ s*x ]
!&gt;          xhat = [  c  ]
!&gt; is an approximate singular vector of
!&gt;                 [ L       0  ]
!&gt;          Lhat = [ w**H gamma ]
!&gt; in the sense that
!&gt;          twonorm(Lhat*xhat) = sestpr.
!&gt;
!&gt; Depending on JOB, an estimate for the largest or smallest singular
!&gt; value is computed.
!&gt;
!&gt; Note that [s c]**H and sestpr**2 is an eigenpair of the system
!&gt;
!&gt;     diag(sest*sest, 0) + [alpha  gamma] * [ conjg(alpha) ]
!&gt;                                           [ conjg(gamma) ]
!&gt;
!&gt; where  alpha =  x**H * w.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is INTEGER
!&gt;          = 1: an estimate for the largest singular value is computed.
!&gt;          = 2: an estimate for the smallest singular value is computed.
!&gt; </pre>
<p><i>J</i></p>

<pre>!&gt;          J is INTEGER
!&gt;          Length of X and W
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (J)
!&gt;          The j-vector x.
!&gt; </pre>
<p><i>SEST</i></p>

<pre>!&gt;          SEST is DOUBLE PRECISION
!&gt;          Estimated singular value of j by j matrix L
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (J)
!&gt;          The j-vector w.
!&gt; </pre>
<p><i>GAMMA</i></p>

<pre>!&gt;          GAMMA is COMPLEX*16
!&gt;          The diagonal element gamma.
!&gt; </pre>
<p><i>SESTPR</i></p>

<pre>!&gt;          SESTPR is DOUBLE PRECISION
!&gt;          Estimated singular value of (j+1) by (j+1) matrix Lhat.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX*16
!&gt;          Sine needed in forming xhat.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16
!&gt;          Cosine needed in forming xhat.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
