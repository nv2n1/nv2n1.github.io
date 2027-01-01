---
title: "__gnu_cxx::__rc_string_base(3)"
name: "__gnu_cxx-__rc_string_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__rc_string_base/"
description: "__gnu_cxx::__rc_string_base< _CharT, _Traits, _Alloc >"
---

<p>__gnu_cxx::__rc_string_base&lt; _CharT, _Traits, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rc_string_base.h&gt;</code></pre><p>Inherited by __gnu_cxx::__versa_string&lt; char, std::char_traits&lt; char &gt;, std::allocator&lt; char &gt;, __rc_string_base &gt; [private], __gnu_cxx::__versa_string&lt; wchar_t, std::char_traits&lt; wchar_t &gt;, std::allocator&lt; wchar_t &gt;, __rc_string_base &gt; [private], __gnu_cxx::__versa_string&lt; char16_t, std::char_traits&lt; char16_t &gt;, std::allocator&lt; char16_t &gt;, __rc_string_base &gt; [private], and __gnu_cxx::__versa_string&lt; char32_t, std::char_traits&lt; char32_t &gt;, std::allocator&lt; char32_t &gt;, __rc_string_base &gt; [private].</p><h3>Public Types</h3><pre><code>typedef _Util_Base::_CharT_alloc_type _CharT_alloc_type
typedef __vstring_utility&lt; _CharT, _Traits, _Alloc &gt; _Util_Base
typedef _Alloc allocator_type
typedef _CharT_alloc_type::size_type size_type
typedef _Traits traits_type
typedef _Traits::char_type value_type</code></pre><h3>Public Member Functions</h3><pre><code>__rc_string_base (__rc_string_base &amp;&amp;__rcs)
template&lt;typename _InputIterator&gt; __rc_string_base (_InputIterator __beg, _InputIterator __end, const _Alloc &amp;__a)
__rc_string_base (const __rc_string_base &amp;__rcs)
__rc_string_base (const _Alloc &amp;__a)
__rc_string_base (size_type __n, _CharT __c, const _Alloc &amp;__a)
void _M_assign (const __rc_string_base &amp;__rcs)
size_type _M_capacity () const
void _M_clear ()
bool _M_compare (const __rc_string_base &amp;) const
bool _M_compare (const __rc_string_base &amp;__rcs) const
bool _M_compare (const __rc_string_base &amp;__rcs) const
_CharT * _M_data () const
void _M_erase (size_type __pos, size_type __n)
allocator_type &amp; _M_get_allocator ()
const allocator_type &amp; _M_get_allocator () const
bool _M_is_shared () const
void _M_leak ()
size_type _M_length () const
size_type _M_max_size () const
void _M_mutate (size_type __pos, size_type __len1, const _CharT *__s, size_type __len2)
void _M_reserve (size_type __res)
void _M_set_leaked ()
void _M_set_length (size_type __n)
void _M_swap (__rc_string_base &amp;__rcs)
template&lt;typename _InIterator&gt; _CharT * _S_construct (_InIterator __beg, _InIterator __end, const _Alloc &amp;__a, std::forward_iterator_tag)</code></pre><h3>Protected Types</h3><pre><code>typedef __gnu_cxx::__normal_iterator&lt; const_pointer, __gnu_cxx::__versa_string&lt; _CharT, _Traits, _Alloc, __rc_string_base &gt; &gt; __const_rc_iterator
typedef __gnu_cxx::__normal_iterator&lt; const_pointer, __gnu_cxx::__versa_string&lt; _CharT, _Traits, _Alloc, __sso_string_base &gt; &gt; __const_sso_iterator
typedef __gnu_cxx::__normal_iterator&lt; pointer, __gnu_cxx::__versa_string&lt; _CharT, _Traits, _Alloc, __rc_string_base &gt; &gt; __rc_iterator
typedef __gnu_cxx::__normal_iterator&lt; pointer, __gnu_cxx::__versa_string&lt; _CharT, _Traits, _Alloc, __sso_string_base &gt; &gt; __sso_iterator
typedef __alloc_traits&lt; _CharT_alloc_type &gt; _CharT_alloc_traits
typedef _CharT_alloc_traits::const_pointer const_pointer
typedef _CharT_alloc_type::difference_type difference_type
typedef _CharT_alloc_traits::pointer pointer</code></pre><h3>Static Protected Member Functions</h3><pre><code>static void _S_assign (_CharT *__d, size_type __n, _CharT __c)
static int _S_compare (size_type __n1, size_type __n2)
static void _S_copy (_CharT *__d, const _CharT *__s, size_type __n)
static void _S_copy_chars (_CharT *__p, __const_rc_iterator __k1, __const_rc_iterator __k2)
static void _S_copy_chars (_CharT *__p, __const_sso_iterator __k1, __const_sso_iterator __k2)
static void _S_copy_chars (_CharT *__p, __rc_iterator __k1, __rc_iterator __k2)
static void _S_copy_chars (_CharT *__p, __sso_iterator __k1, __sso_iterator __k2)
static void _S_copy_chars (_CharT *__p, _CharT *__k1, _CharT *__k2)
template&lt;typename _Iterator&gt; static void _S_copy_chars (_CharT *__p, _Iterator __k1, _Iterator __k2)
static void _S_copy_chars (_CharT *__p, const _CharT *__k1, const _CharT *__k2)
static void _S_move (_CharT *__d, const _CharT *__s, size_type __n)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt;</h3>
<p>class __gnu_cxx::__rc_string_base&lt; _CharT, _Traits, _Alloc &gt;&quot;Documentation? What's that? Nathan Myers ncm@cantrip.org.</p>

<p>A string looks like this:</p>

<pre>                                     [_Rep]
                                     _M_length
[__rc_string_base&lt;char_type&gt;]        _M_capacity
_M_dataplus                          _M_refcount
_M_p ----------------&gt;               unnamed array of char_type</pre>
<p>Where the _M_p points to the first character in the string, and you cast it to a pointer-to-_Rep and subtract 1 to get a pointer to the header.</p>

<p>This approach has the enormous advantage that a string object requires only one allocation. All the ugliness is confined within a single pair of inline functions, which each compile to a single <i>add</i> instruction: _Rep::_M_refdata(), and __rc_string_base::_M_rep(); and the allocation function which gets a block of raw bytes and with room enough and constructs a _Rep object at the front.</p>

<p>The reason you want _M_data pointing to the character array and not the _Rep is so that the debugger can see the string contents. (Probably we should add a non-inline member to get the _Rep for the debugger to use, so users can check the actual string length.)</p>

<p>Note that the _Rep object is a POD so that you can have a static <i>empty string</i> _Rep object already <i>constructed</i> before static constructors have run. The reference-count encoding is chosen so that a 0 indicates one reference, so you never try to destroy the empty-string _Rep object.</p>

<p>All but the last paragraph is considered pretty conventional for a C++ string implementation.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
