---
title: "jwt_memory_grp(3)"
name: "jwt_memory_grp"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_memory_grp/"
description: "jwt_memory_grp – Memory Handlers"
---

<p>jwt_memory_grp – Memory Handlers</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef void *(* jwt_malloc_t) (size_t)
Prototype for malloc(3). typedef void(* jwt_free_t) (void *)
Prototype for free(3).</code></pre><h3>Functions</h3><pre><code>int jwt_set_alloc (jwt_malloc_t pmalloc, jwt_free_t pfree)
Set functions to be used for memory management. void jwt_get_alloc (jwt_malloc_t *pmalloc, jwt_free_t *pfree)</code></pre><h2>Detailed Description</h2>
<p>These functions allow you to get or set memory allocation functions.</p> <h2>Typedef Documentation</h2> <h3>typedef void(* jwt_free_t) (void *)</h3>
<p>Prototype for <a href="/docs/linux/man/3-free/">free</a>(3).</p> <h3>typedef void *(* jwt_malloc_t) (size_t)</h3>
<p>Prototype for <a href="/docs/linux/man/3-malloc/">malloc</a>(3).</p> <h2>Function Documentation</h2> <h3>void jwt_get_alloc (<b>jwt_malloc_t</b> * pmalloc, <b>jwt_free_t</b> * pfree)</h3>
<p>Get functions used for allocating and freeing memory.</p>

<p><b>Parameters</b></p>
<p><i>pmalloc</i> Pointer to malloc function output variable, or NULL
<br/>
<i>pfree</i> Pointer to free function output variable, or NULL</p> <h3>int jwt_set_alloc (<b>jwt_malloc_t</b> pmalloc, <b>jwt_free_t</b> pfree)</h3>
<p>Set functions to be used for memory management. By default, LibJWT uses malloc and free for memory management. This function allows the user of the library to specify its own memory management functions. This is especially useful on Windows where mismatches in runtimes across DLLs can cause problems.</p>

<p>The caller can specify either a valid function pointer for any of the parameters or NULL to use the corresponding default allocator function.</p>

<p><b>Note</b></p>
<p>This function will also set the memory allocator for the Jansson library.</p>
<p><b>Parameters</b></p>
<p><i>pmalloc</i> The function to use for allocating memory or NULL to use malloc
<br/>
<i>pfree</i> The function to use for freeing memory or NULL to use free</p>
<p><b>Returns</b></p>
<p>0 on success or errno otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
