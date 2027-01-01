---
title: "Repr(3)"
name: "repr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-repr/"
description: "Repr – Functions defined on the low-level representations of values."
---

<p>Repr – Functions defined on the low-level representations of values.</p> <h2>Module</h2>
<p>Module Repr</p> <h2>Documentation</h2>
<p>Module <b>Repr</b> <br/> : <b>sig end</b></p>

<p>Functions defined on the low-level representations of values.</p>

<p><b>Since</b> 5.4</p>

 <h3>Physical comparison</h3>
<p><i>val phys_equal</i> : <b>'a -&gt; 'a -&gt; bool</b></p>

<p><b>phys_equal e1 e2</b> tests for physical equality of <b>e1</b> and <b>e2</b> . On mutable types such as references, arrays, byte sequences, records with mutable fields and objects with mutable instance variables, <b>phys_equal e1 e2</b> is true if and only if physical modification of <b>e1</b> also affects <b>e2</b> . On non-mutable types, the behavior of <b>phys_equal</b> is implementation-dependent; however, it is guaranteed that <b>phys_equal e1 e2</b> implies <b>compare e1 e2 = 0</b> .</p>

 <h3>Polymorphic comparison</h3>
<p><i>val equal</i> : <b>'a -&gt; 'a -&gt; bool</b></p>

<p><b>equal e1 e2</b> tests for structural equality of <b>e1</b> and <b>e2</b> . Mutable structures (e.g. references and arrays) are equal if and only if their current contents are structurally equal, even if the two mutable objects are not the same physical object. Equality between functional values raises <b>Invalid_argument</b> . Equality between cyclic data structures may not terminate.</p>

<p><i>val compare</i> : <b>'a -&gt; 'a -&gt; int</b></p>

<p><b>compare x y</b> returns <b>0</b> if <b>x</b> is equal to <b>y</b> , a negative integer if <b>x</b> is less than <b>y</b> , and a positive integer if <b>x</b> is greater than <b>y</b> . The ordering implemented by <b>compare</b> is compatible with the comparison predicates <b>(=)</b> , <b>(&lt;)</b> and <b>(&gt;)</b> , as well as the <b>equal</b> function defined above, with one difference on the treatment of the float value <b>nan</b> . Namely, the comparison predicates treat <b>nan</b> as different from any other float value, including itself; while <b>compare</b> treats <b>nan</b> as equal to itself and less than any other float value. This treatment of <b>nan</b> ensures that <b>compare</b> defines a total ordering relation.</p>

<p><b>compare</b> applied to functional values may raise <b>Invalid_argument</b> . <b>compare</b> applied to cyclic structures may not terminate.</p>
<p>The <b>compare</b> function can be used as the comparison function required by the <b>Set.Make</b> and <b>Map.Make</b> functors, as well as the <b>List.sort</b> and <b>Array.sort</b> functions.</p>

<p><i>val min</i> : <b>'a -&gt; 'a -&gt; 'a</b></p>
<p>Return the smaller of the two arguments. The result is unspecified if one of the arguments contains the float value <b>nan</b> .</p>

<p><i>val max</i> : <b>'a -&gt; 'a -&gt; 'a</b></p>
<p>Return the greater of the two arguments. The result is unspecified if one of the arguments contains the float value <b>nan</b> .</p>
