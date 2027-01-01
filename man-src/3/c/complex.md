---
title: "Complex(3)"
name: "complex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-complex/"
description: "Complex – Complex numbers."
---

<p>Complex – Complex numbers.</p> <h2>Module</h2>
<p>Module Complex</p> <h2>Documentation</h2>
<p>Module <b>Complex</b> <br/> : <b>sig end</b></p>

<p>Complex numbers.</p>
<p>This module provides arithmetic operations on complex numbers. Complex numbers are represented by their real and imaginary parts (cartesian representation). Each part is represented by a double-precision floating-point number (type <b>float</b> ).</p>

<p><i>type t</i> = { <br/> re : <b>float</b> ; <br/> im : <b>float</b> ; <br/> }</p>

<p>The type of complex numbers. <b>re</b> is the real part and <b>im</b> the imaginary part.</p>

<p><i>val zero</i> : <b>t</b></p>
<p>The complex number <b>0</b> .</p>

<p><i>val one</i> : <b>t</b></p>
<p>The complex number <b>1</b> .</p>

<p><i>val i</i> : <b>t</b></p>
<p>The complex number <b>i</b> .</p>

<p><i>val neg</i> : <b>t -&gt; t</b></p>
<p>Unary negation.</p>

<p><i>val conj</i> : <b>t -&gt; t</b></p>
<p>Conjugate: given the complex <b>x + i.y</b> , returns <b>x - i.y</b> .</p>

<p><i>val add</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Addition</p>

<p><i>val sub</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Subtraction</p>

<p><i>val mul</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Multiplication</p>

<p><i>val inv</i> : <b>t -&gt; t</b></p>
<p>Multiplicative inverse ( <b>1/z</b> ).</p>

<p><i>val div</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Division</p>

<p><i>val sqrt</i> : <b>t -&gt; t</b></p>
<p>Square root. The result <b>x + i.y</b> is such that <b>x &gt; 0</b> or <b>x = 0</b> and <b>y &gt;= 0</b> . This function has a discontinuity along the negative real axis.</p>

<p><i>val norm2</i> : <b>t -&gt; float</b></p>
<p>Norm squared: given <b>x + i.y</b> , returns <b>x^2 + y^2</b> .</p>

<p><i>val norm</i> : <b>t -&gt; float</b></p>
<p>Norm: given <b>x + i.y</b> , returns <b>sqrt(x^2 + y^2)</b> .</p>

<p><i>val arg</i> : <b>t -&gt; float</b></p>
<p>Argument. The argument of a complex number is the angle in the complex plane between the positive real axis and a line passing through zero and the number. This angle ranges from <b>-pi</b> to <b>pi</b> . This function has a discontinuity along the negative real axis.</p>

<p><i>val polar</i> : <b>float -&gt; float -&gt; t</b></p>

<p><b>polar norm arg</b> returns the complex having norm <b>norm</b> and argument <b>arg</b> .</p>

<p><i>val exp</i> : <b>t -&gt; t</b></p>
<p>Exponentiation. <b>exp z</b> returns <b>e</b> to the <b>z</b> power.</p>

<p><i>val log</i> : <b>t -&gt; t</b></p>
<p>Natural logarithm (in base <b>e</b> ).</p>

<p><i>val pow</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Power function. <b>pow z1 z2</b> returns <b>z1</b> to the <b>z2</b> power.</p>
