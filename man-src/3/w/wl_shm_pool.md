---
title: "wl_shm_pool(3)"
name: "wl_shm_pool"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_shm_pool/"
description: "wl_shm_pool"
---

<p>wl_shm_pool</p> <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><pre><code>void wl_shm_pool_unref (struct wl_shm_pool *pool)</code></pre><h3>Data Fields</h3><p>struct wl_resource * resource int internal_refcount int external_refcount char * data ssize_t size ssize_t new_size int mmap_fd int mmap_flags int mmap_prot bool sigbus_is_impossible</p><h2>Member Function Documentation</h2> <h3>void wl_shm_pool_unref (struct <b>wl_shm_pool</b> * pool)</h3>
<p>Unreference a <b>shm_pool</b></p>

<p><b>Parameters</b></p>
<p><i>pool</i> The pool object</p>
<p>Drops a reference to a <b>wl_shm_pool</b> object.</p>

<p>This is only necessary if the compositor has explicitly taken a reference with <b>wl_shm_buffer_ref_pool()</b>, otherwise the pool will be automatically destroyed when appropriate.</p>

<p><b>See also</b></p>
<p><b>wl_shm_buffer_ref_pool</b></p> <h2>Field Documentation</h2> <h3>char* wl_shm_pool::data</h3> <h3>int wl_shm_pool::external_refcount</h3> <h3>int wl_shm_pool::internal_refcount</h3> <h3>int wl_shm_pool::mmap_fd</h3> <h3>int wl_shm_pool::mmap_flags</h3> <h3>int wl_shm_pool::mmap_prot</h3> <h3>ssize_t wl_shm_pool::new_size</h3> <h3>struct <b>wl_resource</b>* wl_shm_pool::resource</h3> <h3>bool wl_shm_pool::sigbus_is_impossible</h3> <h3>ssize_t wl_shm_pool::size</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
