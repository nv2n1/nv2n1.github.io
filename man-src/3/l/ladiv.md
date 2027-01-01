---
title: "ladiv(3)"
name: "ladiv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ladiv/"
description: "ladiv – ladiv: complex divide"
---

<p>ladiv – ladiv: complex divide</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>complex function cladiv (x, y) CLADIV performs complex division in real arithmetic, avoiding unnecessary overflow. subroutine dladiv (a, b, c, d, p, q) DLADIV performs complex division in real arithmetic, avoiding unnecessary overflow. subroutine dladiv1 (a, b, c, d, p, q) double precision function dladiv2 (a, b, c, d, r, t) subroutine sladiv (a, b, c, d, p, q) SLADIV performs complex division in real arithmetic, avoiding unnecessary overflow. subroutine sladiv1 (a, b, c, d, p, q) real function sladiv2 (a, b, c, d, r, t) complex *16 function zladiv (x, y) ZLADIV performs complex division in real arithmetic, avoiding unnecessary overflow.</p> <h2>Function Documentation</h2> <h3>complex function cladiv (complex x, complex y)</h3>
<p><b>CLADIV</b> performs complex division in real arithmetic, avoiding unnecessary overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLADIV := X / Y, where X and Y are complex.  The computation of X / Y
!&gt; will not overflow on an intermediary step unless the results
!&gt; overflows.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>X</i></p>
<pre>!&gt;          X is COMPLEX
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX
!&gt;          The complex scalars X and Y.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dladiv (double precision a, double precision b, double precision c, double precision d, double precision p, double precision q)</h3>
<p><b>DLADIV</b> performs complex division in real arithmetic, avoiding unnecessary overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLADIV performs complex division in  real arithmetic
!&gt;
!&gt;                       a + i*b
!&gt;            p + i*q = ---------
!&gt;                       c + i*d
!&gt;
!&gt; The algorithm is due to Michael Baudin and Robert L. Smith
!&gt; and can be found in the paper
!&gt; 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is DOUBLE PRECISION
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION
!&gt;          The scalars a, b, c, and d in the above expression.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is DOUBLE PRECISION
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION
!&gt;          The scalars p and q in the above expression.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sladiv (real a, real b, real c, real d, real p, real q)</h3>
<p><b>SLADIV</b> performs complex division in real arithmetic, avoiding unnecessary overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLADIV performs complex division in  real arithmetic
!&gt;
!&gt;                       a + i*b
!&gt;            p + i*q = ---------
!&gt;                       c + i*d
!&gt;
!&gt; The algorithm is due to Michael Baudin and Robert L. Smith
!&gt; and can be found in the paper
!&gt; 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is REAL
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL
!&gt;          The scalars a, b, c, and d in the above expression.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is REAL
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL
!&gt;          The scalars p and q in the above expression.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>complex*16 function zladiv (complex*16 x, complex*16 y)</h3>
<p><b>ZLADIV</b> performs complex division in real arithmetic, avoiding unnecessary overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLADIV := X / Y, where X and Y are complex.  The computation of X / Y
!&gt; will not overflow on an intermediary step unless the results
!&gt; overflows.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>X</i></p>
<pre>!&gt;          X is COMPLEX*16
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16
!&gt;          The complex scalars X and Y.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
