---
title: "sum1(3)"
name: "sum1"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sum1/"
description: "sum1 – sum1: sum | x_i | (in LAPACK)"
---

<p>sum1 – sum1: sum | x_i | (in LAPACK)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>double precision function dzsum1 (n, cx, incx) DZSUM1 forms the 1-norm of the complex vector using the true absolute value. real function scsum1 (n, cx, incx) SCSUM1 forms the 1-norm of the complex vector using the true absolute value.</p> <h2>Function Documentation</h2> <h3>double precision function dzsum1 (integer n, complex*16, dimension( * ) cx, integer incx)</h3>
<p><b>DZSUM1</b> forms the 1-norm of the complex vector using the true absolute value.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DZSUM1 takes the sum of the absolute values of a complex
!&gt; vector and returns a double precision result.
!&gt;
!&gt; Based on DZASUM from the Level 1 BLAS.
!&gt; The change is to use the 'genuine' absolute value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements in the vector CX.
!&gt; </pre>
<p><i>CX</i></p>

<pre>!&gt;          CX is COMPLEX*16 array, dimension (N)
!&gt;          The vector whose elements will be summed.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The spacing between successive values of CX.  INCX &gt; 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Nick Higham for use with ZLACON.</p> <h3>real function scsum1 (integer n, complex, dimension( * ) cx, integer incx)</h3>
<p><b>SCSUM1</b> forms the 1-norm of the complex vector using the true absolute value.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SCSUM1 takes the sum of the absolute values of a complex
!&gt; vector and returns a single precision result.
!&gt;
!&gt; Based on SCASUM from the Level 1 BLAS.
!&gt; The change is to use the 'genuine' absolute value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements in the vector CX.
!&gt; </pre>
<p><i>CX</i></p>

<pre>!&gt;          CX is COMPLEX array, dimension (N)
!&gt;          The vector whose elements will be summed.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The spacing between successive values of CX.  INCX &gt; 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Nick Higham for use with CLACON.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
