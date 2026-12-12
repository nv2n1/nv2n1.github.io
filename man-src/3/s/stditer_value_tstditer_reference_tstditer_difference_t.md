---
title: "stditer_value_tstditer_reference_tstditer_difference_t(3)"
name: "stditer_value_tstditer_reference_tstditer_difference_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stditer_value_tstditer_reference_tstditer_difference_t/"
description: "std::iter_value_t,std::iter_reference_t,std::iter_difference_t, - std::iter_value_t,std::iter_reference_t,std::iter_difference_t,"
---

std::iter_value_t,std::iter_reference_t,std::iter_difference_t, - std::iter_value_t,std::iter_reference_t,std::iter_difference_t,

<h2>Synopsis</h2>

<pre><code>Defined in header &lt;iterator&gt;
template&lt; class T &gt;
concept /*dereferenceable*/ = /* see below */; // exposition only
template&lt; class T &gt;                                                      (1) (since
using iter_value_t = /* see below */;                                        C++20)
template&lt; /*dereferenceable*/ T &gt;                                        (2) (since
using iter_reference_t = decltype(*std::declval&lt;T&amp;&gt;());                      C++20)
template&lt; class T &gt;                                                      (3) (since
using iter_difference_t = /* see below */;                                   C++20)
template&lt; /*dereferenceable*/ T&gt;
requires /* see below */                                                 (4) (since
C++20)
using iter_rvalue_reference_t =
decltype(ranges::iter_move(std::declval&lt;T&amp;&gt;()));
template&lt; Readable T &gt;
using iter_common_reference_t =                                          (5) (since
std::common_reference_t&lt;std::iter_reference_t&lt;T&gt;,                            C++20)
std::iter_value_t&lt;T&gt;&amp;&gt;;</code></pre> 
Compute the associated types of an iterator. The exposition-only concept 
dereferenceable is satisfied if and only if the expression&nbsp;*std::declval&lt;T&amp;&gt;()&nbsp;is 
valid and has a referenceable type&nbsp;(in particular, not void). 
1)&nbsp;Computes the value type of T. If std::iterator_traits&lt;T&gt;&nbsp;is not specialized, then 
std::iter_value_t&lt;T&gt;&nbsp;is std::readable_traits&lt;T&gt;::value_type. Otherwise, it is 
std::iterator_traits&lt;T&gt;::value_type. 
2)&nbsp;Computes the reference type of T. 
3)&nbsp;Computes the difference type of T. If std::iterator_traits&lt;T&gt;&nbsp;is not specialized, 
then std::iter_difference_t&lt;T&gt;&nbsp;is std::incrementable_traits&lt;T&gt;::difference_type. 
Otherwise, it is std::iterator_traits&lt;T&gt;::difference_type. 
4)&nbsp;Computes the rvalue reference type of T. The&nbsp;&quot;see below&quot;&nbsp;portion of the 
constraint on this alias template is satisfied if and only if the expression 
ranges::iter_move(std::declval&lt;T&amp;&gt;())&nbsp;is valid and has a referenceable type&nbsp;(in 
particular, not void). 
5)&nbsp;Computes the common reference type of T. This is the common reference type 
between its reference type and an lvalue reference to its value type. 

<h2>See also</h2>

Readable&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specifies that a type is readable by applying operator&nbsp;* 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(concept) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specifies that a Semiregular type can be incremented with pre- 
WeaklyIncrementable&nbsp;&nbsp;and post-increment operators 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(concept) 
readable_traits&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;computes the value type of a Readable type 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(class template)</i> 
incrementable_traits computes the difference type of a WeaklyIncrementable type 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(class template)</i> 
iterator_traits&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;provides uniform interface to the properties of an iterator 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(class template)</i> 
