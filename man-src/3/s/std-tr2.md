---
title: "std::tr2(3)"
name: "std-tr2"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-tr2/"
description: "std::tr2 – Namespace for non-standard \"TR2\" extensions."
---

<p>std::tr2 – Namespace for non-standard &quot;TR2&quot; extensions.</p>
 <h2>SYNOPSIS</h2>
<h3>Namespaces</h3><p>namespace __detail Implementation details not part of the namespace std::tr2 interface.</p><h3>Classes</h3><p>struct __dynamic_bitset_base struct __reflection_typelist struct __reflection_typelist&lt; _First, _Rest... &gt; Partial specialization. struct __reflection_typelist&lt;&gt; Specialization for an empty typelist. struct bases Sequence abstraction metafunctions for manipulating a typelist. class bool_set struct direct_bases Enumerate all the direct base classes of a class. Form of a typelist. class dynamic_bitset The dynamic_bitset class represents a sequence of bits.</p><h3>Functions</h3><pre><code>bool certainly (bool_set __b)
bool contains (bool_set __s, bool_set __t)
bool equals (bool_set __s, bool_set __t)
bool is_emptyset (bool_set __b)
bool is_indeterminate (bool_set __b)
bool is_singleton (bool_set __b)
bool_set operator!= (bool __s, bool_set __t)
bool_set operator!= (bool_set __s, bool __t)
bool_set operator!= (bool_set __s, bool_set __t)
bool_set operator&amp; (bool __s, bool_set __t)
bool_set operator&amp; (bool_set __s, bool __t)
template&lt;typename _CharT, typename _Traits, typename _WordT, typename _Alloc&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__x)
Stream output operator for dynamic_bitset. bool_set operator== (bool __s, bool_set __t)
bool_set operator== (bool_set __s, bool __t)
template&lt;typename _CharT, typename _Traits, typename _WordT, typename _Alloc&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__x)
Stream input operator for dynamic_bitset. bool_set operator^ (bool __s, bool_set __t)
bool_set operator^ (bool_set __s, bool __t)
bool_set operator| (bool __s, bool_set __t)
bool_set operator| (bool_set __s, bool __t)
bool possibly (bool_set __b)
bool_set set_complement (bool_set __b)
bool_set set_intersection (bool __s, bool_set __t)
bool_set set_intersection (bool_set __s, bool __t)
bool_set set_intersection (bool_set __s, bool_set __t)
bool_set set_union (bool __s, bool_set __t)
bool_set set_union (bool_set __s, bool __t)
bool_set set_union (bool_set __s, bool_set __t)</code></pre><p>template&lt;typename _WordT, typename _Alloc&gt; bool operator!= (const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__lhs, const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__rhs) These comparisons for equality/inequality are, well, bitwise. template&lt;typename _WordT, typename _Alloc&gt; bool operator&lt;= (const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__lhs, const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__rhs) These comparisons for equality/inequality are, well, bitwise. template&lt;typename _WordT, typename _Alloc&gt; bool operator&gt; (const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__lhs, const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__rhs) These comparisons for equality/inequality are, well, bitwise. template&lt;typename _WordT, typename _Alloc&gt; bool operator&gt;= (const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__lhs, const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__rhs) These comparisons for equality/inequality are, well, bitwise.</p><p>template&lt;typename _WordT, typename _Alloc&gt; dynamic_bitset&lt; _WordT, _Alloc &gt; operator&amp; (const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__x, const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__y) Global bitwise operations on bitsets. template&lt;typename _WordT, typename _Alloc&gt; dynamic_bitset&lt; _WordT, _Alloc &gt; operator| (const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__x, const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__y) Global bitwise operations on bitsets. template&lt;typename _WordT, typename _Alloc&gt; dynamic_bitset&lt; _WordT, _Alloc &gt; operator^ (const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__x, const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__y) Global bitwise operations on bitsets. template&lt;typename _WordT, typename _Alloc&gt; dynamic_bitset&lt; _WordT, _Alloc &gt; operator- (const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__x, const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;__y) Global bitwise operations on bitsets.</p><h2>Detailed Description</h2>
<p>Namespace for non-standard &quot;TR2&quot; extensions.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
