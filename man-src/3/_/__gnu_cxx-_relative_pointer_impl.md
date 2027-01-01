---
title: "__gnu_cxx::_Relative_pointer_impl(3)"
name: "__gnu_cxx-_relative_pointer_impl"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-_relative_pointer_impl/"
description: "__gnu_cxx::_Relative_pointer_impl< _Tp > – A storage policy for use with _Pointer_adapter<> which stores the pointer's address as an offset value which is relative to its own address."
---

<p>__gnu_cxx::_Relative_pointer_impl&lt; _Tp &gt; – A storage policy for use with _Pointer_adapter&lt;&gt; which stores the pointer's address as an offset value which is relative to its own address.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pointer.h&gt;</code></pre><p>Inherited by __gnu_cxx::_Pointer_adapter&lt; _Relative_pointer_impl&lt; _Tp &gt; &gt;, __gnu_cxx::_Pointer_adapter&lt; _Relative_pointer_impl&lt; void &gt; &gt;, and __gnu_cxx::_Pointer_adapter&lt; _Relative_pointer_impl&lt; const void &gt; &gt;.</p><h3>Public Types</h3><pre><code>typedef _Tp element_type</code></pre><h3>Public Member Functions</h3><pre><code>_Tp * get () const
bool operator&lt; (const _Relative_pointer_impl &amp;__rarg) const
bool operator== (const _Relative_pointer_impl &amp;__rarg) const
void set (_Tp *__arg)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::_Relative_pointer_impl&lt; _Tp &gt;&quot;A storage policy for use with _Pointer_adapter&lt;&gt; which stores the pointer's address as an offset value which is relative to its own address.</p>
<p>This is intended for pointers within shared memory regions which might be mapped at different addresses by different processes. For null pointers, a value of 1 is used. (0 is legitimate sometimes for nodes in circularly linked lists) This value was chosen as the least likely to generate an incorrect null, As there is no reason why any normal pointer would point 1 byte into its own pointer address.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
