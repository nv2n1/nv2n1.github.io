---
title: "las2(3)"
name: "las2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-las2/"
description: "las2 – las2: 2x2 triangular SVD"
---

<p>las2 – las2: 2x2 triangular SVD</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlas2 (f, g, h, ssmin, ssmax) DLAS2 computes singular values of a 2-by-2 triangular matrix. subroutine slas2 (f, g, h, ssmin, ssmax) SLAS2 computes singular values of a 2-by-2 triangular matrix.</p> <h2>Function Documentation</h2> <h3>subroutine dlas2 (double precision f, double precision g, double precision h, double precision ssmin, double precision ssmax)</h3>
<p><b>DLAS2</b> computes singular values of a 2-by-2 triangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAS2  computes the singular values of the 2-by-2 matrix
!&gt;    [  F   G  ]
!&gt;    [  0   H  ].
!&gt; On return, SSMIN is the smaller singular value and SSMAX is the
!&gt; larger singular value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>F</i></p>
<pre>!&gt;          F is DOUBLE PRECISION
!&gt;          The (1,1) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is DOUBLE PRECISION
!&gt;          The (1,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION
!&gt;          The (2,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>SSMIN</i></p>

<pre>!&gt;          SSMIN is DOUBLE PRECISION
!&gt;          The smaller singular value.
!&gt; </pre>
<p><i>SSMAX</i></p>

<pre>!&gt;          SSMAX is DOUBLE PRECISION
!&gt;          The larger singular value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Barring over/underflow, all output quantities are correct to within
!&gt;  a few units in the last place (ulps), even in the absence of a guard
!&gt;  digit in addition/subtraction.
!&gt;
!&gt;  In IEEE arithmetic, the code works correctly if one matrix element is
!&gt;  infinite.
!&gt;
!&gt;  Overflow will not occur unless the largest singular value itself
!&gt;  overflows, or is within a few ulps of overflow.
!&gt;
!&gt;  Underflow is harmless if underflow is gradual. Otherwise, results
!&gt;  may correspond to a matrix modified by perturbations of size near
!&gt;  the underflow threshold.
!&gt; </pre> <h3>subroutine slas2 (real f, real g, real h, real ssmin, real ssmax)</h3>
<p><b>SLAS2</b> computes singular values of a 2-by-2 triangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAS2  computes the singular values of the 2-by-2 matrix
!&gt;    [  F   G  ]
!&gt;    [  0   H  ].
!&gt; On return, SSMIN is the smaller singular value and SSMAX is the
!&gt; larger singular value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>F</i></p>
<pre>!&gt;          F is REAL
!&gt;          The (1,1) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is REAL
!&gt;          The (1,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL
!&gt;          The (2,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>SSMIN</i></p>

<pre>!&gt;          SSMIN is REAL
!&gt;          The smaller singular value.
!&gt; </pre>
<p><i>SSMAX</i></p>

<pre>!&gt;          SSMAX is REAL
!&gt;          The larger singular value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Barring over/underflow, all output quantities are correct to within
!&gt;  a few units in the last place (ulps), even in the absence of a guard
!&gt;  digit in addition/subtraction.
!&gt;
!&gt;  In IEEE arithmetic, the code works correctly if one matrix element is
!&gt;  infinite.
!&gt;
!&gt;  Overflow will not occur unless the largest singular value itself
!&gt;  overflows, or is within a few ulps of overflow.
!&gt;
!&gt;  Underflow is harmless if underflow is gradual. Otherwise, results
!&gt;  may correspond to a matrix modified by perturbations of size near
!&gt;  the underflow threshold.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
