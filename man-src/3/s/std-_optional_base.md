---
title: "std::_Optional_base(3)"
name: "std-_optional_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_optional_base/"
description: "std::_Optional_base< _Tp, bool, bool > – Class template that provides copy/move constructors of optional."
---

<p>std::_Optional_base&lt; _Tp, bool, bool &gt; – Class template that provides copy/move constructors of optional.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;optional&gt;</code></pre><p>Inherited by std::experimental::fundamentals_v1::optional&lt; _Tp &gt; [private], and std::optional&lt; _Tp &gt; [private].</p><h3>Public Member Functions</h3><p>constexpr _Optional_base (_Optional_base &amp;&amp;__other) noexcept(is_nothrow_move_constructible_v&lt; _Tp &gt;) constexpr _Optional_base (const _Optional_base &amp;__other) template&lt;typename... _Args, enable_if_t&lt; is_constructible_v&lt; _Tp, _Args... &gt;, bool &gt; = false&gt; constexpr _Optional_base (in_place_t, _Args &amp;&amp;... __args) template&lt;typename _Up, typename... _Args, enable_if_t&lt; is_constructible_v&lt; _Tp, initializer_list&lt; _Up &gt; &amp;, _Args... &gt;, bool &gt; = false&gt; constexpr _Optional_base (in_place_t, initializer_list&lt; _Up &gt; __il, _Args &amp;&amp;... __args) _Optional_base &amp; operator= (_Optional_base &amp;&amp;)=default _Optional_base &amp; operator= (const _Optional_base &amp;)=default</p><h3>Public Attributes</h3><p>_Optional_payload&lt; _Tp &gt; _M_payload</p><h3>Protected Types</h3><p>using _Stored_type</p><h3>Protected Member Functions</h3><p>template&lt;typename... _Args&gt; constexpr void _M_construct (_Args &amp;&amp;... __args) noexcept(is_nothrow_constructible_v&lt; _Stored_type, _Args... &gt;) constexpr void _M_destruct () noexcept constexpr const _Tp &amp; _M_get () const noexcept constexpr _Tp &amp; _M_get () noexcept constexpr bool _M_is_engaged () const noexcept constexpr void _M_reset () noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, bool = is_trivially_copy_constructible_v&lt;_Tp&gt;, bool = is_trivially_move_constructible_v&lt;_Tp&gt;&gt;</h3>
<p>struct std::_Optional_base&lt; _Tp, bool, bool &gt;&quot;Class template that provides copy/move constructors of optional.</p>
<p>Such a separate base class template is necessary in order to conditionally make copy/move constructors trivial.</p>

<p>When the contained value is trivially copy/move constructible, the copy/move constructors of _Optional_base will invoke the trivial copy/move constructor of _Optional_payload. Otherwise, they will invoke _Optional_payload(bool, const _Optional_payload&amp;) or _Optional_payload(bool, _Optional_payload&amp;&amp;) to initialize the contained value, if copying/moving an engaged optional.</p>

<p>Whether the other special members are trivial is determined by the _Optional_payload&lt;_Tp&gt; specialization used for the _M_payload member.</p>

<p><b>See also</b></p>
<p>optional, _Enable_special_members</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
