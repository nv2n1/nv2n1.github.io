---
title: "std::mask_array(3)"
name: "std-mask_array"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-mask_array/"
description: "std::mask_array< _Tp > – Reference to selected subset of an array."
---

<p>std::mask_array&lt; _Tp &gt; – Reference to selected subset of an array.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mask_array.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>mask_array (const mask_array &amp;) Copy constructor. Both slices refer to the same underlying array. template&lt;class _Dom&gt; void operator%= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const void operator%= (const valarray&lt; _Tp &gt; &amp;) const Modulo slice elements by corresponding elements of v. template&lt;class _Dom&gt; void operator&amp;= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const void operator&amp;= (const valarray&lt; _Tp &gt; &amp;) const Logical and slice elements with corresponding elements of v. template&lt;class _Dom&gt; void operator*= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const void operator*= (const valarray&lt; _Tp &gt; &amp;) const Multiply slice elements by corresponding elements of v. template&lt;class _Dom&gt; void operator+= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const void operator+= (const valarray&lt; _Tp &gt; &amp;) const Add corresponding elements of v to slice elements. template&lt;class _Dom&gt; void operator-= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const void operator-= (const valarray&lt; _Tp &gt; &amp;) const Subtract corresponding elements of v from slice elements. template&lt;class _Dom&gt; void operator/= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const void operator/= (const valarray&lt; _Tp &gt; &amp;) const Divide slice elements by corresponding elements of v. template&lt;class _Dom&gt; void operator&lt;&lt;= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const void operator&lt;&lt;= (const valarray&lt; _Tp &gt; &amp;) const Left shift slice elements by corresponding elements of v. template&lt;class _Dom&gt; void operator= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const template&lt;class _Ex&gt; void operator= (const _Expr&lt; _Ex, _Tp &gt; &amp;__e) const void operator= (const _Tp &amp;) const Assign all slice elements to t. mask_array &amp; operator= (const mask_array &amp;) Assignment operator. Assigns elements to corresponding elements of a. void operator= (const valarray&lt; _Tp &gt; &amp;) const template&lt;class _Dom&gt; void operator&gt;&gt;= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const void operator&gt;&gt;= (const valarray&lt; _Tp &gt; &amp;) const Right shift slice elements by corresponding elements of v. template&lt;class _Dom&gt; void operator^= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const void operator^= (const valarray&lt; _Tp &gt; &amp;) const Logical xor slice elements with corresponding elements of v. template&lt;class _Dom&gt; void operator|= (const _Expr&lt; _Dom, _Tp &gt; &amp;) const void operator|= (const valarray&lt; _Tp &gt; &amp;) const Logical or slice elements with corresponding elements of v.</p><h3>Friends</h3><p>class valarray&lt; _Tp &gt;</p><h2>Detailed Description</h2> <h3>template&lt;class _Tp&gt;</h3>
<p>class std::mask_array&lt; _Tp &gt;&quot;Reference to selected subset of an array.</p>
<p>A mask_array is a reference to the actual elements of an array specified by a bitmask in the form of an array of bool. The way to get a mask_array is to call operator[](valarray&lt;bool&gt;) on a valarray. The returned mask_array then permits carrying operations out on the referenced subset of elements in the original valarray.</p>

<p>For example, if a mask_array is obtained using the array (false, true, false, true) as an argument, the mask array has two elements referring to array[1] and array[3] in the underlying array.</p>

<p><b>Parameters</b></p>
<p><i>Tp</i> Element type.</p> <h2>Member Function Documentation</h2> <h3>template&lt;class _Tp&gt; void <b>std::mask_array</b>&lt; _Tp &gt;::operator%= (const <b>valarray</b>&lt; _Tp &gt; &amp; ) const</h3>
<p>Modulo slice elements by corresponding elements of <i>v</i>.</p> <h3>template&lt;class _Tp&gt; void <b>std::mask_array</b>&lt; _Tp &gt;::operator&amp;= (const <b>valarray</b>&lt; _Tp &gt; &amp; ) const</h3>
<p>Logical and slice elements with corresponding elements of <i>v</i>.</p> <h3>template&lt;class _Tp&gt; void <b>std::mask_array</b>&lt; _Tp &gt;::operator*= (const <b>valarray</b>&lt; _Tp &gt; &amp; ) const</h3>
<p>Multiply slice elements by corresponding elements of <i>v</i>.</p> <h3>template&lt;class _Tp&gt; void <b>std::mask_array</b>&lt; _Tp &gt;::operator+= (const <b>valarray</b>&lt; _Tp &gt; &amp; ) const</h3>
<p>Add corresponding elements of <i>v</i> to slice elements.</p> <h3>template&lt;class _Tp&gt; void <b>std::mask_array</b>&lt; _Tp &gt;::operator-= (const <b>valarray</b>&lt; _Tp &gt; &amp; ) const</h3>
<p>Subtract corresponding elements of <i>v</i> from slice elements.</p> <h3>template&lt;class _Tp&gt; void <b>std::mask_array</b>&lt; _Tp &gt;::operator/= (const <b>valarray</b>&lt; _Tp &gt; &amp; ) const</h3>
<p>Divide slice elements by corresponding elements of <i>v</i>.</p> <h3>template&lt;class _Tp&gt; void <b>std::mask_array</b>&lt; _Tp &gt;::operator&lt;&lt;= (const <b>valarray</b>&lt; _Tp &gt; &amp; ) const</h3>
<p>Left shift slice elements by corresponding elements of <i>v</i>.</p> <h3>template&lt;class _Tp&gt; void <b>std::mask_array</b>&lt; _Tp &gt;::operator&gt;&gt;= (const <b>valarray</b>&lt; _Tp &gt; &amp; ) const</h3>
<p>Right shift slice elements by corresponding elements of <i>v</i>.</p> <h3>template&lt;class _Tp&gt; void <b>std::mask_array</b>&lt; _Tp &gt;::operator^= (const <b>valarray</b>&lt; _Tp &gt; &amp; ) const</h3>
<p>Logical xor slice elements with corresponding elements of <i>v</i>.</p> <h3>template&lt;class _Tp&gt; void <b>std::mask_array</b>&lt; _Tp &gt;::operator|= (const <b>valarray</b>&lt; _Tp &gt; &amp; ) const</h3>
<p>Logical or slice elements with corresponding elements of <i>v</i>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
