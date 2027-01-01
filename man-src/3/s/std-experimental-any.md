---
title: "std::experimental::any(3)"
name: "std-experimental-any"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-experimental-any/"
description: "std::experimental::any – A type-safe container of any type."
---

<p>std::experimental::any – A type-safe container of any type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;any&gt;</code></pre><h3>Public Member Functions</h3><p>any () noexcept Default constructor, creates an empty object. template&lt;typename _ValueType, typename _Tp = _Decay&lt;_ValueType&gt;, typename _Mgr = _Manager&lt;_Tp&gt;, typename enable_if&lt;!is_constructible&lt; _Tp, _ValueType &amp;&amp; &gt;::value, bool &gt;::type = false&gt; any (_ValueType &amp;&amp;__value) Construct with a copy of __value as the contained object. template&lt;typename _ValueType, typename _Tp = _Decay&lt;_ValueType&gt;, typename _Mgr = _Manager&lt;_Tp&gt;, typename enable_if&lt; is_constructible&lt; _Tp, _ValueType &amp;&amp; &gt;::value, bool &gt;::type = true&gt; any (_ValueType &amp;&amp;__value) Construct with a copy of __value as the contained object. any (any &amp;&amp;__other) noexcept Move constructor, transfer the state from __other. any (const any &amp;__other) Copy constructor, copies the state of __other. ~any () Destructor, calls clear(). void clear () noexcept If not empty, destroy the contained object. bool empty () const noexcept Reports whether there is a contained object or not. template&lt;typename _ValueType&gt; enable_if_t&lt;!is_same&lt; any, decay_t&lt; _ValueType &gt; &gt;::value, any &amp; &gt; operator= (_ValueType &amp;&amp;__rhs) Store a copy of __rhs as the contained object. any &amp; operator= (any &amp;&amp;__rhs) noexcept Move assignment operator. any &amp; operator= (const any &amp;__rhs) Copy the state of another object. void swap (any &amp;__rhs) noexcept Exchange state with another object. const type_info &amp; type () const noexcept The typeid of the contained object, or typeid(void) if empty.</p><h3>Static Public Member Functions</h3><pre><code>template&lt;typename _Tp&gt; static constexpr bool __is_valid_cast ()</code></pre><h3>Friends</h3><pre><code>template&lt;typename _Tp&gt; enable_if_t&lt; is_object&lt; _Tp &gt;::value, void * &gt; __any_caster (const any *__any)</code></pre><h2>Detailed Description</h2>
<p>A type-safe container of any type.</p>
<p>An any object's state is either empty or it stores a contained object of CopyConstructible type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::experimental::any::any () [inline], [noexcept]</h3>
<p>Default constructor, creates an empty object.</p>
<p>Referenced by <b>any()</b>, <b>any()</b>, <b>operator=()</b>, <b>operator=()</b>, <b>operator=()</b>, and <b>swap()</b>.</p> <h3>std::experimental::any::any (const any &amp; __other) [inline]</h3>
<p>Copy constructor, copies the state of __other.</p>
<p>References <b>any()</b>, and <b>empty()</b>.</p> <h3>std::experimental::any::any (any &amp;&amp; __other) [inline], [noexcept]</h3>
<p>Move constructor, transfer the state from __other.</p>
<p><b>Postcondition</b></p>
<p>__other.empty() (this postcondition is a GNU extension)</p>
<p>References <b>any()</b>.</p> <h3>template&lt;typename _ValueType, typename _Tp = _Decay&lt;_ValueType&gt;, typename _Mgr = _Manager&lt;_Tp&gt;, typename <b>enable_if</b>&lt; <b>is_constructible</b>&lt; _Tp, _ValueType &amp;&amp; &gt;::value, bool &gt;<b>::type</b> = true&gt; std::experimental::any::any (_ValueType &amp;&amp; __value) [inline]</h3>
<p>Construct with a copy of __value as the contained object.</p>
<p>References <b>std::forward()</b>.</p> <h3>template&lt;typename _ValueType, typename _Tp = _Decay&lt;_ValueType&gt;, typename _Mgr = _Manager&lt;_Tp&gt;, typename <b>enable_if</b>&lt;!<b>is_constructible</b>&lt; _Tp, _ValueType &amp;&amp; &gt;::value, bool &gt;<b>::type</b> = false&gt; std::experimental::any::any (_ValueType &amp;&amp; __value) [inline]</h3>
<p>Construct with a copy of __value as the contained object.</p> <h3>std::experimental::any::~any () [inline]</h3>
<p>Destructor, calls clear().</p>
<p>References <b>clear()</b>.</p> <h2>Member Function Documentation</h2> <h3>void std::experimental::any::clear () [inline], [noexcept]</h3>
<p>If not empty, destroy the contained object.</p>
<p>References <b>empty()</b>.</p>
<p>Referenced by <b>~any()</b>, and <b>operator=()</b>.</p> <h3>bool std::experimental::any::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Reports whether there is a contained object or not.</p>
<p>Referenced by <b>any()</b>, <b>clear()</b>, <b>swap()</b>, and <b>type()</b>.</p> <h3>template&lt;typename _ValueType&gt; <b>enable_if_t</b>&lt;!is_same&lt; <b>any</b>, <b>decay_t</b>&lt; _ValueType &gt; &gt;::value, <b>any</b> &amp; &gt; std::experimental::any::operator= (_ValueType &amp;&amp; __rhs) [inline]</h3>
<p>Store a copy of __rhs as the contained object.</p>
<p>References <b>any()</b>, and <b>std::forward()</b>.</p> <h3><b>any</b> &amp; std::experimental::any::operator= (<b>any</b> &amp;&amp; __rhs) [inline], [noexcept]</h3>
<p>Move assignment operator.</p>
<p><b>Postcondition</b></p>
<p>__rhs.empty() (not guaranteed for other implementations)</p>
<p>References <b>any()</b>, and <b>clear()</b>.</p> <h3><b>any</b> &amp; std::experimental::any::operator= (const <b>any</b> &amp; __rhs) [inline]</h3>
<p>Copy the state of another object.</p>
<p>References <b>any()</b>.</p> <h3>void std::experimental::any::swap (<b>any</b> &amp; __rhs) [inline], [noexcept]</h3>
<p>Exchange state with another object.</p>
<p>References <b>any()</b>, and <b>empty()</b>.</p> <h3>const <b>type_info</b> &amp; std::experimental::any::type () const [inline], [noexcept]</h3>
<p>The typeid of the contained object, or typeid(void) if empty.</p>
<p>References <b>empty()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
