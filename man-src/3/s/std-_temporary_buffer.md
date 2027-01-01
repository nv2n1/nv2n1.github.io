---
title: "std::_Temporary_buffer(3)"
name: "std-_temporary_buffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_temporary_buffer/"
description: "std::_Temporary_buffer< _ForwardIterator, _Tp >"
---

<p>std::_Temporary_buffer&lt; _ForwardIterator, _Tp &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_tempbuf.h&gt;</code></pre><p>Inherited by __gnu_cxx::temporary_buffer&lt; _ForwardIterator, _Tp &gt;.</p><h3>Public Types</h3><pre><code>typedef pointer iterator
typedef value_type * pointer
typedef ptrdiff_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>_Temporary_buffer (_ForwardIterator __seed, size_type __original_len) iterator begin () As per Table mumble. iterator end () As per Table mumble. size_type requested_size () const Returns the size requested by the constructor; may be &gt;size(). size_type size () const As per Table mumble.</p><h3>Protected Attributes</h3><p>pointer _M_buffer size_type _M_len size_type _M_original_len</p><h2>Detailed Description</h2> <h3>template&lt;typename _ForwardIterator, typename _Tp&gt;</h3>
<p>class std::_Temporary_buffer&lt; _ForwardIterator, _Tp &gt;&quot;This class is used in two places: stl_algo.h and ext/memory, where it is wrapped as the temporary_buffer class. See temporary_buffer docs for more notes.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _ForwardIterator, typename _Tp&gt; <b>std::_Temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::_Temporary_buffer (_ForwardIterator __seed, size_type __original_len)</h3>
<p>Constructs a temporary buffer of a size somewhere between zero and the given length.</p>
<p>References <b>std::pair&lt; _T1, _T2 &gt;::first</b>, <b>std::get_temporary_buffer()</b>, and <b>std::pair&lt; _T1, _T2 &gt;::second</b>.</p>
<p>Referenced by <b>__gnu_cxx::temporary_buffer&lt; _ForwardIterator, _Tp &gt;::temporary_buffer()</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _ForwardIterator, typename _Tp&gt; <b>iterator</b> <b>std::_Temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::begin () [inline]</h3>
<p>As per Table mumble.</p> <h3>template&lt;typename _ForwardIterator, typename _Tp&gt; <b>iterator</b> <b>std::_Temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::end () [inline]</h3>
<p>As per Table mumble.</p> <h3>template&lt;typename _ForwardIterator, typename _Tp&gt; size_type <b>std::_Temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::requested_size () const [inline]</h3>
<p>Returns the size requested by the constructor; may be &gt;size().</p> <h3>template&lt;typename _ForwardIterator, typename _Tp&gt; size_type <b>std::_Temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::size () const [inline]</h3>
<p>As per Table mumble.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
