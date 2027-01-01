---
title: "imax1(3)"
name: "imax1"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imax1/"
description: "imax1 – imax1: argmax_i | x_i | (in LAPACK)"
---

<p>imax1 – imax1: argmax_i | x_i | (in LAPACK)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function icmax1 (n, cx, incx) ICMAX1 finds the index of the first vector element of maximum absolute value. integer function izmax1 (n, zx, incx) IZMAX1 finds the index of the first vector element of maximum absolute value.</p> <h2>Function Documentation</h2> <h3>integer function icmax1 (integer n, complex, dimension(*) cx, integer incx)</h3>
<p><b>ICMAX1</b> finds the index of the first vector element of maximum absolute value.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ICMAX1 finds the index of the first vector element of maximum absolute value.
!&gt;
!&gt; Based on ICAMAX from Level 1 BLAS.
!&gt; The change is to use the 'genuine' absolute value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements in the vector CX.
!&gt; </pre>
<p><i>CX</i></p>

<pre>!&gt;          CX is COMPLEX array, dimension (N)
!&gt;          The vector CX. The ICMAX1 function returns the index of its first
!&gt;          element of maximum absolute value.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The spacing between successive values of CX.  INCX &gt;= 1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Nick Higham for use with CLACON.</p> <h3>integer function izmax1 (integer n, complex*16, dimension(*) zx, integer incx)</h3>
<p><b>IZMAX1</b> finds the index of the first vector element of maximum absolute value.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; IZMAX1 finds the index of the first vector element of maximum absolute value.
!&gt;
!&gt; Based on IZAMAX from Level 1 BLAS.
!&gt; The change is to use the 'genuine' absolute value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of elements in the vector ZX.
!&gt; </pre>
<p><i>ZX</i></p>

<pre>!&gt;          ZX is COMPLEX*16 array, dimension (N)
!&gt;          The vector ZX. The IZMAX1 function returns the index of its first
!&gt;          element of maximum absolute value.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The spacing between successive values of ZX.  INCX &gt;= 1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Nick Higham for use with ZLACON.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
