---
title: "std::tuple(3)"
name: "std-tuple"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-tuple/"
description: "std::tuple< _Elements > – Primary class template, tuple."
---

<p>std::tuple&lt; _Elements &gt; – Primary class template, tuple.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tuple&gt;</code></pre><p>Inherits std::_Tuple_impl&lt; 0, _Elements... &gt;.</p><h3>Public Member Functions</h3><pre><code>template&lt;typename... _UElements, bool _Valid = __valid_args&lt;_UElements...&gt;(), _ExplicitCtor&lt; _Valid, _UElements... &gt; = false&gt; constexpr tuple (_UElements &amp;&amp;... __elements) noexcept(__nothrow_constructible&lt; _UElements... &gt;())
template&lt;typename... _UElements, bool _Valid = __valid_args&lt;_UElements...&gt;(), _ImplicitCtor&lt; _Valid, _UElements... &gt; = true&gt; constexpr tuple (_UElements &amp;&amp;... __elements) noexcept(__nothrow_constructible&lt; _UElements... &gt;())
template&lt;typename _Alloc, _ExplicitDefaultCtor&lt; is_object&lt; _Alloc &gt;::value &gt; = false&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a)
template&lt;typename _Alloc, _ImplicitDefaultCtor&lt; is_object&lt; _Alloc &gt;::value &gt; = true&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a)
template&lt;typename _Alloc, typename... _UElements, bool _Valid = __valid_args&lt;_UElements...&gt;(), _ExplicitCtor&lt; _Valid, _UElements... &gt; = false&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a, _UElements &amp;&amp;... __elements)
template&lt;typename _Alloc, typename... _UElements, bool _Valid = __valid_args&lt;_UElements...&gt;(), _ImplicitCtor&lt; _Valid, _UElements... &gt; = true&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a, _UElements &amp;&amp;... __elements)
template&lt;typename _Alloc, bool _NotEmpty = (sizeof...(_Elements) &gt;= 1), _ExplicitCtor&lt; _NotEmpty, const _Elements &amp;... &gt; = false&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a, const _Elements &amp;... __elements)
template&lt;typename _Alloc, bool _NotEmpty = (sizeof...(_Elements) &gt;= 1), _ImplicitCtor&lt; _NotEmpty, const _Elements &amp;... &gt; = true&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a, const _Elements &amp;... __elements)
template&lt;typename _Alloc&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a, const tuple &amp;__in)
template&lt;typename _Alloc, typename... _UElements, bool _Valid = (sizeof...(_Elements) == sizeof...(_UElements)) &amp;&amp; !__use_other_ctor&lt;const tuple&lt;_UElements...&gt;&amp;&gt;(), _ExplicitCtor&lt; _Valid, const _UElements &amp;... &gt; = false&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a, const tuple&lt; _UElements... &gt; &amp;__in)
template&lt;typename _Alloc, typename... _UElements, bool _Valid = (sizeof...(_Elements) == sizeof...(_UElements)) &amp;&amp; !__use_other_ctor&lt;const tuple&lt;_UElements...&gt;&amp;&gt;(), _ImplicitCtor&lt; _Valid, const _UElements &amp;... &gt; = true&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a, const tuple&lt; _UElements... &gt; &amp;__in)
template&lt;typename _Alloc&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a, tuple &amp;&amp;__in)
template&lt;typename _Alloc, typename... _UElements, bool _Valid = (sizeof...(_Elements) == sizeof...(_UElements)) &amp;&amp; !__use_other_ctor&lt;tuple&lt;_UElements...&gt;&amp;&amp;&gt;(), _ExplicitCtor&lt; _Valid, _UElements... &gt; = false&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a, tuple&lt; _UElements... &gt; &amp;&amp;__in)
template&lt;typename _Alloc, typename... _UElements, bool _Valid = (sizeof...(_Elements) == sizeof...(_UElements)) &amp;&amp; !__use_other_ctor&lt;tuple&lt;_UElements...&gt;&amp;&amp;&gt;(), _ImplicitCtor&lt; _Valid, _UElements... &gt; = true&gt; constexpr tuple (allocator_arg_t __tag, const _Alloc &amp;__a, tuple&lt; _UElements... &gt; &amp;&amp;__in)
template&lt;bool _NotEmpty = (sizeof...(_Elements) &gt;= 1), _ExplicitCtor&lt; _NotEmpty, const _Elements &amp;... &gt; = false&gt; constexpr tuple (const _Elements &amp;... __elements) noexcept(__nothrow_constructible&lt; const _Elements &amp;... &gt;())
template&lt;bool _NotEmpty = (sizeof...(_Elements) &gt;= 1), _ImplicitCtor&lt; _NotEmpty, const _Elements &amp;... &gt; = true&gt; constexpr tuple (const _Elements &amp;... __elements) noexcept(__nothrow_constructible&lt; const _Elements &amp;... &gt;())
constexpr tuple (const tuple &amp;)=default
template&lt;typename... _UElements, bool _Valid = (sizeof...(_Elements) == sizeof...(_UElements)) &amp;&amp; !__use_other_ctor&lt;const tuple&lt;_UElements...&gt;&amp;&gt;(), _ExplicitCtor&lt; _Valid, const _UElements &amp;... &gt; = false&gt; constexpr tuple (const tuple&lt; _UElements... &gt; &amp;__in) noexcept(__nothrow_constructible&lt; const _UElements &amp;... &gt;())
template&lt;typename... _UElements, bool _Valid = (sizeof...(_Elements) == sizeof...(_UElements)) &amp;&amp; !__use_other_ctor&lt;const tuple&lt;_UElements...&gt;&amp;&gt;(), _ImplicitCtor&lt; _Valid, const _UElements &amp;... &gt; = true&gt; constexpr tuple (const tuple&lt; _UElements... &gt; &amp;__in) noexcept(__nothrow_constructible&lt; const _UElements &amp;... &gt;())
constexpr tuple (tuple &amp;&amp;)=default
template&lt;typename... _UElements, bool _Valid = (sizeof...(_Elements) == sizeof...(_UElements)) &amp;&amp; !__use_other_ctor&lt;tuple&lt;_UElements...&gt;&amp;&amp;&gt;(), _ExplicitCtor&lt; _Valid, _UElements... &gt; = false&gt; constexpr tuple (tuple&lt; _UElements... &gt; &amp;&amp;__in) noexcept(__nothrow_constructible&lt; _UElements... &gt;())
template&lt;typename... _UElements, bool _Valid = (sizeof...(_Elements) == sizeof...(_UElements)) &amp;&amp; !__use_other_ctor&lt;tuple&lt;_UElements...&gt;&amp;&amp;&gt;(), _ImplicitCtor&lt; _Valid, _UElements... &gt; = true&gt; constexpr tuple (tuple&lt; _UElements... &gt; &amp;&amp;__in) noexcept(__nothrow_constructible&lt; _UElements... &gt;())
template&lt;typename... _UElements&gt; constexpr __enable_if_t&lt; __assignable&lt; const _UElements &amp;... &gt;(), tuple &amp; &gt; operator= (const tuple&lt; _UElements... &gt; &amp;__in) noexcept(__nothrow_assignable&lt; const _UElements &amp;... &gt;())
template&lt;typename... _UElements&gt; constexpr __enable_if_t&lt; __assignable&lt; _UElements... &gt;(), tuple &amp; &gt; operator= (tuple&lt; _UElements... &gt; &amp;&amp;__in) noexcept(__nothrow_assignable&lt; _UElements... &gt;())
constexpr tuple &amp; operator= (typename conditional&lt; __assignable&lt; _Elements... &gt;(), tuple &amp;&amp;, __nonesuch &amp;&amp; &gt;::type __in) noexcept(__nothrow_assignable&lt; _Elements... &gt;())
constexpr tuple &amp; operator= (typename conditional&lt; __assignable&lt; const _Elements &amp;... &gt;(), const tuple &amp;, const __nonesuch &amp; &gt;::type __in) noexcept(__nothrow_assignable&lt; const _Elements &amp;... &gt;())
constexpr void swap (tuple &amp;__in) noexcept(__and_&lt; __is_nothrow_swappable&lt; _Elements &gt;... &gt;::value)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename... _Elements&gt;</h3>
<p>class std::tuple&lt; _Elements &gt;&quot;Primary class template, tuple.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
