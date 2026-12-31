---

title: "ieeeck(3)"
name: "ieeeck"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieeeck/"
description: "ieeeck – ieeeck: verify inf and NaN are safe"
---

<p>ieeeck – ieeeck: verify inf and NaN are safe</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function ieeeck (ispec, zero, one) IEEECK</p> <h2>Function Documentation</h2> <h3>integer function ieeeck (integer ispec, real zero, real one)</h3>
<p><b>IEEECK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; IEEECK is called from the ILAENV to verify that Infinity and
!&gt; possibly NaN arithmetic is safe (i.e. will not trap).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ISPEC</i></p>
<pre>!&gt;          ISPEC is INTEGER
!&gt;          Specifies whether to test just for infinity arithmetic
!&gt;          or whether to test for infinity and NaN arithmetic.
!&gt;          = 0: Verify infinity arithmetic only.
!&gt;          = 1: Verify infinity and NaN arithmetic.
!&gt; </pre>
<p><i>ZERO</i></p>

<pre>!&gt;          ZERO is REAL
!&gt;          Must contain the value 0.0
!&gt;          This is passed to prevent the compiler from optimizing
!&gt;          away this code.
!&gt; </pre>
<p><i>ONE</i></p>

<pre>!&gt;          ONE is REAL
!&gt;          Must contain the value 1.0
!&gt;          This is passed to prevent the compiler from optimizing
!&gt;          away this code.
!&gt;
!&gt;  RETURN VALUE:  INTEGER
!&gt;          = 0:  Arithmetic failed to produce the correct answers
!&gt;          = 1:  Arithmetic produced the correct answers
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
