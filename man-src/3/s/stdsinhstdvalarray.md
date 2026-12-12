---
title: "stdsinhstdvalarray(3)"
name: "stdsinhstdvalarray"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdsinhstdvalarray/"
description: "std::sinh(std::valarray) - std::sinh(std::valarray)"
---

std::sinh(std::valarray) - std::sinh(std::valarray)

<h2>Synopsis</h2>

<pre><code>Defined in header&lt;valarray&gt;
    template &lt;class T&gt;
    valarray&lt;T&gt; sinh(const valarray&lt;T&gt; &amp;va);</code></pre> 
For each element in va computes hyperbolic sine of the value of the element. 

<h2>Parameters</h2>

va - value array to apply the operation to

<h2>Return value</h2>

Value array containing hyperbolic sine of the values in va. 

<h2>Notes</h2>

<pre><code>Unqualified function (sinh) is used to perform the computation. If such function is not available, std::sinh is used due to argument dependent lookup.
The function can be implemented with the return type different from std::valarray. In this case, the replacement type has the following properties:
</code></pre> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;* All const member functions of std::valarray are provided. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;* std::valarray, std::slice_array, std::gslice_array, std::mask_array and std::indirect_array can be constructed from the replacement type. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;* All functions accepting an argument of type const std::valarray&amp; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;except begin() and end() 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(since C++11)</i> should also accept the replacement type. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;* All functions accepting two arguments of type const std::valarray&amp; should accept every combination of const std::valarray&amp; and the replacement type. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;* The return type does not add more than two levels of template nesting over the most deeply-nested argument type. 

<h2>Possible implementation</h2>

&nbsp;&nbsp;template&lt;class T&gt; 
&nbsp;&nbsp;valarray&lt;T&gt; sinh(const valarray&lt;T&gt;&amp; va) 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;valarray&lt;T&gt; other = va; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for (T &amp;i : other) { 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;i = sinh(i); 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return other; 
&nbsp;&nbsp;}

<h2>Example</h2>

&nbsp;This section is incomplete 
&nbsp;Reason: no example 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;applies the function std::cosh to each element of valarray 
cosh(std::valarray) <i>(function template)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;applies the function std::tanh to each element of valarray 
tanh(std::valarray) <i>(function template)</i> 
sinh 
sinhf 
sinhl computes hyperbolic sine (sh(x)) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;computes hyperbolic sine of a complex number (sh(z)) 
sinh(std::complex) <i>(function template)</i> 
