---
title: "std::any(3)"
name: "std-any"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-any/"
description: "std::any – A type-safe container of any type."
---

<p>std::any – A type-safe container of any type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;any&gt;</code></pre><h3>Public Member Functions</h3><p>constexpr any () noexcept Default constructor, creates an empty object. template&lt;typename _Tp, typename _VTp = _Decay_if_not_any&lt;_Tp&gt;, typename _Mgr = _Manager&lt;_VTp&gt;, enable_if_t&lt; is_copy_constructible_v&lt; _VTp &gt; &amp;&amp;!__is_in_place_type_v&lt; _VTp &gt;, bool &gt; = true&gt; any (_Tp &amp;&amp;__value) Construct with a copy of __value as the contained object. any (any &amp;&amp;__other) noexcept Move constructor, transfer the state from __other. any (const any &amp;__other) Copy constructor, copies the state of __other. template&lt;typename _Tp, typename... _Args, typename _VTp = decay_t&lt;_Tp&gt;, typename _Mgr = _Manager&lt;_VTp&gt;, __any_constructible_t&lt; _VTp, _Args &amp;&amp;... &gt; = false&gt; any (in_place_type_t&lt; _Tp &gt;, _Args &amp;&amp;... __args) Construct with an object created from __args as the contained object. template&lt;typename _Tp, typename _Up, typename... _Args, typename _VTp = decay_t&lt;_Tp&gt;, typename _Mgr = _Manager&lt;_VTp&gt;, __any_constructible_t&lt; _VTp, initializer_list&lt; _Up &gt; &amp;, _Args &amp;&amp;... &gt; = false&gt; any (in_place_type_t&lt; _Tp &gt;, initializer_list&lt; _Up &gt; __il, _Args &amp;&amp;... __args) Construct with an object created from __il and __args as the contained object. ~any () Destructor, calls reset(). template&lt;typename _Tp, typename... _Args&gt; __emplace_t&lt; decay_t&lt; _Tp &gt;, _Args... &gt; emplace (_Args &amp;&amp;... __args) Emplace with an object created from __args as the contained object. template&lt;typename _Tp, typename _Up, typename... _Args&gt; __emplace_t&lt; decay_t&lt; _Tp &gt;, initializer_list&lt; _Up &gt; &amp;, _Args &amp;&amp;... &gt; emplace (initializer_list&lt; _Up &gt; __il, _Args &amp;&amp;... __args) Emplace with an object created from __il and __args as the contained object. bool has_value () const noexcept Reports whether there is a contained object or not. template&lt;typename _Tp&gt; enable_if_t&lt; is_copy_constructible&lt; _Decay_if_not_any&lt; _Tp &gt; &gt;::value, any &amp; &gt; operator= (_Tp &amp;&amp;__rhs) Store a copy of __rhs as the contained object. any &amp; operator= (any &amp;&amp;__rhs) noexcept Move assignment operator. any &amp; operator= (const any &amp;__rhs) Copy the state of another object. void reset () noexcept If not empty, destroy the contained object. void swap (any &amp;__rhs) noexcept Exchange state with another object. const type_info &amp; type () const noexcept The typeid of the contained object, or typeid(void) if empty.</p><h2>Detailed Description</h2>
<p>A type-safe container of any type.</p>
<p>An any object's state is either empty or it stores a contained object of CopyConstructible type.</p>

