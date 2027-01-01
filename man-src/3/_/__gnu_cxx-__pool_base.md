---
title: "__gnu_cxx::__pool_base(3)"
name: "__gnu_cxx-__pool_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__pool_base/"
description: "__gnu_cxx::__pool_base – Base class for pool object."
---

<p>__gnu_cxx::__pool_base – Base class for pool object.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mt_allocator.h&gt;</code></pre><p>Inherited by __gnu_cxx::__pool&lt; false &gt;, and __gnu_cxx::__pool&lt; true &gt;.</p><h3>Public Types</h3><pre><code>typedef unsigned short int _Binmap_type
typedef std::size_t size_t</code></pre><h3>Public Member Functions</h3><pre><code>__pool_base (const _Tune &amp;__options)
bool _M_check_threshold (size_t __bytes)
size_t _M_get_align ()
size_t _M_get_binmap (size_t __bytes)
const _Tune &amp; _M_get_options () const
void _M_set_options (_Tune __t)</code></pre><h3>Protected Attributes</h3><p>_Binmap_type * _M_binmap bool _M_init _Tune _M_options</p><h2>Detailed Description</h2>
<p>Base class for pool object.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
