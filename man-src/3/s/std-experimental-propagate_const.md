---
title: "std::experimental::propagate_const(3)"
name: "std-experimental-propagate_const"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-experimental-propagate_const/"
description: "std::experimental::propagate_const< _Tp > – Const-propagating wrapper."
---

<p>std::experimental::propagate_const&lt; _Tp &gt; – Const-propagating wrapper.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;propagate_const&gt;</code></pre><h3>Public Types</h3><pre><code>typedef remove_reference_t&lt; decltype(*std::declval&lt; _Tp &amp; &gt;())&gt; element_type</code></pre><h3>Public Member Functions</h3><pre><code>template&lt;typename _Up, typename enable_if&lt; __and_&lt; is_constructible&lt; _Tp, _Up &amp;&amp; &gt;, __not_&lt; is_convertible&lt; _Up &amp;&amp;, _Tp &gt; &gt;, __not_&lt; __is_propagate_const&lt; typename decay&lt; _Up &gt;::type &gt; &gt; &gt;::value, bool &gt;::type = false&gt; constexpr propagate_const (_Up &amp;&amp;__u)
template&lt;typename _Up, typename enable_if&lt; __and_&lt; is_constructible&lt; _Tp, _Up &amp;&amp; &gt;, is_convertible&lt; _Up &amp;&amp;, _Tp &gt;, __not_&lt; __is_propagate_const&lt; typename decay&lt; _Up &gt;::type &gt; &gt; &gt;::value, bool &gt;::type = true&gt; constexpr propagate_const (_Up &amp;&amp;__u)
propagate_const (const propagate_const &amp;__p)=delete
constexpr propagate_const (propagate_const &amp;&amp;__p)=default
template&lt;typename _Up, typename enable_if&lt; __and_&lt; is_constructible&lt; _Tp, _Up &amp;&amp; &gt;, __not_&lt; is_convertible&lt; _Up &amp;&amp;, _Tp &gt; &gt; &gt;::value, bool &gt;::type = false&gt; constexpr propagate_const (propagate_const&lt; _Up &gt; &amp;&amp;__pu)
template&lt;typename _Up, typename enable_if&lt; __and_&lt; is_constructible&lt; _Tp, _Up &amp;&amp; &gt;, is_convertible&lt; _Up &amp;&amp;, _Tp &gt; &gt;::value, bool &gt;::type = true&gt; constexpr propagate_const (propagate_const&lt; _Up &gt; &amp;&amp;__pu)
constexpr element_type * get ()
constexpr const element_type * get () const
constexpr operator bool () const
template&lt;typename _Up = _Tp, typename enable_if&lt; __or_&lt; is_pointer&lt; _Up &gt;, is_convertible&lt; _Up, const element_type * &gt; &gt;::value, bool &gt;::type = true&gt; constexpr operator const element_type * () const
template&lt;typename _Up = _Tp, typename enable_if&lt; __or_&lt; is_pointer&lt; _Up &gt;, is_convertible&lt; _Up, const element_type * &gt; &gt;::value, bool &gt;::type = true&gt; constexpr operator element_type * ()
constexpr element_type &amp; operator* ()
constexpr const element_type &amp; operator* () const
constexpr element_type * operator-&gt; ()
constexpr const element_type * operator-&gt; () const
template&lt;typename _Up, typename = typename enable_if&lt;__and_&lt;is_convertible&lt;_Up&amp;&amp;, _Tp&gt;, __not_&lt;__is_propagate_const&lt; typename decay&lt;_Up&gt;::type&gt;&gt; &gt;::value&gt;::type&gt; constexpr propagate_const &amp; operator= (_Up &amp;&amp;__u)
propagate_const &amp; operator= (const propagate_const &amp;__p)=delete
constexpr propagate_const &amp; operator= (propagate_const &amp;&amp;__p)=default
template&lt;typename _Up, typename = typename enable_if&lt;is_convertible&lt;_Up&amp;&amp;, _Tp&gt;::value&gt;::type&gt; constexpr propagate_const &amp; operator= (propagate_const&lt; _Up &gt; &amp;&amp;__pu)
constexpr void swap (propagate_const &amp;__pt) noexcept(__is_nothrow_swappable&lt; _Tp &gt;::value)</code></pre><h3>Friends</h3><p>template&lt;typename _Up&gt; constexpr const _Up &amp; get_underlying (const propagate_const&lt; _Up &gt; &amp;__pt) noexcept template&lt;typename _Up&gt; constexpr _Up &amp; get_underlying (propagate_const&lt; _Up &gt; &amp;__pt) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class std::experimental::propagate_const&lt; _Tp &gt;&quot;Const-propagating wrapper.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
