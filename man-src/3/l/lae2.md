---
title: "lae2(3)"
name: "lae2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lae2/"
description: "lae2 – lae2: 2x2 eig, step in steqr, stemr"
---

<p>lae2 – lae2: 2x2 eig, step in steqr, stemr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlae2 (a, b, c, rt1, rt2) DLAE2 computes the eigenvalues of a 2-by-2 symmetric matrix. subroutine slae2 (a, b, c, rt1, rt2) SLAE2 computes the eigenvalues of a 2-by-2 symmetric matrix.</p> <h2>Function Documentation</h2> <h3>subroutine dlae2 (double precision a, double precision b, double precision c, double precision rt1, double precision rt2)</h3>
<p><b>DLAE2</b> computes the eigenvalues of a 2-by-2 symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAE2  computes the eigenvalues of a 2-by-2 symmetric matrix
!&gt;    [  A   B  ]
!&gt;    [  B   C  ].
!&gt; On return, RT1 is the eigenvalue of larger absolute value, and RT2
!&gt; is the eigenvalue of smaller absolute value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is DOUBLE PRECISION
!&gt;          The (1,1) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION
!&gt;          The (1,2) and (2,1) elements of the 2-by-2 matrix.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt;          The (2,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>RT1</i></p>

<pre>!&gt;          RT1 is DOUBLE PRECISION
!&gt;          The eigenvalue of larger absolute value.
!&gt; </pre>
<p><i>RT2</i></p>

<pre>!&gt;          RT2 is DOUBLE PRECISION
!&gt;          The eigenvalue of smaller absolute value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  RT1 is accurate to a few ulps barring over/underflow.
!&gt;
!&gt;  RT2 may be inaccurate if there is massive cancellation in the
!&gt;  determinant A*C-B*B; higher precision or correctly rounded or
!&gt;  correctly truncated arithmetic would be needed to compute RT2
!&gt;  accurately in all cases.
!&gt;
!&gt;  Overflow is possible only if RT1 is within a factor of 5 of overflow.
!&gt;  Underflow is harmless if the input data is 0 or exceeds
!&gt;     underflow_threshold / macheps.
!&gt; </pre> <h3>subroutine slae2 (real a, real b, real c, real rt1, real rt2)</h3>
<p><b>SLAE2</b> computes the eigenvalues of a 2-by-2 symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAE2  computes the eigenvalues of a 2-by-2 symmetric matrix
!&gt;    [  A   B  ]
!&gt;    [  B   C  ].
!&gt; On return, RT1 is the eigenvalue of larger absolute value, and RT2
!&gt; is the eigenvalue of smaller absolute value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is REAL
!&gt;          The (1,1) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL
!&gt;          The (1,2) and (2,1) elements of the 2-by-2 matrix.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt;          The (2,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>RT1</i></p>

<pre>!&gt;          RT1 is REAL
!&gt;          The eigenvalue of larger absolute value.
!&gt; </pre>
<p><i>RT2</i></p>

<pre>!&gt;          RT2 is REAL
!&gt;          The eigenvalue of smaller absolute value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  RT1 is accurate to a few ulps barring over/underflow.
!&gt;
!&gt;  RT2 may be inaccurate if there is massive cancellation in the
!&gt;  determinant A*C-B*B; higher precision or correctly rounded or
!&gt;  correctly truncated arithmetic would be needed to compute RT2
!&gt;  accurately in all cases.
!&gt;
!&gt;  Overflow is possible only if RT1 is within a factor of 5 of overflow.
!&gt;  Underflow is harmless if the input data is 0 or exceeds
!&gt;     underflow_threshold / macheps.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