<p><b>Since</b></p>
<p>C++17</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::any::any () [inline], [constexpr], [noexcept]</h3>
<p>Default constructor, creates an empty object.</p>
<p>Referenced by <b>any()</b>, <b>operator=()</b>, <b>operator=()</b>, and <b>operator=()</b>.</p> <h3>std::any::any (const any &amp; __other) [inline]</h3>
<p>Copy constructor, copies the state of __other.</p> <h3>std::any::any (any &amp;&amp; __other) [inline], [noexcept]</h3>
<p>Move constructor, transfer the state from __other.</p>
<p><b>Postcondition</b></p>
<p>!__other.has_value() (this postcondition is a GNU extension)</p>
<p>References <b>any()</b>, and <b>has_value()</b>.</p> <h3>template&lt;typename _Tp, typename _VTp = _Decay_if_not_any&lt;_Tp&gt;, typename _Mgr = _Manager&lt;_VTp&gt;, <b>enable_if_t</b>&lt; is_copy_constructible_v&lt; _VTp &gt; &amp;&amp;!__is_in_place_type_v&lt; _VTp &gt;, bool &gt; = true&gt; std::any::any (_Tp &amp;&amp; __value) [inline]</h3>
<p>Construct with a copy of __value as the contained object.</p>
<p>References <b>std::forward()</b>.</p> <h3>template&lt;typename _Tp, typename... _Args, typename _VTp = decay_t&lt;_Tp&gt;, typename _Mgr = _Manager&lt;_VTp&gt;, __any_constructible_t&lt; _VTp, _Args &amp;&amp;... &gt; = false&gt; std::any::any (in_place_type_t&lt; _Tp &gt; , _Args &amp;&amp;... __args) [inline], [explicit]</h3>
<p>Construct with an object created from __args as the contained object.</p>
<p>References <b>std::forward()</b>.</p> <h3>template&lt;typename _Tp, typename _Up, typename... _Args, typename _VTp = decay_t&lt;_Tp&gt;, typename _Mgr = _Manager&lt;_VTp&gt;, __any_constructible_t&lt; _VTp, <b>initializer_list</b>&lt; _Up &gt; &amp;, _Args &amp;&amp;... &gt; = false&gt; std::any::any (in_place_type_t&lt; _Tp &gt; , <b>initializer_list</b>&lt; _Up &gt; __il, _Args &amp;&amp;... __args) [inline], [explicit]</h3>
<p>Construct with an object created from __il and __args as the contained object.</p>
<p>References <b>std::forward()</b>.</p> <h3>std::any::~any () [inline]</h3>
<p>Destructor, calls reset().</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename... _Args&gt; __emplace_t&lt; <b>decay_t</b>&lt; _Tp &gt;, _Args... &gt; std::any::emplace (_Args &amp;&amp;... __args) [inline]</h3>
<p>Emplace with an object created from __args as the contained object.</p>
<p>References <b>std::forward()</b>.</p> <h3>template&lt;typename _Tp, typename _Up, typename... _Args&gt; __emplace_t&lt; <b>decay_t</b>&lt; _Tp &gt;, <b>initializer_list</b>&lt; _Up &gt; &amp;, _Args &amp;&amp;... &gt; std::any::emplace (<b>initializer_list</b>&lt; _Up &gt; __il, _Args &amp;&amp;... __args) [inline]</h3>
<p>Emplace with an object created from __il and __args as the contained object.</p>
<p>References <b>std::forward()</b>.</p> <h3>bool std::any::has_value () const [inline], [noexcept]</h3>
<p>Reports whether there is a contained object or not.</p>
<p>Referenced by <b>any()</b>, <b>reset()</b>, and <b>type()</b>.</p> <h3>template&lt;typename _Tp&gt; <b>enable_if_t</b>&lt; <b>is_copy_constructible</b>&lt; _Decay_if_not_any&lt; _Tp &gt; &gt;::value, <b>any</b> &amp; &gt; std::any::operator= (_Tp &amp;&amp; __rhs) [inline]</h3>
<p>Store a copy of __rhs as the contained object.</p>
<p>References <b>any()</b>, and <b>std::forward()</b>.</p> <h3><b>any</b> &amp; std::any::operator= (<b>any</b> &amp;&amp; __rhs) [inline], [noexcept]</h3>
<p>Move assignment operator.</p>
<p><b>Postcondition</b></p>
<p>!__rhs.has_value() (not guaranteed for other implementations)</p>
<p>References <b>any()</b>, and <b>reset()</b>.</p> <h3><b>any</b> &amp; std::any::operator= (const <b>any</b> &amp; __rhs) [inline]</h3>
<p>Copy the state of another object.</p>
<p>References <b>any()</b>.</p> <h3>void std::any::reset () [inline], [noexcept]</h3>
<p>If not empty, destroy the contained object.</p>
<p>References <b>has_value()</b>.</p>
<p>Referenced by <b>operator=()</b>.</p> <h3>void std::any::swap (<b>any</b> &amp; __rhs) [inline], [noexcept]</h3>
<p>Exchange state with another object.</p> <h3>const <b>type_info</b> &amp; std::any::type () const [inline], [noexcept]</h3>
<p>The typeid of the contained object, or typeid(void) if empty.</p>
<p>References <b>has_value()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
