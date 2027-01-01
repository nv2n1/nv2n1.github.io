---
title: "laisnan(3)"
name: "laisnan"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laisnan/"
description: "laisnan – laisnan: test for NaN, unoptimized"
---

<p>laisnan – laisnan: test for NaN, unoptimized</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>logical function dlaisnan (din1, din2) DLAISNAN tests input for NaN by comparing two arguments for inequality. logical function slaisnan (sin1, sin2) SLAISNAN tests input for NaN by comparing two arguments for inequality.</p> <h2>Function Documentation</h2> <h3>logical function dlaisnan (double precision, intent(in) din1, double precision, intent(in) din2)</h3>
<p><b>DLAISNAN</b> tests input for NaN by comparing two arguments for inequality.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This routine is not for general use.  It exists solely to avoid
!&gt; over-optimization in DISNAN.
!&gt;
!&gt; DLAISNAN checks for NaNs by comparing its two arguments for
!&gt; inequality.  NaN is the only floating-point value where NaN != NaN
!&gt; returns .TRUE.  To check for NaNs, pass the same variable as both
!&gt; arguments.
!&gt;
!&gt; A compiler must assume that the two arguments are
!&gt; not the same variable, and the test will not be optimized away.
!&gt; Interprocedural or whole-program optimization may delete this
!&gt; test.  The ISNAN functions will be replaced by the correct
!&gt; Fortran 03 intrinsic once the intrinsic is widely available.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>DIN1</i></p>
<pre>!&gt;          DIN1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>DIN2</i></p>

<pre>!&gt;          DIN2 is DOUBLE PRECISION
!&gt;          Two numbers to compare for inequality.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>logical function slaisnan (real, intent(in) sin1, real, intent(in) sin2)</h3>
<p><b>SLAISNAN</b> tests input for NaN by comparing two arguments for inequality.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This routine is not for general use.  It exists solely to avoid
!&gt; over-optimization in SISNAN.
!&gt;
!&gt; SLAISNAN checks for NaNs by comparing its two arguments for
!&gt; inequality.  NaN is the only floating-point value where NaN != NaN
!&gt; returns .TRUE.  To check for NaNs, pass the same variable as both
!&gt; arguments.
!&gt;
!&gt; A compiler must assume that the two arguments are
!&gt; not the same variable, and the test will not be optimized away.
!&gt; Interprocedural or whole-program optimization may delete this
!&gt; test.  The ISNAN functions will be replaced by the correct
!&gt; Fortran 03 intrinsic once the intrinsic is widely available.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIN1</i></p>
<pre>!&gt;          SIN1 is REAL
!&gt; </pre>
<p><i>SIN2</i></p>

<pre>!&gt;          SIN2 is REAL
!&gt;          Two numbers to compare for inequality.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
