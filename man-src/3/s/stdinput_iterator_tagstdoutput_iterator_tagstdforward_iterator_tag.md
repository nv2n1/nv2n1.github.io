---
title: "stdinput_iterator_tagstdoutput_iterator_tagstdforward_iterator_tag(3)"
name: "stdinput_iterator_tagstdoutput_iterator_tagstdforward_iterator_tag"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdinput_iterator_tagstdoutput_iterator_tagstdforward_iterator_tag/"
description: "std::input_iterator_tag,std::output_iterator_tag,std::forward_iterator_tag, - std::input_iterator_tag,std::output_iterator_tag,std::forward_iterator_tag,"
---

std::input_iterator_tag,std::output_iterator_tag,std::forward_iterator_tag, - std::input_iterator_tag,std::output_iterator_tag,std::forward_iterator_tag,

<h2>Synopsis</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::contiguous_iterator_tag <pre><code>Defined in header&lt;iterator&gt;
    struct input_iterator_tag {
};
struct output_iterator_tag {
};
struct forward_iterator_tag : public input_iterator_tag {
};
struct bidirectional_iterator_tag : public forward_iterator_tag {
};
struct random_access_iterator_tag : public bidirectional_iterator_tag
{
};
struct contiguous_iterator_tag : public random_access_iterator_tag {
    (since C++ 20)
};</code></pre> 
Defines the category of an iterator. Each tag is an empty type and corresponds to 
one of the 
five 
<i>(until C++20)</i> 
six 
<i>(since C++20)</i>&nbsp;iterator categories: 
&nbsp;&nbsp;*&nbsp;input_iterator_tag corresponds to LegacyInputIterator. 
&nbsp;&nbsp;*&nbsp;output_iterator_tag corresponds to LegacyOutputIterator. 
&nbsp;&nbsp;*&nbsp;forward_iterator_tag corresponds to LegacyForwardIterator. 
&nbsp;&nbsp;*&nbsp;bidirectional_iterator_tag corresponds to LegacyBidirectionalIterator. 
&nbsp;&nbsp;*&nbsp;random_access_iterator_tag corresponds to LegacyRandomAccessIterator. 
&nbsp;&nbsp;*&nbsp;contiguous_iterator_tag corresponds to LegacyContiguousIterator.&nbsp;&nbsp;&nbsp;<i>(since C++20)</i> 
Iterator category tags carry information that can be used to select the most 
efficient algorithms for the specific requirement set that is implied by the 
category. 
For every iterator type It, a typedef std::iterator_traits&lt;It&gt;::iterator_category is 
available, which is an alias to one of these 
five 
<i>(until C++20)</i> 
six 
<i>(since C++20)</i>&nbsp;tag types. 
Additionally, std::iterator_traits&lt;It&gt;::iterator_concept may be used&nbsp;&nbsp;&nbsp;<i>(since C++20)</i> 
to indicate conformance to the iterator concepts. 
&nbsp;&nbsp;Notes&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(since C++17)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(until C++20)</i> 
There is no separate tag for LegacyContiguousIterator. 

<h2>Example</h2>

Common technique for algorithm selection based on iterator category tags is to use a 
dispatcher function&nbsp;(the alternative is std::enable_if) 
 // Run this code <pre><code>#include &lt;iostream&gt;
#include &lt;vector&gt;
#include &lt;list&gt;
#include &lt;iterator&gt;
template &lt;class BDIter&gt;
void alg(BDIter, BDIter, std::bidirectional_iterator_tag)
{
    std::cout &lt;&lt; &quot;alg() called for bidirectional iterator\n&quot;;
}
template &lt;class RAIter&gt;
void alg(RAIter, RAIter, std::random_access_iterator_tag)
{
    std::cout &lt;&lt; &quot;alg() called for random-access iterator\n&quot;;
}
template &lt;class Iter&gt;
void alg(Iter first, Iter last)
{
    alg(first, last,
        typename std::iterator_traits&lt;Iter&gt;::iterator_category());
}
int main()
{
    std::vector&lt;int&gt; v;
    alg(v.begin(), v.end());
    std::list&lt;int&gt; l;
    alg(l.begin(), l.end());
    //    std::istreambuf_iterator&lt;char&gt; i1(std::cin), i2;
    //    alg(i1, i2); // compile error: no matching function for call
}
</code></pre>

<h2>Output:</h2>

&nbsp;alg()&nbsp;called for random-access iterator 
&nbsp;alg()&nbsp;called for bidirectional iterator

<h2>See also</h2>

iterator&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;base class to ease the definition of required types for simple 
(deprecated in C++17)&nbsp;iterators 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(class template)</i> 
iterator_traits&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;provides uniform interface to the properties of an iterator 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(class template)</i> 
