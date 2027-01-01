---
title: "__gnu_parallel::_IteratorPair(3)"
name: "__gnu_parallel-_iteratorpair"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_iteratorpair/"
description: "__gnu_parallel::_IteratorPair< _Iterator1, _Iterator2, _IteratorCategory > – A pair of iterators. The usual iterator operations are applied to both child iterators."
---

<p>__gnu_parallel::_IteratorPair&lt; _Iterator1, _Iterator2, _IteratorCategory &gt; – A pair of iterators. The usual iterator operations are applied to both child iterators.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iterator.h&gt;</code></pre><p>Inherits std::pair&lt; _Iterator1, _Iterator2 &gt;.</p><h3>Public Types</h3><pre><code>typedef std::iterator_traits&lt; _Iterator1 &gt; _TraitsType
typedef _TraitsType::difference_type difference_type
typedef _Iterator1 first_type
The type of the first member. typedef _IteratorCategory iterator_category
typedef _IteratorPair * pointer
typedef _IteratorPair &amp; reference
typedef _Iterator2 second_type
The type of the second member. typedef void value_type</code></pre><h3>Public Member Functions</h3><p>_IteratorPair (const _Iterator1 &amp;__first, const _Iterator2 &amp;__second) operator _Iterator2 () const _IteratorPair operator+ (difference_type __delta) const _IteratorPair &amp; operator++ () const _IteratorPair operator++ (int) difference_type operator- (const _IteratorPair &amp;__other) const _IteratorPair &amp; operator-- () const _IteratorPair operator-- (int) _IteratorPair &amp; operator= (const _IteratorPair &amp;__other) constexpr void swap (pair &amp;__p) noexcept(__and_&lt; __is_nothrow_swappable&lt; _Iterator1 &gt;, __is_nothrow_swappable&lt; _Iterator2 &gt; &gt;::value) Swap the first members and then the second members. constexpr void swap (pair &amp;__p) noexcept(__and_&lt; __is_nothrow_swappable&lt; _Iterator1 &gt;, __is_nothrow_swappable&lt; _Iterator2 &gt; &gt;::value) Swap the first members and then the second members.</p><h3>Public Attributes</h3><p>_Iterator1 first The first member. _Iterator1 first The first member. _Iterator2 second The second member. _Iterator2 second The second member.</p><h3>Related Symbols</h3><pre><code>(Note that these are not member symbols.)</code></pre><p>constexpr enable_if&lt; __and_&lt; __is_swappable&lt; _Iterator1 &gt;, __is_swappable&lt; _Iterator2 &gt; &gt;::value &gt;::type swap (pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) noexcept(noexcept(__x.swap(__y))) constexpr enable_if&lt; __and_&lt; __is_swappable&lt; _Iterator1 &gt;, __is_swappable&lt; _Iterator2 &gt; &gt;::value &gt;::type swap (pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) noexcept(noexcept(__x.swap(__y))) constexpr bool operator== (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) Two pairs of the same type are equal iff their members are equal. constexpr bool operator== (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) Two pairs of the same type are equal iff their members are equal. constexpr bool operator&lt; (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) constexpr bool operator&lt; (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) constexpr bool operator!= (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) Uses operator== to find the result. constexpr bool operator!= (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) Uses operator== to find the result. constexpr bool operator&gt; (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) Uses operator&lt; to find the result. constexpr bool operator&gt; (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) Uses operator&lt; to find the result. constexpr bool operator&lt;= (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) Uses operator&lt; to find the result. constexpr bool operator&lt;= (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) Uses operator&lt; to find the result. constexpr bool operator&gt;= (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) Uses operator&lt; to find the result. constexpr bool operator&gt;= (const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__x, const pair&lt; _Iterator1, _Iterator2 &gt; &amp;__y) Uses operator&lt; to find the result.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Iterator1, typename _Iterator2, typename _IteratorCategory&gt;</h3>
<p>class __gnu_parallel::_IteratorPair&lt; _Iterator1, _Iterator2, _IteratorCategory &gt;&quot;A pair of iterators. The usual iterator operations are applied to both child iterators.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _Iterator1 <b>std::pair</b>&lt; _Iterator1, _Iterator2 &gt;::first_type [inherited]</h3>
<p>The type of the first member.</p> <h3>typedef _Iterator2 <b>std::pair</b>&lt; _Iterator1, _Iterator2 &gt;::second_type [inherited]</h3>
<p>The type of the second member.</p> <h2>Member Function Documentation</h2> <h3>void <b>std::pair</b>&lt; _Iterator1, _Iterator2 &gt;::swap (<b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __p) [inline], [constexpr], [noexcept], [inherited]</h3>
<p>Swap the first members and then the second members.</p> <h3>void <b>std::pair</b>&lt; _Iterator1, _Iterator2 &gt;::swap (<b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __p) [inline], [constexpr], [noexcept], [inherited]</h3>
<p>Swap the first members and then the second members.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>bool operator!= (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Uses operator== to find the result.</p> <h3>bool operator!= (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Uses operator== to find the result.</p> <h3>bool operator&lt; (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Defines a lexicographical order for pairs.</p>

<p>For two pairs of the same type, P is ordered before Q if P.first is less than Q.first, or if P.first and Q.first are equivalent (neither is less than the other) and P.second is less than Q.second.</p> <h3>bool operator&lt; (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Defines a lexicographical order for pairs.</p>

<p>For two pairs of the same type, P is ordered before Q if P.first is less than Q.first, or if P.first and Q.first are equivalent (neither is less than the other) and P.second is less than Q.second.</p> <h3>bool operator&lt;= (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Uses operator&lt; to find the result.</p> <h3>bool operator&lt;= (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Uses operator&lt; to find the result.</p> <h3>bool operator== (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Two pairs of the same type are equal iff their members are equal.</p> <h3>bool operator== (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Two pairs of the same type are equal iff their members are equal.</p> <h3>bool operator&gt; (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Uses operator&lt; to find the result.</p> <h3>bool operator&gt; (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Uses operator&lt; to find the result.</p> <h3>bool operator&gt;= (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Uses operator&lt; to find the result.</p> <h3>bool operator&gt;= (const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, const <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Uses operator&lt; to find the result.</p> <h3>enable_if&lt; __and_&lt; __is_swappable&lt; _Iterator1 &gt;, __is_swappable&lt; _Iterator2 &gt; &gt;::value &gt;::type swap (<b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Swap overload for pairs. Calls std::pair::swap().</p>

<p><b>Note</b></p>
<p>This std::swap overload is not declared in C++03 mode, which has performance implications, e.g. see https://gcc.gnu.org/PR38466</p> <h3>enable_if&lt; __and_&lt; __is_swappable&lt; _Iterator1 &gt;, __is_swappable&lt; _Iterator2 &gt; &gt;::value &gt;::type swap (<b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __x, <b>pair</b>&lt; _Iterator1, _Iterator2 &gt; &amp; __y) [related]</h3>
<p>Swap overload for pairs. Calls std::pair::swap().</p>

<p><b>Note</b></p>
<p>This std::swap overload is not declared in C++03 mode, which has performance implications, e.g. see https://gcc.gnu.org/PR38466</p> <h2>Member Data Documentation</h2> <h3>_Iterator1 <b>std::pair</b>&lt; _Iterator1, _Iterator2 &gt;::first [inherited]</h3>
<p>The first member.</p> <h3>_Iterator1 <b>std::pair</b>&lt; _Iterator1, _Iterator2 &gt;::first [inherited]</h3>
<p>The first member.</p> <h3>_Iterator2 <b>std::pair</b>&lt; _Iterator1, _Iterator2 &gt;::second [inherited]</h3>
<p>The second member.</p> <h3>_Iterator2 <b>std::pair</b>&lt; _Iterator1, _Iterator2 &gt;::second [inherited]</h3>
<p>The second member.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
