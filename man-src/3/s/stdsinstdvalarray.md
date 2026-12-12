---
title: "stdsinstdvalarray(3)"
name: "stdsinstdvalarray"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdsinstdvalarray/"
description: "std::sin(std::valarray) - std::sin(std::valarray)"
---

std::sin(std::valarray) - std::sin(std::valarray)

<h2>Synopsis</h2>

<pre><code>Defined in header&lt;valarray&gt;
    template &lt;class T&gt;
    valarray&lt;T&gt; sin(const valarray&lt;T&gt; &amp;va);</code></pre> 
For each element in va computes sine of the value of the element. 

<h2>Parameters</h2>

va - value array to apply the operation to

<h2>Return value</h2>

Value array containing sine of the values in va. 

<h2>Notes</h2>

Unqualified function (sin) is used to perform the computation. If such function is not available, std::sin is used due to argument dependent lookup.

The function can be implemented with the return type different from std::valarray. In this case, the replacement type has the following properties:
 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;* All const member functions of std::valarray are provided. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;* std::valarray, std::slice_array, std::gslice_array, std::mask_array and std::indirect_array can be constructed from the replacement type. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;* All functions accepting an argument of type const std::valarray&amp; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;except begin() and end() 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(since C++11)</i> should also accept the replacement type. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;* All functions accepting two arguments of type const std::valarray&amp; should accept every combination of const std::valarray&amp; and the replacement type. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;* The return type does not add more than two levels of template nesting over the most deeply-nested argument type. 

<h2>Possible implementation</h2>

&nbsp;&nbsp;template&lt;class T&gt; 
&nbsp;&nbsp;valarray&lt;T&gt; sin(const valarray&lt;T&gt;&amp; va) 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;valarray&lt;T&gt; other = va; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for (T &amp;i : other) { 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;i = sin(i); 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return other; 
&nbsp;&nbsp;}

<h2>Example</h2>

// Run this code <pre><code>#include &lt;iostream&gt;
#include &lt;valarray&gt;
#include &lt;cmath&gt;
const double pi = std::acos(-1);
int main()
{
    std::valarray&lt;double&gt; v1 = {0, 0.25, 0.5, 0.75, 1};
    std::valarray&lt;double&gt; v2 = std::sin(v1 * pi);
    for (double n : v2)
        std::cout &lt;&lt; std::fixed &lt;&lt; n &lt;&lt; ' ';
    std::cout &lt;&lt; '\n';
}
</code></pre>

<h2>Output:</h2>

&nbsp;&nbsp;0.000000 0.707107 1.000000 0.707107 0.000000

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;applies the function std::cos to each element of valarray 
cos(std::valarray) <i>(function template)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;applies the function std::tan to each element of valarray 
tan(std::valarray) <i>(function template)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;applies the function std::asin to each element of valarray 
asin(std::valarray) <i>(function template)</i> 
sin 
sinf 
sinl computes sine (sin(x)) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;computes sine of a complex number (sin(z)) 
sin(std::complex) <i>(function template)</i> 
