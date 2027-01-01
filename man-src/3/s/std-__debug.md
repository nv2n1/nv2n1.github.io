---
title: "std::__debug(3)"
name: "std-__debug"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__debug/"
description: "std::__debug – GNU debug code, replaces standard behavior with debug behavior."
---

<p>std::__debug – GNU debug code, replaces standard behavior with debug behavior.</p>
 <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class bitset Class std::bitset with additional safety/checking/debug instrumentation. class deque Class std::deque with safety/checking/debug instrumentation. class forward_list Class std::forward_list with safety/checking/debug instrumentation. class list Class std::list with safety/checking/debug instrumentation. class map Class std::map with safety/checking/debug instrumentation. class multimap Class std::multimap with safety/checking/debug instrumentation. class multiset Class std::multiset with safety/checking/debug instrumentation. class set Class std::set with safety/checking/debug instrumentation. class unordered_map Class std::unordered_map with safety/checking/debug instrumentation. class unordered_multimap Class std::unordered_multimap with safety/checking/debug instrumentation. class unordered_multiset Class std::unordered_multiset with safety/checking/debug instrumentation. class unordered_set Class std::unordered_set with safety/checking/debug instrumentation. class vector Class std::vector with safety/checking/debug instrumentation.</p><h3>Functions</h3><pre><code>template&lt;typename _Tp, typename _Alloc&gt; bool operator!= (const deque&lt; _Tp, _Alloc &gt; &amp;__lhs, const deque&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator!= (const forward_list&lt; _Tp, _Alloc &gt; &amp;__lx, const forward_list&lt; _Tp, _Alloc &gt; &amp;__ly)
template&lt;typename _Tp, typename _Alloc&gt; bool operator!= (const list&lt; _Tp, _Alloc &gt; &amp;__lhs, const list&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator!= (const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator!= (const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator!= (const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator!= (const set&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const set&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Hash, typename _Pred, typename _Alloc&gt; bool operator!= (const unordered_map&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__x, const unordered_map&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__y)
template&lt;typename _Key, typename _Tp, typename _Hash, typename _Pred, typename _Alloc&gt; bool operator!= (const unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__x, const unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__y)
template&lt;typename _Value, typename _Hash, typename _Pred, typename _Alloc&gt; bool operator!= (const unordered_multiset&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__x, const unordered_multiset&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__y)
template&lt;typename _Value, typename _Hash, typename _Pred, typename _Alloc&gt; bool operator!= (const unordered_set&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__x, const unordered_set&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__y)
template&lt;typename _Tp, typename _Alloc&gt; bool operator!= (const vector&lt; _Tp, _Alloc &gt; &amp;__lhs, const vector&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;size_t _Nb&gt; bitset&lt; _Nb &gt; operator&amp; (const bitset&lt; _Nb &gt; &amp;__x, const bitset&lt; _Nb &gt; &amp;__y) noexcept
template&lt;typename _Tp, typename _Alloc&gt; bool operator&lt; (const deque&lt; _Tp, _Alloc &gt; &amp;__lhs, const deque&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&lt; (const forward_list&lt; _Tp, _Alloc &gt; &amp;__lx, const forward_list&lt; _Tp, _Alloc &gt; &amp;__ly)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&lt; (const list&lt; _Tp, _Alloc &gt; &amp;__lhs, const list&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator&lt; (const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator&lt; (const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator&lt; (const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator&lt; (const set&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const set&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&lt; (const vector&lt; _Tp, _Alloc &gt; &amp;__lhs, const vector&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _CharT, typename _Traits, size_t _Nb&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const bitset&lt; _Nb &gt; &amp;__x)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&lt;= (const deque&lt; _Tp, _Alloc &gt; &amp;__lhs, const deque&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&lt;= (const forward_list&lt; _Tp, _Alloc &gt; &amp;__lx, const forward_list&lt; _Tp, _Alloc &gt; &amp;__ly)
Based on operator&lt;. template&lt;typename _Tp, typename _Alloc&gt; bool operator&lt;= (const list&lt; _Tp, _Alloc &gt; &amp;__lhs, const list&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator&lt;= (const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator&lt;= (const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator&lt;= (const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator&lt;= (const set&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const set&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&lt;= (const vector&lt; _Tp, _Alloc &gt; &amp;__lhs, const vector&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator== (const deque&lt; _Tp, _Alloc &gt; &amp;__lhs, const deque&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator== (const forward_list&lt; _Tp, _Alloc &gt; &amp;__lx, const forward_list&lt; _Tp, _Alloc &gt; &amp;__ly)
template&lt;typename _Tp, typename _Alloc&gt; bool operator== (const list&lt; _Tp, _Alloc &gt; &amp;__lhs, const list&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator== (const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator== (const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator== (const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator== (const set&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const set&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Hash, typename _Pred, typename _Alloc&gt; bool operator== (const unordered_map&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__x, const unordered_map&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__y)
template&lt;typename _Key, typename _Tp, typename _Hash, typename _Pred, typename _Alloc&gt; bool operator== (const unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__x, const unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__y)
template&lt;typename _Value, typename _Hash, typename _Pred, typename _Alloc&gt; bool operator== (const unordered_multiset&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__x, const unordered_multiset&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__y)
template&lt;typename _Value, typename _Hash, typename _Pred, typename _Alloc&gt; bool operator== (const unordered_set&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__x, const unordered_set&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__y)
template&lt;typename _Tp, typename _Alloc&gt; bool operator== (const vector&lt; _Tp, _Alloc &gt; &amp;__lhs, const vector&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&gt; (const deque&lt; _Tp, _Alloc &gt; &amp;__lhs, const deque&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&gt; (const forward_list&lt; _Tp, _Alloc &gt; &amp;__lx, const forward_list&lt; _Tp, _Alloc &gt; &amp;__ly)
Based on operator&lt;. template&lt;typename _Tp, typename _Alloc&gt; bool operator&gt; (const list&lt; _Tp, _Alloc &gt; &amp;__lhs, const list&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator&gt; (const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator&gt; (const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator&gt; (const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator&gt; (const set&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const set&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&gt; (const vector&lt; _Tp, _Alloc &gt; &amp;__lhs, const vector&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&gt;= (const deque&lt; _Tp, _Alloc &gt; &amp;__lhs, const deque&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&gt;= (const forward_list&lt; _Tp, _Alloc &gt; &amp;__lx, const forward_list&lt; _Tp, _Alloc &gt; &amp;__ly)
Based on operator&lt;. template&lt;typename _Tp, typename _Alloc&gt; bool operator&gt;= (const list&lt; _Tp, _Alloc &gt; &amp;__lhs, const list&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator&gt;= (const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; bool operator&gt;= (const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, const multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator&gt;= (const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; bool operator&gt;= (const set&lt; _Key, _Compare, _Allocator &gt; &amp;__lhs, const set&lt; _Key, _Compare, _Allocator &gt; &amp;__rhs)
template&lt;typename _Tp, typename _Alloc&gt; bool operator&gt;= (const vector&lt; _Tp, _Alloc &gt; &amp;__lhs, const vector&lt; _Tp, _Alloc &gt; &amp;__rhs)
template&lt;typename _CharT, typename _Traits, size_t _Nb&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, bitset&lt; _Nb &gt; &amp;__x)
template&lt;size_t _Nb&gt; bitset&lt; _Nb &gt; operator^ (const bitset&lt; _Nb &gt; &amp;__x, const bitset&lt; _Nb &gt; &amp;__y) noexcept
template&lt;size_t _Nb&gt; bitset&lt; _Nb &gt; operator| (const bitset&lt; _Nb &gt; &amp;__x, const bitset&lt; _Nb &gt; &amp;__y) noexcept
template&lt;typename _Tp, typename _Alloc&gt; void swap (deque&lt; _Tp, _Alloc &gt; &amp;__lhs, deque&lt; _Tp, _Alloc &gt; &amp;__rhs) noexcept(/*conditional */)
template&lt;typename _Tp, typename _Alloc&gt; void swap (forward_list&lt; _Tp, _Alloc &gt; &amp;__lx, forward_list&lt; _Tp, _Alloc &gt; &amp;__ly) noexcept(noexcept(__lx.swap(__ly)))
See std::forward_list::swap(). template&lt;typename _Tp, typename _Alloc&gt; void swap (list&lt; _Tp, _Alloc &gt; &amp;__lhs, list&lt; _Tp, _Alloc &gt; &amp;__rhs) noexcept(/*conditional */)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; void swap (map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, map&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs) noexcept(/*conditional */)
template&lt;typename _Key, typename _Tp, typename _Compare, typename _Allocator&gt; void swap (multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__lhs, multimap&lt; _Key, _Tp, _Compare, _Allocator &gt; &amp;__rhs) noexcept(/*conditional */)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; void swap (multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__x, multiset&lt; _Key, _Compare, _Allocator &gt; &amp;__y) noexcept(/*conditional */)
template&lt;typename _Key, typename _Compare, typename _Allocator&gt; void swap (set&lt; _Key, _Compare, _Allocator &gt; &amp;__x, set&lt; _Key, _Compare, _Allocator &gt; &amp;__y) noexcept(/*conditional */)
template&lt;typename _Key, typename _Tp, typename _Hash, typename _Pred, typename _Alloc&gt; void swap (unordered_map&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__x, unordered_map&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__y) noexcept(noexcept(__x.swap(__y)))
template&lt;typename _Key, typename _Tp, typename _Hash, typename _Pred, typename _Alloc&gt; void swap (unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__x, unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;__y) noexcept(noexcept(__x.swap(__y)))
template&lt;typename _Value, typename _Hash, typename _Pred, typename _Alloc&gt; void swap (unordered_multiset&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__x, unordered_multiset&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__y) noexcept(noexcept(__x.swap(__y)))
template&lt;typename _Value, typename _Hash, typename _Pred, typename _Alloc&gt; void swap (unordered_set&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__x, unordered_set&lt; _Value, _Hash, _Pred, _Alloc &gt; &amp;__y) noexcept(noexcept(__x.swap(__y)))
template&lt;typename _Tp, typename _Alloc&gt; void swap (vector&lt; _Tp, _Alloc &gt; &amp;__lhs, vector&lt; _Tp, _Alloc &gt; &amp;__rhs) noexcept(/*conditional */)</code></pre><h2>Detailed Description</h2>
<p>GNU debug code, replaces standard behavior with debug behavior.</p>
<p>Macros and namespaces used by the implementation outside of debug wrappers to verify certain properties. The __glibcxx_requires_xxx macros are merely wrappers around the __glibcxx_check_xxx wrappers when we are compiling with debug mode, but disappear when we are in release mode so that there is no checking performed in, e.g., the standard library algorithms.</p> <h2>Function Documentation</h2> <h3>template&lt;typename _Tp, typename _Alloc&gt; bool std::__debug::operator&lt;= (const forward_list&lt; _Tp, _Alloc &gt; &amp; __lx, const forward_list&lt; _Tp, _Alloc &gt; &amp; __ly) [inline]</h3>
<p>Based on operator&lt;.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; bool std::__debug::operator&gt; (const forward_list&lt; _Tp, _Alloc &gt; &amp; __lx, const forward_list&lt; _Tp, _Alloc &gt; &amp; __ly) [inline]</h3>
<p>Based on operator&lt;.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; bool std::__debug::operator&gt;= (const forward_list&lt; _Tp, _Alloc &gt; &amp; __lx, const forward_list&lt; _Tp, _Alloc &gt; &amp; __ly) [inline]</h3>
<p>Based on operator&lt;.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void std::__debug::swap (forward_list&lt; _Tp, _Alloc &gt; &amp; __lx, forward_list&lt; _Tp, _Alloc &gt; &amp; __ly) [inline], [noexcept]</h3>
<p>See std::forward_list::swap().</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
