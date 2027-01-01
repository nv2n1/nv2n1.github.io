---
title: "__gnu_cxx::__detail::_Bitmap_counter(3)"
name: "__gnu_cxx-__detail-_bitmap_counter"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__detail-_bitmap_counter/"
description: "__gnu_cxx::__detail::_Bitmap_counter< _Tp > – The bitmap counter which acts as the bitmap manipulator, and manages the bit-manipulation functions and the searching and identification functions on the bit-map."
---

<p>__gnu_cxx::__detail::_Bitmap_counter&lt; _Tp &gt; – The bitmap counter which acts as the bitmap manipulator, and manages the bit-manipulation functions and the searching and identification functions on the bit-map.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bitmap_allocator.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>_Bitmap_counter (_BPVector &amp;Rvbp, long __index=-1)
pointer _M_base () const throw ()
bool _M_finished () const throw ()
std::size_t * _M_get () const throw ()
_Index_type _M_offset () const throw ()
void _M_reset (long __index=-1) throw ()
void _M_set_internal_bitmap (std::size_t *__new_internal_marker) throw ()
_Index_type _M_where () const throw ()
_Bitmap_counter &amp; operator++ () throw ()</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::__detail::_Bitmap_counter&lt; _Tp &gt;&quot;The bitmap counter which acts as the bitmap manipulator, and manages the bit-manipulation functions and the searching and identification functions on the bit-map.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
