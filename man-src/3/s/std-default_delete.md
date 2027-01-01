---
title: "std::default_delete(3)"
name: "std-default_delete"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-default_delete/"
description: "std::default_delete< _Tp > – Primary template of default_delete, used by unique_ptr for single objects."
---

<p>std::default_delete&lt; _Tp &gt; – Primary template of default_delete, used by unique_ptr for single objects.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unique_ptr.h&gt;</code></pre><h3>Public Member Functions</h3><p>constexpr default_delete () noexcept=default Default constructor. template&lt;typename _Up, typename = _Require&lt;is_convertible&lt;_Up*, _Tp*&gt;&gt;&gt; default_delete (const default_delete&lt; _Up &gt; &amp;) noexcept Converting constructor. void operator() (_Tp *__ptr) const Calls delete __ptr.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::default_delete&lt; _Tp &gt;&quot;Primary template of default_delete, used by unique_ptr for single objects.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp&gt; <b>std::default_delete</b>&lt; _Tp &gt;::default_delete () [constexpr], [default], [noexcept]</h3>
<p>Default constructor.</p>
<p>Referenced by <b>default_delete()</b>.</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Up, typename = _Require&lt;is_convertible&lt;_Up*, _Tp*&gt;&gt;&gt; <b>std::default_delete</b>&lt; _Tp &gt;::default_delete (const default_delete&lt; _Up &gt; &amp; ) [inline], [noexcept]</h3>
<p>Converting constructor. Allows conversion from a deleter for objects of another type, _Up, only if _Up* is convertible to _Tp*.</p>
<p>References <b>default_delete()</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp&gt; void <b>std::default_delete</b>&lt; _Tp &gt;::operator() (_Tp * __ptr) const [inline]</h3>
<p>Calls delete __ptr.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
