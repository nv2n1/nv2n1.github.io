---
title: "__gnu_cxx::__detail::__mini_vector(3)"
name: "__gnu_cxx-__detail-__mini_vector"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__detail-__mini_vector/"
description: "__gnu_cxx::__detail::__mini_vector< _Tp > – __mini_vector<> is a stripped down version of the full-fledged std::vector<>."
---

<p>__gnu_cxx::__detail::__mini_vector&lt; _Tp &gt; – __mini_vector&lt;&gt; is a stripped down version of the full-fledged std::vector&lt;&gt;.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bitmap_allocator.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef const _Tp &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef pointer iterator
typedef _Tp * pointer
typedef _Tp &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><pre><code>reference back () const throw ()
iterator begin () const throw ()
void clear () throw ()
iterator end () const throw ()
void erase (iterator __pos) throw ()
void insert (iterator __pos, const_reference __x)
reference operator[] (const size_type __pos) const throw ()
void pop_back () throw ()
void push_back (const_reference __x)
size_type size () const throw ()</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::__detail::__mini_vector&lt; _Tp &gt;&quot;__mini_vector&lt;&gt; is a stripped down version of the full-fledged std::vector&lt;&gt;.</p>
<p>It is to be used only for built-in types or PODs. Notable differences are:</p>

<dl> 
<dt>1.</dt> 
<dd>Not all accessor functions are present.</dd> 
<dt>2.</dt> 
<dd>Used ONLY for PODs.</dd> 
<dt>3.</dt> 
<dd>No Allocator template argument. Uses operator new() to get memory, and operator delete() to free it. Caveat: The dtor does NOT free the memory allocated, so this a memory-leaking vector!</dd>
</dl>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
