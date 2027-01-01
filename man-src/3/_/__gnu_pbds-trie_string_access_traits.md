---
title: "__gnu_pbds::trie_string_access_traits(3)"
name: "__gnu_pbds-trie_string_access_traits"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-trie_string_access_traits/"
description: "__gnu_pbds::trie_string_access_traits< String, Min_E_Val, Max_E_Val, Reverse, _Alloc >"
---

<p>__gnu_pbds::trie_string_access_traits&lt; String, Min_E_Val, Max_E_Val, Reverse, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trie_policy.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>enum { reverse }
enum { min_e_val, max_e_val, max_size }
typedef detail::__conditional_type&lt; Reverse, typenameString::const_reverse_iterator, typenameString::const_iterator &gt;::__type const_iterator
Element const iterator type. typedef std::iterator_traits&lt; const_iterator &gt;::value_type e_type
Element type. typedef detail::rebind_traits&lt; _Alloc, key_type &gt;::const_reference key_const_reference
typedef String key_type
typedef _Alloc::size_type size_type</code></pre><h3>Static Public Member Functions</h3><p>static const_iterator begin (key_const_reference) Returns a const_iterator to the first element of key_const_reference agumnet. static size_type e_pos (e_type e) Maps an element to a position. static const_iterator end (key_const_reference) Returns a const_iterator to the after-last element of key_const_reference argument.</p><h2>Detailed Description</h2> <h3>template&lt;typename String = std::string, typename String::value_type Min_E_Val = detail::__numeric_traits&lt;typename String::value_type&gt;::__min, typename String::value_type Max_E_Val = detail::__numeric_traits&lt;typename String::value_type&gt;::__max, bool Reverse = false, typename _Alloc = std::allocator&lt;char&gt;&gt;</h3>
<p>struct __gnu_pbds::trie_string_access_traits&lt; String, Min_E_Val, Max_E_Val, Reverse, _Alloc &gt;&quot;Element access traits for string types.</p>

<p><b>Template Parameters</b></p>
<p><i>String</i> String type.
<br/>
<i>Min_E_Val</i> Minimal element value.
<br/>
<i>Max_E_Val</i> Maximum element value.
<br/>
<i>Reverse</i> Reverse iteration should be used. Default: false.
<br/>
<i>_Alloc</i> Allocator type.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename String = std::string, typename String::value_type Min_E_Val = detail::__numeric_traits&lt;typename String::value_type&gt;::__min, typename String::value_type Max_E_Val = detail::__numeric_traits&lt;typename String::value_type&gt;::__max, bool Reverse = false, typename _Alloc = std::allocator&lt;char&gt;&gt; typedef detail::__conditional_type&lt;Reverse,typenameString::const_reverse_iterator,typenameString::const_iterator&gt;::__type <b>__gnu_pbds::trie_string_access_traits</b>&lt; String, Min_E_Val, Max_E_Val, Reverse, _Alloc &gt;::const_iterator</h3>
<p>Element const iterator type.</p> <h3>template&lt;typename String = std::string, typename String::value_type Min_E_Val = detail::__numeric_traits&lt;typename String::value_type&gt;::__min, typename String::value_type Max_E_Val = detail::__numeric_traits&lt;typename String::value_type&gt;::__max, bool Reverse = false, typename _Alloc = std::allocator&lt;char&gt;&gt; typedef <b>std::iterator_traits</b>&lt;<b>const_iterator</b>&gt;::value_type <b>__gnu_pbds::trie_string_access_traits</b>&lt; String, Min_E_Val, Max_E_Val, Reverse, _Alloc &gt;::e_type</h3>
<p>Element type.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename String, typename String::value_type Min_E_Val, typename String::value_type Max_E_Val, bool Reverse, typename _Alloc&gt; <b>trie_string_access_traits</b>&lt; String, Min_E_Val, Max_E_Val, Reverse, _Alloc &gt;<b>::const_iterator</b> <b>__gnu_pbds::trie_string_access_traits</b>&lt; String, Min_E_Val, Max_E_Val, Reverse, _Alloc &gt;::begin (key_const_reference r_key) [inline], [static]</h3>
<p>Returns a const_iterator to the first element of key_const_reference agumnet.</p> <h3>template&lt;typename String, typename String::value_type Min_E_Val, typename String::value_type Max_E_Val, bool Reverse, typename _Alloc&gt; <b>trie_string_access_traits</b>&lt; String, Min_E_Val, Max_E_Val, Reverse, _Alloc &gt;::size_type <b>__gnu_pbds::trie_string_access_traits</b>&lt; String, Min_E_Val, Max_E_Val, Reverse, _Alloc &gt;::e_pos (<b>e_type</b> e) [inline], [static]</h3>
<p>Maps an element to a position.</p> <h3>template&lt;typename String, typename String::value_type Min_E_Val, typename String::value_type Max_E_Val, bool Reverse, typename _Alloc&gt; <b>trie_string_access_traits</b>&lt; String, Min_E_Val, Max_E_Val, Reverse, _Alloc &gt;<b>::const_iterator</b> <b>__gnu_pbds::trie_string_access_traits</b>&lt; String, Min_E_Val, Max_E_Val, Reverse, _Alloc &gt;::end (key_const_reference r_key) [inline], [static]</h3>
<p>Returns a const_iterator to the after-last element of key_const_reference argument.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
