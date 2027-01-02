---
title: "gearman_client_set_memory_allocators(3)"
name: "gearman_client_set_memory_allocators"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_set_memory_allocators/"
description: "gearman_client_set_memory_allocators – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_set_memory_allocators – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_allocator_t</b></dt> 

</dl><dl> 
<dt><b>type gearman_malloc_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_free_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_realloc_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_calloc_fn</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_client_set_memory_allocators(gearman_client_st*, gearman_malloc_fn *malloc_fn, gearman_free_fn *free_fn, gearman_realloc_fn *realloc_fn, gearman_calloc_fn *calloc_fn, void *context)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_worker_set_memory_allocators(gearman_worker_st*, gearman_malloc_fn *malloc_fn, gearman_free_fn *free_fn, gearman_realloc_fn *realloc_fn, gearman_calloc_fn *calloc_fn, void *context)</b></dt> 

</dl><p>Link to -lgearman</p><h2>DESCRIPTION</h2>
<p>Install callbacks for custom allocation.</p>
<p>Normally <b><a href="/docs/linux/man/3-malloc/">malloc</a>(3)</b> and <b><a href="/docs/linux/man/3-free/">free</a>(3)</b> are used for allocation and releasing workloads. You can use <b>gearman_client_set_memory_allocators()</b> and <b>gearman_worker_set_memory_allocators()</b> to set your own custom allocators.</p> <h2>RETURN VALUE</h2>
<p>None</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_client_st(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
