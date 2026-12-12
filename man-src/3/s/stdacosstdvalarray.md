---
title: "stdacosstdvalarray(3)"
name: "stdacosstdvalarray"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdacosstdvalarray/"
description: "std::acos(std::valarray) - std::acos(std::valarray)"
---

std::acos(std::valarray) - std::acos(std::valarray)

<h2>Synopsis</h2>

<pre><code>Defined in header&lt;valarray&gt;
    template &lt;class T&gt;
    valarray&lt;T&gt; acos(const valarray&lt;T&gt; &amp;va);</code></pre> 
For each element in va computes arc cosine of the value of the element. 

<h2>Parameters</h2>

va - value array to apply the operation to

<h2>Return value</h2>

Value array containing arc cosines of the values in va. 

<h2>Notes</h2>

Unqualified function (acos) is used to perform the computation. If such function is not available, std::acos is used due to argument dependent lookup.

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
&nbsp;&nbsp;valarray&lt;T&gt; acos(const valarray&lt;T&gt;&amp; va) 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;valarray&lt;T&gt; other = va; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for (T &amp;i : other) { 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;i = acos(i); 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return other; 
&nbsp;&nbsp;}

<h2>Example</h2>

// Run this code <pre><code>#include &lt;cmath&gt;
#include &lt;iostream&gt;
#include &lt;valarray&gt;
const double pi = 4.0 * atan(1.0);
int main()
{
    // take common x-values from unit circle
    std::valarray&lt;double&gt; v1 = {-1.0, -sqrt(3.0) / 2.0, -sqrt(2.0) / 2.0, -0.5, 0.0, 0.5, sqrt(2.0) / 2.0, sqrt(3.0) / 2.0, 1.0};
    std::valarray&lt;double&gt; v2 = std::acos(v1) * 180.0 / pi;
    ;
    for (double n : v2)
        std::cout &lt;&lt; std::fixed &lt;&lt; n &lt;&lt; ' ';
    std::cout &lt;&lt; '\n';
}
</code></pre>

<h2>Output:</h2>

&nbsp;&nbsp;180.000000 150.000000 135.000000 120.000000 90.000000 60.000000 45.000000 30.000000 0.000000

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;applies the function std::asin to each element of valarray 
asin(std::valarray) <i>(function template)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;applies the function std::atan to each element of valarray 
atan(std::valarray) <i>(function template)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;applies the function std::atan2 to a valarray and a value 
atan2(std::valarray) <i>(function template)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;applies the function std::cos to each element of valarray 
cos(std::valarray) <i>(function template)</i> 
acos 
acosf 
acosl computes arc cosine (arccos(x)) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
acos(std::complex) computes arc cosine of a complex number (arccos(z)) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> 
<i>(C++11)</i> 
