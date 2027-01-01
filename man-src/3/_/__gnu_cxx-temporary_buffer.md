---
title: "__gnu_cxx::temporary_buffer(3)"
name: "__gnu_cxx-temporary_buffer"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-temporary_buffer/"
description: "__gnu_cxx::temporary_buffer< _ForwardIterator, _Tp >"
---

<p>__gnu_cxx::temporary_buffer&lt; _ForwardIterator, _Tp &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;memory&gt;</code></pre><p>Inherits std::_Temporary_buffer&lt; _ForwardIterator, _Tp &gt;.</p><h3>Public Types</h3><pre><code>typedef pointer iterator
typedef value_type * pointer
typedef ptrdiff_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>temporary_buffer (_ForwardIterator __first, _ForwardIterator __last) Requests storage large enough to hold a copy of [first,last). ~temporary_buffer () Destroys objects and frees storage. iterator begin () As per Table mumble. iterator end () As per Table mumble. size_type requested_size () const Returns the size requested by the constructor; may be &gt;size(). size_type size () const As per Table mumble.</p><h3>Protected Attributes</h3><p>pointer _M_buffer size_type _M_len size_type _M_original_len</p><h2>Detailed Description</h2> <h3>template&lt;class _ForwardIterator, class _Tp = typename std::iterator_traits&lt;_ForwardIterator&gt;::value_type&gt;</h3>
<p>struct __gnu_cxx::temporary_buffer&lt; _ForwardIterator, _Tp &gt;&quot;This class provides similar behavior and semantics of the standard functions get_temporary_buffer() and return_temporary_buffer(), but encapsulated in a type vaguely resembling a standard container.</p>

<p>By default, a temporary_buffer&lt;Iter&gt; stores space for objects of whatever type the Iter iterator points to. It is constructed from a typical [first,last) range, and provides the begin(), end(), size() functions, as well as requested_size(). For non-trivial types, copies of *first will be used to initialize the storage.</p>

<p>malloc is used to obtain underlying storage.</p>

<p>Like get_temporary_buffer(), not all the requested memory may be available. Ideally, the created buffer will be large enough to hold a copy of [first,last), but if size() is less than requested_size(), then this didn't happen.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;class _ForwardIterator, class _Tp = typename std::iterator_traits&lt;_ForwardIterator&gt;::value_type&gt; <b>__gnu_cxx::temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::temporary_buffer (_ForwardIterator __first, _ForwardIterator __last) [inline]</h3>
<p>Requests storage large enough to hold a copy of [first,last).</p>
<p>References <b>std::_Temporary_buffer&lt; _ForwardIterator, _Tp &gt;::_Temporary_buffer()</b>, and <b>__gnu_cxx::distance()</b>.</p> <h3>template&lt;class _ForwardIterator, class _Tp = typename std::iterator_traits&lt;_ForwardIterator&gt;::value_type&gt; <b>__gnu_cxx::temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::~<b>temporary_buffer</b> () [inline]</h3>
<p>Destroys objects and frees storage.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _ForwardIterator, typename _Tp&gt; iterator <b>std::_Temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::begin () [inline], [inherited]</h3>
<p>As per Table mumble.</p> <h3>template&lt;typename _ForwardIterator, typename _Tp&gt; iterator <b>std::_Temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::end () [inline], [inherited]</h3>
<p>As per Table mumble.</p> <h3>template&lt;typename _ForwardIterator, typename _Tp&gt; size_type <b>std::_Temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::requested_size () const [inline], [inherited]</h3>
<p>Returns the size requested by the constructor; may be &gt;size().</p> <h3>template&lt;typename _ForwardIterator, typename _Tp&gt; size_type <b>std::_Temporary_buffer</b>&lt; _ForwardIterator, _Tp &gt;::size () const [inline], [inherited]</h3>
<p>As per Table mumble.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
