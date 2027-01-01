---
title: "std::enable_shared_from_this(3)"
name: "std-enable_shared_from_this"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-enable_shared_from_this/"
description: "std::enable_shared_from_this< _Tp > – Base class allowing use of member function shared_from_this."
---

<p>std::enable_shared_from_this&lt; _Tp &gt; – Base class allowing use of member function shared_from_this.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shared_ptr.h&gt;</code></pre><h3>Public Member Functions</h3><p>shared_ptr&lt; _Tp &gt; shared_from_this () shared_ptr&lt; const _Tp &gt; shared_from_this () const weak_ptr&lt; const _Tp &gt; weak_from_this () const noexcept weak_ptr&lt; _Tp &gt; weak_from_this () noexcept</p><h3>Protected Member Functions</h3><p>enable_shared_from_this (const enable_shared_from_this &amp;) noexcept enable_shared_from_this &amp; operator= (const enable_shared_from_this &amp;) noexcept</p><h3>Friends</h3><p>const enable_shared_from_this * __enable_shared_from_this_base (const __shared_count&lt;&gt; &amp;, const enable_shared_from_this *__p) template&lt;typename, _Lock_policy&gt; class __shared_ptr</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class std::enable_shared_from_this&lt; _Tp &gt;&quot;Base class allowing use of member function shared_from_this.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
