---
title: "__gnu_cxx::_Pointer_adapter(3)"
name: "__gnu_cxx-_pointer_adapter"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-_pointer_adapter/"
description: "__gnu_cxx::_Pointer_adapter< _Storage_policy >"
---

<p>__gnu_cxx::_Pointer_adapter&lt; _Storage_policy &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pointer.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::ptrdiff_t difference_type
typedef _Storage_policy::element_type element_type
typedef std::random_access_iterator_tag iterator_category
typedef _Pointer_adapter pointer
typedef _Reference_type&lt; element_type &gt;::reference reference
typedef _Unqualified_type&lt; element_type &gt;::type value_type</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _Up&gt; _Pointer_adapter (_Up *__arg) _Pointer_adapter (const _Pointer_adapter &amp;__arg) template&lt;typename _Up&gt; _Pointer_adapter (const _Pointer_adapter&lt; _Up &gt; &amp;__arg) _Pointer_adapter (element_type *__arg=0) operator bool () const reference operator* () const _Pointer_adapter &amp; operator++ () _Pointer_adapter operator++ (int) _Pointer_adapter &amp; operator+= (int __offset) _Pointer_adapter &amp; operator+= (long __offset) _Pointer_adapter &amp; operator+= (long long __offset) _Pointer_adapter &amp; operator+= (short __offset) _Pointer_adapter &amp; operator+= (unsigned int __offset) _Pointer_adapter &amp; operator+= (unsigned long __offset) _Pointer_adapter &amp; operator+= (unsigned long long __offset) _Pointer_adapter &amp; operator+= (unsigned short __offset) template&lt;typename _Up&gt; std::ptrdiff_t operator- (const _Pointer_adapter&lt; _Up &gt; &amp;__rhs) const _Pointer_adapter &amp; operator-- () _Pointer_adapter operator-- (int) _Pointer_adapter &amp; operator-= (int __offset) _Pointer_adapter &amp; operator-= (long __offset) _Pointer_adapter &amp; operator-= (long long __offset) _Pointer_adapter &amp; operator-= (short __offset) _Pointer_adapter &amp; operator-= (unsigned int __offset) _Pointer_adapter &amp; operator-= (unsigned long __offset) _Pointer_adapter &amp; operator-= (unsigned long long __offset) _Pointer_adapter &amp; operator-= (unsigned short __offset) element_type * operator-&gt; () const template&lt;typename _Up&gt; _Pointer_adapter &amp; operator= (_Up *__arg) _Pointer_adapter &amp; operator= (const _Pointer_adapter &amp;__arg) template&lt;typename _Up&gt; _Pointer_adapter &amp; operator= (const _Pointer_adapter&lt; _Up &gt; &amp;__arg) reference operator[] (std::ptrdiff_t __index) const</p><h3>Friends</h3><pre><code>_Pointer_adapter operator+ (const _Pointer_adapter &amp;__lhs, int __offset)
_Pointer_adapter operator+ (const _Pointer_adapter &amp;__lhs, long __offset)
_Pointer_adapter operator+ (const _Pointer_adapter &amp;__lhs, long long __offset)
_Pointer_adapter operator+ (const _Pointer_adapter &amp;__lhs, short __offset)
_Pointer_adapter operator+ (const _Pointer_adapter &amp;__lhs, unsigned int __offset)
_Pointer_adapter operator+ (const _Pointer_adapter &amp;__lhs, unsigned long __offset)
_Pointer_adapter operator+ (const _Pointer_adapter &amp;__lhs, unsigned long long __offset)
_Pointer_adapter operator+ (const _Pointer_adapter &amp;__lhs, unsigned short __offset)
_Pointer_adapter operator+ (int __offset, const _Pointer_adapter &amp;__rhs)
_Pointer_adapter operator+ (long __offset, const _Pointer_adapter &amp;__rhs)
_Pointer_adapter operator+ (long long __offset, const _Pointer_adapter &amp;__rhs)
_Pointer_adapter operator+ (short __offset, const _Pointer_adapter &amp;__rhs)
_Pointer_adapter operator+ (unsigned int __offset, const _Pointer_adapter &amp;__rhs)
_Pointer_adapter operator+ (unsigned long __offset, const _Pointer_adapter &amp;__rhs)
_Pointer_adapter operator+ (unsigned long long __offset, const _Pointer_adapter &amp;__rhs)
_Pointer_adapter operator+ (unsigned short __offset, const _Pointer_adapter &amp;__rhs)
template&lt;typename _Up&gt; std::ptrdiff_t operator- (_Up *__lhs, const _Pointer_adapter &amp;__rhs)
template&lt;typename _Up&gt; std::ptrdiff_t operator- (const _Pointer_adapter &amp;__lhs, _Up *__rhs)
std::ptrdiff_t operator- (const _Pointer_adapter &amp;__lhs, element_type *__rhs)
_Pointer_adapter operator- (const _Pointer_adapter &amp;__lhs, int __offset)
_Pointer_adapter operator- (const _Pointer_adapter &amp;__lhs, long __offset)
_Pointer_adapter operator- (const _Pointer_adapter &amp;__lhs, long long __offset)
_Pointer_adapter operator- (const _Pointer_adapter &amp;__lhs, short __offset)
_Pointer_adapter operator- (const _Pointer_adapter &amp;__lhs, unsigned int __offset)
_Pointer_adapter operator- (const _Pointer_adapter &amp;__lhs, unsigned long __offset)
_Pointer_adapter operator- (const _Pointer_adapter &amp;__lhs, unsigned long long __offset)
_Pointer_adapter operator- (const _Pointer_adapter &amp;__lhs, unsigned short __offset)
std::ptrdiff_t operator- (element_type *__lhs, const _Pointer_adapter &amp;__rhs)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Storage_policy&gt;</h3>
<p>class __gnu_cxx::_Pointer_adapter&lt; _Storage_policy &gt;&quot;The following provides an 'alternative pointer' that works with the containers when specified as the pointer typedef of the allocator.</p>

<p>The pointer type used with the containers doesn't have to be this class, but it must support the implicit conversions, pointer arithmetic, comparison operators, etc. that are supported by this class, and avoid raising compile-time ambiguities. Because creating a working pointer can be challenging, this pointer template was designed to wrapper an easier storage policy type, so that it becomes reusable for creating other pointer types.</p>

<p>A key point of this class is also that it allows container writers to 'assume' Allocator::pointer is a typedef for a normal pointer. This class supports most of the conventions of a true pointer, and can, for instance handle implicit conversion to const and base class pointer types. The only impositions on container writers to support extended pointers are: 1) use the Allocator::pointer typedef appropriately for pointer types. 2) if you need pointer casting, use the __pointer_cast&lt;&gt; functions from ext/cast.h. This allows pointer cast operations to be overloaded as necessary by custom pointers.</p>

<p>Note: The const qualifier works with this pointer adapter as follows:</p>

<p>_Tp* == _Pointer_adapter&lt;_Std_pointer_impl&lt;_Tp&gt; &gt;; const _Tp* == _Pointer_adapter&lt;_Std_pointer_impl&lt;const _Tp&gt; &gt;; _Tp* const == const _Pointer_adapter&lt;_Std_pointer_impl&lt;_Tp&gt; &gt;; const _Tp* const == const _Pointer_adapter&lt;_Std_pointer_impl&lt;const _Tp&gt; &gt;;</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
