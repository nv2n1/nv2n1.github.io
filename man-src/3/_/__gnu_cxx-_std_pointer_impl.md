---
title: "__gnu_cxx::_Std_pointer_impl(3)"
name: "__gnu_cxx-_std_pointer_impl"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-_std_pointer_impl/"
description: "__gnu_cxx::_Std_pointer_impl< _Tp > – A storage policy for use with _Pointer_adapter<> which yields a standard pointer."
---

<p>__gnu_cxx::_Std_pointer_impl&lt; _Tp &gt; – A storage policy for use with _Pointer_adapter&lt;&gt; which yields a standard pointer.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pointer.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Tp element_type</code></pre><h3>Public Member Functions</h3><pre><code>_Tp * get () const
bool operator&lt; (const _Std_pointer_impl &amp;__rarg) const
bool operator== (const _Std_pointer_impl &amp;__rarg) const
void set (element_type *__arg)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::_Std_pointer_impl&lt; _Tp &gt;&quot;A storage policy for use with _Pointer_adapter&lt;&gt; which yields a standard pointer.</p>
<p>A _Storage_policy is required to provide 4 things: 1) A get() API for returning the stored pointer value. 2) An set() API for storing a pointer value. 3) An element_type typedef to define the type this points to. 4) An operator&lt;() to support pointer comparison. 5) An operator==() to support pointer comparison.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
