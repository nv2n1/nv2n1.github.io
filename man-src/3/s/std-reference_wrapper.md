---
title: "std::reference_wrapper(3)"
name: "std-reference_wrapper"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-reference_wrapper/"
description: "std::reference_wrapper< _Tp > – Primary class template for reference_wrapper."
---

<p>std::reference_wrapper&lt; _Tp &gt; – Primary class template for reference_wrapper.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;refwrap.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Tp type</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _Up, typename = __not_same&lt;_Up&gt;, typename = decltype(reference_wrapper::_S_fun(std::declval&lt;_Up&gt;()))&gt; constexpr reference_wrapper (_Up &amp;&amp;__uref) noexcept(noexcept(reference_wrapper::_S_fun(std::declval&lt; _Up &gt;()))) reference_wrapper (const reference_wrapper &amp;)=default constexpr _Tp &amp; get () const noexcept constexpr operator _Tp &amp; () const noexcept template&lt;typename... _Args&gt; constexpr result_of&lt; _Tp &amp;(_Args &amp;&amp;...)&gt;::type operator() (_Args &amp;&amp;... __args) const reference_wrapper &amp; operator= (const reference_wrapper &amp;)=default</p><h3>Related Symbols</h3><pre><code>(Note that these are not member symbols.)</code></pre><p>template&lt;typename _Tp&gt; constexpr reference_wrapper&lt; _Tp &gt; ref (_Tp &amp;__t) noexcept Denotes a reference should be taken to a variable. template&lt;typename _Tp&gt; constexpr reference_wrapper&lt; const _Tp &gt; cref (const _Tp &amp;__t) noexcept Denotes a const reference should be taken to a variable. template&lt;typename _Tp&gt; constexpr reference_wrapper&lt; _Tp &gt; ref (reference_wrapper&lt; _Tp &gt; __t) noexcept std::ref overload to prevent wrapping a reference_wrapper template&lt;typename _Tp&gt; constexpr reference_wrapper&lt; const _Tp &gt; cref (reference_wrapper&lt; _Tp &gt; __t) noexcept std::cref overload to prevent wrapping a reference_wrapper</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class std::reference_wrapper&lt; _Tp &gt;&quot;Primary class template for reference_wrapper.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _Tp&gt; reference_wrapper&lt; const _Tp &gt; cref (const _Tp &amp; __t) [related]</h3>
<p>Denotes a const reference should be taken to a variable.</p> <h3>template&lt;typename _Tp&gt; reference_wrapper&lt; const _Tp &gt; cref (reference_wrapper&lt; _Tp &gt; __t) [related]</h3>
<p>std::cref overload to prevent wrapping a reference_wrapper</p> <h3>template&lt;typename _Tp&gt; reference_wrapper&lt; _Tp &gt; ref (_Tp &amp; __t) [related]</h3>
<p>Denotes a reference should be taken to a variable.</p> <h3>template&lt;typename _Tp&gt; reference_wrapper&lt; _Tp &gt; ref (reference_wrapper&lt; _Tp &gt; __t) [related]</h3>
<p>std::ref overload to prevent wrapping a reference_wrapper</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
