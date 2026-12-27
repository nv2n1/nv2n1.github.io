---
title: "CRYPTO_secure_malloc_initialized(3)"
name: "crypto_secure_malloc_initialized"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypto_secure_malloc_initialized/"
description: "CRYPTO_secure_malloc_init, CRYPTO_secure_malloc_initialized, CRYPTO_secure_malloc_done, OPENSSL_secure_malloc, CRYPTO_secure_malloc, OPENSSL_secure_zalloc, CRYPTO_secure_zalloc, OPENSSL_secure_malloc_array, CRYPTO_secure_malloc_array, OPENSSL_secure_calloc, CRYPTO_secure_calloc, OPENSSL_secure_free, CRYPTO_secure_free, OPENSSL_secure_clear_free, CRYPTO_secure_clear_free, OPENSSL_secure_actual_size, CRYPTO_secure_actual_size, CRYPTO_secure_allocated, CRYPTO_secure_used – secure heap storage"
---

<p>CRYPTO_secure_malloc_init, CRYPTO_secure_malloc_initialized, CRYPTO_secure_malloc_done, OPENSSL_secure_malloc, CRYPTO_secure_malloc, OPENSSL_secure_zalloc, CRYPTO_secure_zalloc, OPENSSL_secure_malloc_array, CRYPTO_secure_malloc_array, OPENSSL_secure_calloc, CRYPTO_secure_calloc, OPENSSL_secure_free, CRYPTO_secure_free, OPENSSL_secure_clear_free, CRYPTO_secure_clear_free, OPENSSL_secure_actual_size, CRYPTO_secure_actual_size, CRYPTO_secure_allocated, CRYPTO_secure_used - secure heap storage</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;
 int CRYPTO_secure_malloc_init(size_t size, size_t minsize);
 int CRYPTO_secure_malloc_initialized();
 int CRYPTO_secure_malloc_done();
 void *OPENSSL_secure_malloc(size_t num);
 void *CRYPTO_secure_malloc(size_t num, const char *file, int line);
 void *OPENSSL_secure_zalloc(size_t num);
 void *CRYPTO_secure_zalloc(size_t num, const char *file, int line);
 void *OPENSSL_secure_malloc_array(size_t num, size_t size);
 void *CRYPTO_secure_malloc_array(size_t num, size_t size,
                                  const char *file, int line);
 void *OPENSSL_secure_calloc(size_t num, size_t size);
 void *CRYPTO_secure_calloc(size_t num, size_t size,
                            const char *file, int line);
 void OPENSSL_secure_free(void* ptr);
 void CRYPTO_secure_free(void *ptr, const char *, int);
 void OPENSSL_secure_clear_free(void* ptr, size_t num);
 void CRYPTO_secure_clear_free(void *ptr, size_t num, const char *, int);
 size_t OPENSSL_secure_actual_size(const void *ptr);
 size_t CRYPTO_secure_actual_size(const void *ptr);
 int CRYPTO_secure_allocated(const void *ptr);
 size_t CRYPTO_secure_used();</code></pre><h2>DESCRIPTION</h2>
