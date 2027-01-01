---
title: "std::array(3)"
name: "std-array"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-array/"
description: "std::array< _Tp, _Nm > – A standard container for storing a fixed size sequence of elements."
---

<p>std::array&lt; _Tp, _Nm &gt; – A standard container for storing a fixed size sequence of elements.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;array&gt;</code></pre><h3>Public Types</h3><pre><code>typedef __array_traits&lt; _Tp, _Nm &gt; _AT_Type
typedef const value_type * const_iterator
typedef const value_type * const_pointer
typedef const value_type &amp; const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef std::ptrdiff_t difference_type
typedef value_type * iterator
typedef value_type * pointer
typedef value_type &amp; reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><pre><code>constexpr reference at (size_type __n)
constexpr const_reference at (size_type __n) const
constexpr const_reference back () const noexcept
constexpr reference back () noexcept
constexpr const_iterator begin () const noexcept
constexpr iterator begin () noexcept
constexpr const_iterator cbegin () const noexcept
constexpr const_iterator cend () const noexcept
constexpr const_reverse_iterator crbegin () const noexcept
constexpr const_reverse_iterator crend () const noexcept
constexpr const_pointer data () const noexcept
constexpr pointer data () noexcept
constexpr bool empty () const noexcept
constexpr const_iterator end () const noexcept
constexpr iterator end () noexcept
constexpr void fill (const value_type &amp;__u)
constexpr const_reference front () const noexcept
constexpr reference front () noexcept
constexpr size_type max_size () const noexcept
constexpr const_reference operator[] (size_type __n) const noexcept
constexpr reference operator[] (size_type __n) noexcept
constexpr const_reverse_iterator rbegin () const noexcept
constexpr reverse_iterator rbegin () noexcept
constexpr const_reverse_iterator rend () const noexcept
constexpr reverse_iterator rend () noexcept
constexpr size_type size () const noexcept
constexpr void swap (array &amp;__other) noexcept(_AT_Type::_Is_nothrow_swappable::value)</code></pre><h3>Public Attributes</h3><p>_AT_Type::_Type _M_elems</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, std::size_t _Nm&gt;</h3>
<p>struct std::array&lt; _Tp, _Nm &gt;&quot;A standard container for storing a fixed size sequence of elements.</p>
<p>Meets the requirements of a container, a reversible container, and a sequence.</p>

<p>Sets support random access iterators.</p>

<p><b>Template Parameters</b></p>
<p><i>Tp</i> Type of element. Required to be a complete type.
<br/>
<i>Nm</i> Number of elements.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
