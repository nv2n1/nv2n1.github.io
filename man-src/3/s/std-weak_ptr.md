---
title: "std::weak_ptr(3)"
name: "std-weak_ptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-weak_ptr/"
description: "std::weak_ptr< _Tp > – A non-owning observer for a pointer owned by a shared_ptr."
---

<p>std::weak_ptr&lt; _Tp &gt; – A non-owning observer for a pointer owned by a shared_ptr.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shared_ptr.h&gt;</code></pre><h3>Public Types</h3><p>using element_type</p><h3>Public Member Functions</h3><p>template&lt;typename _Yp, typename = _Constructible&lt;const shared_ptr&lt;_Yp&gt;&amp;&gt;&gt; weak_ptr (const shared_ptr&lt; _Yp &gt; &amp;__r) noexcept weak_ptr (const weak_ptr &amp;) noexcept=default template&lt;typename _Yp, typename = _Constructible&lt;const weak_ptr&lt;_Yp&gt;&amp;&gt;&gt; weak_ptr (const weak_ptr&lt; _Yp &gt; &amp;__r) noexcept weak_ptr (weak_ptr &amp;&amp;) noexcept=default template&lt;typename _Yp, typename = _Constructible&lt;weak_ptr&lt;_Yp&gt;&gt;&gt; weak_ptr (weak_ptr&lt; _Yp &gt; &amp;&amp;__r) noexcept bool expired () const noexcept shared_ptr&lt; _Tp &gt; lock () const noexcept template&lt;typename _Yp&gt; _Assignable&lt; const shared_ptr&lt; _Yp &gt; &amp; &gt; operator= (const shared_ptr&lt; _Yp &gt; &amp;__r) noexcept weak_ptr &amp; operator= (const weak_ptr &amp;__r) noexcept=default template&lt;typename _Yp&gt; _Assignable&lt; const weak_ptr&lt; _Yp &gt; &amp; &gt; operator= (const weak_ptr&lt; _Yp &gt; &amp;__r) noexcept weak_ptr &amp; operator= (weak_ptr &amp;&amp;__r) noexcept=default template&lt;typename _Yp&gt; _Assignable&lt; weak_ptr&lt; _Yp &gt; &gt; operator= (weak_ptr&lt; _Yp &gt; &amp;&amp;__r) noexcept template&lt;typename _Tp1&gt; bool owner_before (const __shared_ptr&lt; _Tp1, _Lp &gt; &amp;__rhs) const noexcept template&lt;typename _Tp1&gt; bool owner_before (const __weak_ptr&lt; _Tp1, _Lp &gt; &amp;__rhs) const noexcept void reset () noexcept void swap (__weak_ptr &amp;__s) noexcept long use_count () const noexcept</p><h3>Related Symbols</h3><p>(Note that these are not member symbols.) template&lt;typename _Tp&gt; void swap (weak_ptr&lt; _Tp &gt; &amp;__a, weak_ptr&lt; _Tp &gt; &amp;__b) noexcept Swap overload for weak_ptr.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class std::weak_ptr&lt; _Tp &gt;&quot;A non-owning observer for a pointer owned by a shared_ptr.</p>
<p>A weak_ptr provides a safe alternative to a raw pointer when you want a non-owning reference to an object that is managed by a shared_ptr.</p>

<p>Unlike a raw pointer, a weak_ptr can be converted to a new shared_ptr that shares ownership with every other shared_ptr that already owns the pointer. In other words you can upgrade from a non-owning &quot;weak&quot; reference to an owning shared_ptr, without having access to any of the existing shared_ptr objects.</p>

<p>Also unlike a raw pointer, a weak_ptr does not become &quot;dangling&quot; after the object it points to has been destroyed. Instead, a weak_ptr becomes <i>expired</i> and can no longer be converted to a shared_ptr that owns the freed pointer, so you cannot accidentally access the pointed-to object after it has been destroyed.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
