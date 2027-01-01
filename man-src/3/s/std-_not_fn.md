---
title: "std::_Not_fn(3)"
name: "std-_not_fn"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_not_fn/"
description: "std::_Not_fn< _Fn > – Generalized negator."
---

<p>std::_Not_fn&lt; _Fn &gt; – Generalized negator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;functional&gt;</code></pre><h3>Public Member Functions</h3><pre><code>template&lt;typename _Fn2&gt; constexpr _Not_fn (_Fn2 &amp;&amp;__fn, int)
_Not_fn (_Not_fn &amp;&amp;__fn)=default
_Not_fn (const _Not_fn &amp;__fn)=default
template&lt;typename... _Args&gt; constexpr decltype(_S_not&lt; __inv_res_t&lt; _Fn &amp;&amp;, _Args... &gt; &gt;()) operator() (_Args &amp;&amp;... __args) &amp;&amp;noexcept(__is_nothrow_invocable&lt; _Fn &amp;&amp;, _Args... &gt;::value &amp;&amp;noexcept(_S_not&lt; __inv_res_t&lt; _Fn &amp;&amp;, _Args... &gt; &gt;()))
template&lt;typename... _Args&gt; constexpr decltype(_S_not&lt; __inv_res_t&lt; _Fn &amp;, _Args... &gt; &gt;()) operator() (_Args &amp;&amp;... __args) &amp;noexcept(__is_nothrow_invocable&lt; _Fn &amp;, _Args... &gt;::value &amp;&amp;noexcept(_S_not&lt; __inv_res_t&lt; _Fn &amp;, _Args... &gt; &gt;()))
template&lt;typename... _Args&gt; constexpr decltype(_S_not&lt; __inv_res_t&lt; _Fn const &amp;&amp;, _Args... &gt; &gt;()) operator() (_Args &amp;&amp;... __args) const &amp;&amp;noexcept(__is_nothrow_invocable&lt; _Fn const &amp;&amp;, _Args... &gt;::value &amp;&amp;noexcept(_S_not&lt; __inv_res_t&lt; _Fn const &amp;&amp;, _Args... &gt; &gt;()))
template&lt;typename... _Args&gt; constexpr decltype(_S_not&lt; __inv_res_t&lt; _Fn const &amp;, _Args... &gt; &gt;()) operator() (_Args &amp;&amp;... __args) const &amp;noexcept(__is_nothrow_invocable&lt; _Fn const &amp;, _Args... &gt;::value &amp;&amp;noexcept(_S_not&lt; __inv_res_t&lt; _Fn const &amp;, _Args... &gt; &gt;()))</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Fn&gt;</h3>
<p>class std::_Not_fn&lt; _Fn &gt;&quot;Generalized negator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
