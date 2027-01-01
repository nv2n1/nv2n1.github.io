---
title: "__gnu_cxx::slist(3)"
name: "__gnu_cxx-slist"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-slist/"
description: "__gnu_cxx::slist< _Tp, _Alloc >"
---

<p>__gnu_cxx::slist&lt; _Tp, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;slist&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Base::allocator_type allocator_type
typedef _Slist_iterator&lt; _Tp, const _Tp &amp;, const _Tp * &gt; const_iterator
typedef const value_type * const_pointer
typedef const value_type &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef _Slist_iterator&lt; _Tp, _Tp &amp;, _Tp * &gt; iterator
typedef value_type * pointer
typedef value_type &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><pre><code>template&lt;class _InputIterator&gt; slist (_InputIterator __first, _InputIterator __last, const allocator_type &amp;__a=allocator_type())
slist (const allocator_type &amp;__a=allocator_type())
slist (const slist &amp;__x)
slist (size_type __n)
slist (size_type __n, const value_type &amp;__x, const allocator_type &amp;__a=allocator_type())
template&lt;class _InputIterator&gt; void _M_assign_dispatch (_InputIterator __first, _InputIterator __last, std::__false_type)
template&lt;class _Integer&gt; void _M_assign_dispatch (_Integer __n, _Integer __val, std::__true_type)
void _M_fill_assign (size_type __n, const _Tp &amp;__val)
template&lt;class _InputIterator&gt; void assign (_InputIterator __first, _InputIterator __last)
void assign (size_type __n, const _Tp &amp;__val)
iterator before_begin ()
const_iterator before_begin () const
iterator begin ()
const_iterator begin () const
void clear ()
bool empty () const
iterator end ()
const_iterator end () const
iterator erase (iterator __first, iterator __last)
iterator erase (iterator __pos)
iterator erase_after (iterator __before_first, iterator __last)
iterator erase_after (iterator __pos)
reference front ()
const_reference front () const
allocator_type get_allocator () const
iterator insert (iterator __pos)
template&lt;class _InIterator&gt; void insert (iterator __pos, _InIterator __first, _InIterator __last)
iterator insert (iterator __pos, const value_type &amp;__x)
void insert (iterator __pos, size_type __n, const value_type &amp;__x)
iterator insert_after (iterator __pos)
template&lt;class _InIterator&gt; void insert_after (iterator __pos, _InIterator __first, _InIterator __last)
iterator insert_after (iterator __pos, const value_type &amp;__x)
void insert_after (iterator __pos, size_type __n, const value_type &amp;__x)
size_type max_size () const
template&lt;class _StrictWeakOrdering&gt; void merge (slist &amp;, _StrictWeakOrdering)
void merge (slist &amp;__x)
slist &amp; operator= (const slist &amp;__x)
void pop_front ()
iterator previous (const_iterator __pos)
const_iterator previous (const_iterator __pos) const
void push_front ()
void push_front (const value_type &amp;__x)
void remove (const _Tp &amp;__val)
template&lt;class _Predicate&gt; void remove_if (_Predicate __pred)
void resize (size_type new_size)
void resize (size_type new_size, const _Tp &amp;__x)
void reverse ()
size_type size () const
void sort ()
template&lt;class _StrictWeakOrdering&gt; void sort (_StrictWeakOrdering __comp)
void splice (iterator __pos, slist &amp;__x)
void splice (iterator __pos, slist &amp;__x, iterator __first, iterator __last)
void splice (iterator __pos, slist &amp;__x, iterator __i)
void splice_after (iterator __pos, iterator __before_first, iterator __before_last)
void splice_after (iterator __pos, iterator __prev)
void splice_after (iterator __pos, slist &amp;__x)
void swap (slist &amp;__x)
void unique ()
template&lt;class _BinaryPredicate&gt; void unique (_BinaryPredicate __pred)</code></pre><h3>Static Private Member Functions</h3><p>static constexpr size_type max_size (const _Alloc &amp;__a) noexcept The maximum supported allocation size.</p><h2>Detailed Description</h2> <h3>template&lt;class _Tp, class _Alloc = std::allocator&lt;_Tp&gt;&gt;</h3>
<p>class __gnu_cxx::slist&lt; _Tp, _Alloc &gt;&quot;This is an SGI extension.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
