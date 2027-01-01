---
title: "__gnu_cxx::__pool_alloc_base(3)"
name: "__gnu_cxx-__pool_alloc_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__pool_alloc_base/"
description: "__gnu_cxx::__pool_alloc_base – Base class for __pool_alloc."
---

<p>__gnu_cxx::__pool_alloc_base – Base class for __pool_alloc.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pool_allocator.h&gt;</code></pre><p>Inherited by __gnu_cxx::__pool_alloc&lt; _Tp1 &gt; [private], and __gnu_cxx::__pool_alloc&lt; _Tp &gt; [private].</p><h3>Protected Types</h3><p>enum { _S_free_list_size } enum { _S_max_bytes } enum { _S_align }</p><h3>Protected Member Functions</h3><pre><code>char * _M_allocate_chunk (size_t __n, int &amp;__nobjs)
_Obj *volatile * _M_get_free_list (size_t __bytes) throw ()
__mutex &amp; _M_get_mutex () throw ()
void * _M_refill (size_t __n)
size_t _M_round_up (size_t __bytes)</code></pre><h3>Static Protected Attributes</h3><p>static char * _S_end_free static _Obj *volatile _S_free_list [_S_free_list_size] static size_t _S_heap_size static char * _S_start_free</p><h2>Detailed Description</h2>
<p>Base class for __pool_alloc.</p>
<p>Uses various allocators to fulfill underlying requests (and makes as few requests as possible when in default high-speed pool mode).</p>

<p>Important implementation properties:</p>
<dl> 
<dt>0.</dt> 
<dd>If globally mandated, then allocate objects from new</dd> 
<dt>1.</dt> 
<dd>If the clients request an object of size &gt; _S_max_bytes, the resulting object will be obtained directly from new</dd> 
<dt>2.</dt> 
<dd>In all other cases, we allocate an object of size exactly _S_round_up(requested_size). Thus the client has enough size information that we can return the object to the proper free list without permanently losing part of the object.</dd>
</dl>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