<p>In order to help protect applications (particularly long-running servers) from pointer overruns or underruns that could return arbitrary data from the program's dynamic memory area, where keys and other sensitive information might be stored, OpenSSL supports the concept of a &quot;secure heap.&quot; The level and type of security guarantees depend on the operating system. It is a good idea to review the code and see if it addresses your threat model and concerns. It should be noted that the secure heap uses a single read/write lock, and therefore any operations that involve allocation or freeing of secure heap memory are serialised, blocking other threads. With that in mind, highly concurrent applications should enable the secure heap with caution and be aware of the performance implications for multi-threaded code.</p>
<p>If a secure heap is used, then private key <b>BIGNUM</b> values are stored there. This protects long-term storage of private keys, but will not necessarily put all intermediate values and computations there.</p>
<p><b>CRYPTO_secure_malloc_init()</b> creates the secure heap, with the specified &quot;size&quot; in bytes. The &quot;minsize&quot; parameter is the minimum size to allocate from the heap or zero to use a reasonable default value. Both &quot;size&quot; and, if specified, &quot;minsize&quot; must be a power of two and &quot;minsize&quot; should generally be small, for example 16 or 32. &quot;minsize&quot; must be less than a quarter of &quot;size&quot; in any case.</p>
<p><b>CRYPTO_secure_malloc_initialized()</b> indicates whether or not the secure heap as been initialized and is available.</p>
<p><b>CRYPTO_secure_malloc_done()</b> releases the heap and makes the memory unavailable to the process if all secure memory has been freed. It can take noticeably long to complete.</p>
<p><b>OPENSSL_secure_malloc()</b> allocates &quot;num&quot; bytes from the heap. If <b>CRYPTO_secure_malloc_init()</b> is not called, this is equivalent to calling <b>OPENSSL_malloc()</b>. It is a macro that expands to <b>CRYPTO_secure_malloc()</b> and adds the &quot;__FILE__&quot; and &quot;__LINE__&quot; parameters.</p>
<p><b>OPENSSL_secure_zalloc()</b> and <b>CRYPTO_secure_zalloc()</b> are like <b>OPENSSL_secure_malloc()</b> and <b>CRYPTO_secure_malloc()</b>, respectively, except that they call <b>memset()</b> to zero the memory before returning.</p>
<p><b>OPENSSL_secure_malloc_array()</b>, <b>CRYPTO_secure_malloc_array()</b>, <b>OPENSSL_secure_calloc()</b>, and <b>CRYPTO_secure_calloc()</b> are variants of <b>OPENSSL_secure_malloc()</b>, <b>CRYPTO_secure_malloc()</b>, <b>OPENSSL_secure_zalloc()</b>, and <b>CRYPTO_secure_zalloc()</b>, respectively, that accept an additional parameter, <b>size</b>, which enables memory allocation operations for an array of <b>num</b> members <b>size</b> bytes each; these functions return an error if multiplication of <b>num</b> and <b>size</b> leads to an integer overflow, thus preventing allocations of an incorrect size.</p>
<p><b>OPENSSL_secure_free()</b> releases the memory at &quot;ptr&quot; back to the heap. It must be called with a value previously obtained from <b>OPENSSL_secure_malloc()</b>. If <b>CRYPTO_secure_malloc_init()</b> is not called, this is equivalent to calling <b>OPENSSL_free()</b>. It exists for consistency with <b>OPENSSL_secure_malloc()</b> , and is a macro that expands to <b>CRYPTO_secure_free()</b> and adds the &quot;__FILE__&quot; and &quot;__LINE__&quot; parameters.. If the argument to <b>OPENSSL_secure_free()</b> is NULL, nothing is done.</p>
<p><b>OPENSSL_secure_clear_free()</b> is similar to <b>OPENSSL_secure_free()</b> except that it has an additional &quot;num&quot; parameter which is used to clear the memory if it was not allocated from the secure heap. If <b>CRYPTO_secure_malloc_init()</b> is not called, this is equivalent to calling <b>OPENSSL_clear_free()</b>. If the argument to <b>OPENSSL_secure_clear_free()</b> is NULL, nothing is done.</p>
<p><b>OPENSSL_secure_actual_size()</b> tells the actual size allocated to the pointer; implementations may allocate more space than initially requested, in order to &quot;round up&quot; and reduce secure heap fragmentation.</p>
<p><b>CRYPTO_secure_actual_size()</b> is an alias to <b>OPENSSL_secure_actual_size()</b>, identical in arguments, return value, and behaviour.</p>
<p><b>OPENSSL_secure_allocated()</b> tells if a pointer is allocated in the secure heap.</p>
<p><b>CRYPTO_secure_used()</b> returns the number of bytes allocated in the secure heap.</p> <h2>RETURN VALUES</h2>
<p><b>CRYPTO_secure_malloc_init()</b> returns 0 on failure, 1 if successful, and 2 if successful but the heap could not be protected by memory mapping.</p>
<p><b>CRYPTO_secure_malloc_initialized()</b> returns 1 if the secure heap is available (that is, if <b>CRYPTO_secure_malloc_init()</b> has been called, but <b>CRYPTO_secure_malloc_done()</b> has not been called or failed) or 0 if not.</p>
<p><b>OPENSSL_secure_malloc()</b>, <b>CRYPTO_secure_malloc()</b>, <b>OPENSSL_secure_zalloc()</b>, <b>CRYPTO_secure_zalloc()</b>, <b>OPENSSL_secure_malloc_array()</b>, <b>CRYPTO_secure_malloc_array()</b>, <b>OPENSSL_secure_calloc()</b>, and <b>CRYPTO_secure_calloc()</b> return a pointer into the secure heap of the requested size, if it is initialised, a pointer returned by the underlying <b>OPENSSL_malloc()</b> call, if it is not, or &quot;NULL&quot; on error.</p>
<p><b>OPENSSL_secure_actual_size()</b> and <b>CRYPTO_secure_actual_size()</b> return positive size in bytes on success or 0 on error.</p>
<p><b>CRYPTO_secure_allocated()</b> returns 1 if the pointer is in the secure heap, or 0 if not.</p>
<p><b>CRYPTO_secure_malloc_done()</b> returns 1 if the secure memory area is released, or 0 if not.</p>
<p><b>OPENSSL_secure_free()</b> and <b>OPENSSL_secure_clear_free()</b> return no values.</p> <h2>SEE ALSO</h2>
<p><b>OPENSSL_malloc</b>(3), <b>BN_new</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>OPENSSL_secure_clear_free()</b> function was added in OpenSSL 1.1.0g.</p>
<p>The second argument to <b>CRYPTO_secure_malloc_init()</b> was changed from an <b>int</b> to a <b>size_t</b> in OpenSSL 3.0.</p>
<p>The <b>OPENSSL_secure_malloc_array()</b>, <b>CRYPTO_secure_malloc_array()</b>, <b>OPENSSL_secure_calloc()</b>, and <b>CRYPTO_secure_calloc()</b> functions were added in OpenSSL 3.6.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
