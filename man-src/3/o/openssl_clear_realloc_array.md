---
title: "OPENSSL_clear_realloc_array(3)"
name: "openssl_clear_realloc_array"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_clear_realloc_array/"
description: "OPENSSL_malloc_init, OPENSSL_malloc, OPENSSL_aligned_alloc, OPENSSL_zalloc, OPENSSL_realloc, OPENSSL_malloc_array, OPENSSL_aligned_alloc_array, OPENSSL_calloc, OPENSSL_realloc_array, OPENSSL_free, OPENSSL_clear_realloc, OPENSSL_clear_realloc_array, OPENSSL_clear_free, OPENSSL_cleanse, CRYPTO_malloc, CRYPTO_aligned_alloc, CRYPTO_zalloc, CRYPTO_malloc_array, CRYPTO_aligned_alloc_array, CRYPTO_calloc, CRYPTO_realloc, CRYPTO_realloc_array, CRYPTO_free, OPENSSL_strdup, OPENSSL_strndup, OPENSSL_memdup, OPENSSL_strlcpy, OPENSSL_strlcat, OPENSSL_strtoul, CRYPTO_strdup, CRYPTO_strndup, CRYPTO_memdup, OPENSSL_mem_debug_push, OPENSSL_mem_debug_pop, CRYPTO_mem_debug_push, CRYPTO_mem_debug_pop, CRYPTO_clear_realloc, CRYPTO_clear_realloc_array, CRYPTO_clear_free, CRYPTO_malloc_fn, CRYPTO_realloc_fn, CRYPTO_free_fn, CRYPTO_get_mem_functions, CRYPTO_set_mem_functions, CRYPTO_get_alloc_counts, CRYPTO_set_mem_debug, CRYPTO_mem_ctrl, CRYPTO_mem_leaks, CRYPTO_mem_leaks_fp, CRYPTO_mem_leaks_cb, OPENSSL_MALLOC_FAILURES, OPENSSL_MALLOC_FD, OPENSSL_MALLOC_SEED – Memory allocation functions"
---

<p>OPENSSL_malloc_init, OPENSSL_malloc, OPENSSL_aligned_alloc, OPENSSL_zalloc, OPENSSL_realloc, OPENSSL_malloc_array, OPENSSL_aligned_alloc_array, OPENSSL_calloc, OPENSSL_realloc_array, OPENSSL_free, OPENSSL_clear_realloc, OPENSSL_clear_realloc_array, OPENSSL_clear_free, OPENSSL_cleanse, CRYPTO_malloc, CRYPTO_aligned_alloc, CRYPTO_zalloc, CRYPTO_malloc_array, CRYPTO_aligned_alloc_array, CRYPTO_calloc, CRYPTO_realloc, CRYPTO_realloc_array, CRYPTO_free, OPENSSL_strdup, OPENSSL_strndup, OPENSSL_memdup, OPENSSL_strlcpy, OPENSSL_strlcat, OPENSSL_strtoul, CRYPTO_strdup, CRYPTO_strndup, CRYPTO_memdup, OPENSSL_mem_debug_push, OPENSSL_mem_debug_pop, CRYPTO_mem_debug_push, CRYPTO_mem_debug_pop, CRYPTO_clear_realloc, CRYPTO_clear_realloc_array, CRYPTO_clear_free, CRYPTO_malloc_fn, CRYPTO_realloc_fn, CRYPTO_free_fn, CRYPTO_get_mem_functions, CRYPTO_set_mem_functions, CRYPTO_get_alloc_counts, CRYPTO_set_mem_debug, CRYPTO_mem_ctrl, CRYPTO_mem_leaks, CRYPTO_mem_leaks_fp, CRYPTO_mem_leaks_cb, OPENSSL_MALLOC_FAILURES, OPENSSL_MALLOC_FD, OPENSSL_MALLOC_SEED - Memory allocation functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;
 int OPENSSL_malloc_init(void);
 void *OPENSSL_malloc(size_t num);
 void *OPENSSL_aligned_alloc(size_t num, size_t alignment, void **freeptr);
 void *OPENSSL_zalloc(size_t num);
 void *OPENSSL_realloc(void *addr, size_t num);
 void *OPENSSL_malloc_array(size_t num, size_t size);
 void *OPENSSL_aligned_alloc_array(size_t num, size_t size, size_t alignment,
                                   void **freeptr);
 void *OPENSSL_calloc(size_t num, size_t size);
 void *OPENSSL_realloc_array(void *addr, size_t num, size_t size);
 void OPENSSL_free(void *addr);
 char *OPENSSL_strdup(const char *str);
 char *OPENSSL_strndup(const char *str, size_t s);
 size_t OPENSSL_strlcat(char *dst, const char *src, size_t size);
 size_t OPENSSL_strlcpy(char *dst, const char *src, size_t size);
 int OPENSSL_strtoul(char *src, char **endptr, int base, unsigned long *num);
 void *OPENSSL_memdup(void *data, size_t s);
 void *OPENSSL_clear_realloc(void *p, size_t old_len, size_t num);
 void *OPENSSL_clear_realloc_array(void *p, size_t old_len, size_t num,
                                   size_t size);
 void OPENSSL_clear_free(void *str, size_t num);
 void OPENSSL_cleanse(void *ptr, size_t len);
 void *CRYPTO_malloc(size_t num, const char *file, int line);
 void *CRYPTO_aligned_alloc(size_t num, size_t align, void **freeptr,
                            const char *file, int line);
 void *CRYPTO_zalloc(size_t num, const char *file, int line);
 void *CRYPTO_realloc(void *p, size_t num, const char *file, int line);
 void *CRYPTO_malloc_array(size_t num, size_t size, const char *file, int line);
 void *CRYPTO_aligned_alloc_array(size_t num, size_t size, size_t align,
                                  void **freeptr, const char *file, int line);
 void *CRYPTO_calloc(size_t num, size_t size, const char *file, int line);
 void *CRYPTO_realloc_array(void *p, size_t num, size_t size,
                            const char *file, int line);
 void CRYPTO_free(void *str, const char *file, int line);
 char *CRYPTO_strdup(const char *p, const char *file, int line);
 char *CRYPTO_strndup(const char *p, size_t num, const char *file, int line);
 void *CRYPTO_memdup(void *data, size_t s, const char *file, int line);
 void *CRYPTO_clear_realloc(void *p, size_t old_len, size_t num,
                            const char *file, int line);
 void *CRYPTO_clear_realloc_array(void *p, size_t old_len, size_t num,
                                  size_t size, const char *file, int line);
 void CRYPTO_clear_free(void *str, size_t num, const char *file, int line);
 typedef void *(*CRYPTO_malloc_fn)(size_t num, const char *file, int line);
 typedef void *(*CRYPTO_realloc_fn)(void *addr, size_t num, const char *file,
                                    int line);
 typedef void (*CRYPTO_free_fn)(void *addr, const char *file, int line);
 void CRYPTO_get_mem_functions(CRYPTO_malloc_fn *malloc_fn,
                               CRYPTO_realloc_fn *realloc_fn,
                               CRYPTO_free_fn *free_fn);
 int CRYPTO_set_mem_functions(CRYPTO_malloc_fn malloc_fn,
                              CRYPTO_realloc_fn realloc_fn,
                              CRYPTO_free_fn free_fn);
 void CRYPTO_get_alloc_counts(int *mcount, int *rcount, int *fcount);
 env OPENSSL_MALLOC_FAILURES=... &lt;application&gt;
 env OPENSSL_MALLOC_FD=... &lt;application&gt;
 env OPENSSL_MALLOC_SEED=... &lt;application&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int CRYPTO_mem_leaks(BIO *b);
 int CRYPTO_mem_leaks_fp(FILE *fp);
 int CRYPTO_mem_leaks_cb(int (*cb)(const char *str, size_t len, void *u),
                         void *u);
 int CRYPTO_set_mem_debug(int onoff);
 int CRYPTO_mem_ctrl(int mode);
 int OPENSSL_mem_debug_push(const char *info);
 int OPENSSL_mem_debug_pop(void);
 int CRYPTO_mem_debug_push(const char *info, const char *file, int line);
 int CRYPTO_mem_debug_pop(void);</code></pre><h2>DESCRIPTION</h2>
<p>OpenSSL memory allocation is handled by the <b>OPENSSL_xxx</b> API. These are generally macro's that add the standard C <b>__FILE__</b> and <b>__LINE__</b> parameters and call a lower-level <b>CRYPTO_xxx</b> API. Some functions do not add those parameters, but exist for consistency.</p>
<p><b>OPENSSL_malloc_init()</b> does nothing and does not need to be called. It is included for compatibility with older versions of OpenSSL.</p>
<p><b>OPENSSL_malloc()</b>, <b>OPENSSL_realloc()</b>, and <b>OPENSSL_free()</b> are like the C <b>malloc()</b>, <b>realloc()</b>, and <b>free()</b> functions. <b>OPENSSL_zalloc()</b> calls <b>memset()</b> to zero the memory before returning.</p>
<p><b>OPENSSL_aligned_alloc()</b> operates just as <b>OPENSSL_malloc()</b> does, but it allows for the caller to specify an alignment value, for instances in which the default alignment of malloc is insufficient for the caller's needs. Note, the alignment value must be a power of 2 no larger than 65536. NOTE: the call to <b>OPENSSL_aligned_alloc()</b> accepts a 3rd argument, <i>freeptr</i> which must point to a void pointer. On some platforms, there is no available library call to obtain memory allocations with alignment greater than what malloc provides. In this case, <b>OPENSSL_aligned_alloc()</b> implements its own alignment routine, allocating additional memory and offsetting the returned pointer to be on the requested alignment boundary. In order to safely free allocations made by this method, the caller must return the value in the <i>freeptr</i> variable, rather than the returned pointer.</p>
<p><b>OPENSSL_clear_realloc()</b> and <b>OPENSSL_clear_free()</b> should be used when the buffer at <b>addr</b> holds sensitive information. The old buffer is filled with zero's by calling <b>OPENSSL_cleanse()</b> before ultimately calling <b>OPENSSL_free()</b>. If the argument to <b>OPENSSL_clear_free()</b> is NULL, nothing is done.</p>
<p><b>OPENSSL_malloc_array()</b>, <b>OPENSSL_calloc()</b>, <b>OPENSSL_aligned_alloc_array()</b>, <b>OPENSSL_realloc_array()</b>, and <b>OPENSSL_clear_realloc_array()</b> are variants of <b>OPENSSL_malloc()</b>, <b>OPENSSL_zalloc()</b>, <b>OPENSSL_aligned_alloc()</b>, <b>OPENSSL_realloc()</b>, and <b>OPENSSL_clear_realloc()</b>, respectively, that accept an additional parameter, <b>size</b>, which enables memory allocation operations for an array of <b>num</b> members <b>size</b> bytes each; these functions return an error if multiplication of <b>num</b> and <b>size</b> leads to an integer overflow, thus preventing allocations of an incorrect size.</p>
<p><b>OPENSSL_cleanse()</b> fills <b>ptr</b> of size <b>len</b> with a string of 0's. It is useful in cases when it is needed to ensure that memory (that contains sensitive information) is overwritten (for example, before it is reclaimed, or when it is stored on stack), and such operation is not optimised out by compiler optimisations such as dead store elimination (as <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3) may be). Use <b>OPENSSL_cleanse()</b> with care if the memory is a mapping of a file. If the storage controller uses write compression, then it's possible that sensitive tail bytes will survive zeroization because the block of zeros will be compressed. If the storage controller uses wear leveling, then the old sensitive data will not be overwritten; rather, a block of 0's will be written at a new physical location.</p>
<p><b>OPENSSL_strdup()</b>, <b>OPENSSL_strndup()</b> and <b>OPENSSL_memdup()</b> are like the equivalent C functions, except that memory is allocated by calling the <b>OPENSSL_malloc()</b> and should be released by calling <b>OPENSSL_free()</b>.</p>
<p><b>OPENSSL_strlcpy()</b>, <b>OPENSSL_strlcat()</b> and <b>OPENSSL_strnlen()</b> are equivalents of the common C library functions and are provided for portability.</p>
<p><b>OPENSSL_strtoul()</b> is a wrapper around the POSIX function strtoul, with the same behaviors listed in the POSIX documentation, with the additional behavior that it validates the input <i>str</i> and <i>num</i> parameters for not being NULL, and confirms that at least a single byte of input has been consumed in the translation, returning an error in the event that no bytes were consumed.</p>
<p>If no allocations have been done, it is possible to &quot;swap out&quot; the default implementations for <b>OPENSSL_malloc()</b>, <b>OPENSSL_realloc()</b> and <b>OPENSSL_free()</b> and replace them with alternate versions. <b>CRYPTO_get_mem_functions()</b> function fills in the given arguments with the function pointers for the current implementations. With <b>CRYPTO_set_mem_functions()</b>, you can specify a different set of functions. If any of <b>malloc_fn</b>, <b>realloc_fn</b>, or <b>free_fn</b> are NULL, then the function is not changed. While it's permitted to swap out only a few and not all the functions with <b>CRYPTO_set_mem_functions()</b>, it's recommended to swap them all out at once.</p>
<p>If the library is built with the &quot;crypto-mdebug&quot; option, then one function, <b>CRYPTO_get_alloc_counts()</b>, and three additional environment variables, <b>OPENSSL_MALLOC_FAILURES</b>, <b>OPENSSL_MALLOC_FD</b>, and <b>OPENSSL_MALLOC_SEED</b>, are available.</p>
<p>The function <b>CRYPTO_get_alloc_counts()</b> fills in the number of times each of <b>CRYPTO_malloc()</b>, <b>CRYPTO_realloc()</b>, and <b>CRYPTO_free()</b> have been called, into the values pointed to by <b>mcount</b>, <b>rcount</b>, and <b>fcount</b>, respectively. If a pointer is NULL, then the corresponding count is not stored.</p>
<p>The variable <b>OPENSSL_MALLOC_FAILURES</b> controls how often allocations should fail. It is a set of fields separated by semicolons, which each field is a count (defaulting to zero) and an optional atsign and percentage (interpreted as a floating point number that is rounded up to two decimal digits of precision, defaulting to 100). If the count is zero, then it lasts forever. For example, &quot;100;@0.258&quot; or &quot;100@0;0@0.258&quot; means the first 100 allocations pass, then all other allocations (until the program exits or crashes) have a 0.26% chance of failing, with <b><a href="/docs/linux/man/3-random/">random</a></b>(3) used as a source of randomness. The length of the value of <b>OPENSSL_MALLOC_FAILURES</b> must be 256 or fewer characters.</p>
<p>If the variable <b>OPENSSL_MALLOC_FD</b> is parsed as a positive integer, then it is taken as an open file descriptor. This is used in conjunction with <b>OPENSSL_MALLOC_FAILURES</b> described above. For every allocation it will log details about how many allocations there have been so far, what percentage chance there is for this allocation failing, and whether it has actually failed. The following example in classic shell syntax shows how to use this (will not work on all platforms):</p>

<pre>  OPENSSL_MALLOC_FAILURES='200;@10'
  export OPENSSL_MALLOC_FAILURES
  OPENSSL_MALLOC_FD=3
  export OPENSSL_MALLOC_FD
  ...app invocation... 3&gt;/tmp/log$$
</pre>
<p>If the environment variable <b>OPENSSL_MALLOC_SEED</b> is set, its value is interpreted as an integer using <b><a href="/docs/linux/man/3-atoi/">atoi</a></b>(3) and supplied to the <b><a href="/docs/linux/man/3-srandom/">srandom</a></b>(3) call for the random number generator initialisation.</p> <h2>RETURN VALUES</h2>
<p><b>OPENSSL_malloc_init()</b>, <b>OPENSSL_free()</b>, <b>OPENSSL_clear_free()</b> <b>CRYPTO_free()</b>, <b>CRYPTO_clear_free()</b> and <b>CRYPTO_get_mem_functions()</b> return no value.</p>
<p><b>OPENSSL_malloc()</b>, <b>OPENSSL_aligned_alloc()</b>, <b>OPENSSL_zalloc()</b>, <b>OPENSSL_realloc()</b>, <b>OPENSSL_malloc_array()</b>, <b>OPENSSL_aligned_alloc_array()</b>, <b>OPENSSL_calloc()</b>, <b>OPENSSL_realloc_array()</b>, <b>OPENSSL_clear_realloc()</b>, <b>OPENSSL_clear_realloc_array()</b>, <b>OPENSSL_strdup()</b>, <b>OPENSSL_strndup()</b>, <b>OPENSSL_memdup()</b>, <b>CRYPTO_malloc()</b>, <b>CRYPTO_aligned_alloc()</b>, <b>CRYPTO_zalloc()</b>, <b>CRYPTO_realloc()</b>, <b>CRYPTO_malloc_array()</b>, <b>CRYPTO_aligned_alloc_array()</b>, <b>CRYPTO_calloc()</b>, <b>CRYPTO_realloc_array()</b>, <b>CRYPTO_clear_realloc()</b>, <b>CRYPTO_clear_realloc_array()</b>, <b>CRYPTO_strdup()</b>, <b>CRYPTO_strndup()</b>, and <b>CRYPTO_memdup()</b> return a pointer to allocated memory or NULL on error.</p>
<p><b>OPENSSL_aligned_alloc()</b>, <b>OPENSSL_aligned_alloc_array()</b>, <b>CRYPTO_aligned_alloc()</b>, and <b>CRYPTO_aligned_alloc_array()</b> set <b>freeptr</b> to NULL on error.</p>
<p><b>CRYPTO_set_mem_functions()</b> returns 1 on success or 0 on failure (almost always because allocations have already happened).</p>
<p><b>CRYPTO_mem_leaks()</b>, <b>CRYPTO_mem_leaks_fp()</b>, <b>CRYPTO_mem_leaks_cb()</b>, <b>CRYPTO_set_mem_debug()</b>, and <b>CRYPTO_mem_ctrl()</b> are deprecated and are no-ops that always return -1. <b>OPENSSL_mem_debug_push()</b>, <b>OPENSSL_mem_debug_pop()</b>, <b>CRYPTO_mem_debug_push()</b>, and <b>CRYPTO_mem_debug_pop()</b> are deprecated and are no-ops that always return 0.</p>
<p><b>OPENSSL_strtoul()</b> returns 1 on success and 0 in the event that an error has occurred. Specifically, 0 is returned in the following events:</p>
<ul> <li>If the underlying call to strtoul returned a non zero errno value</li> <li>If the translation did not consume the entire input string, and the passed endptr value was NULL</li> <li>If no characters were consumed in the translation</li>
</ul>
<p>Note that a success condition does not imply that the expected translation has been performed. For instance calling</p>

<pre>    OPENSSL_strtoul(&quot;0x12345&quot;, &amp;endptr, 10, &amp;num);
</pre>
<p>will result in a successful translation with num having the value 0, and *endptr = 'x'. Be sure to validate how much data was consumed when calling this function.</p> <h2>HISTORY</h2>
<p><b>OPENSSL_mem_debug_push()</b>, <b>OPENSSL_mem_debug_pop()</b>, <b>CRYPTO_mem_debug_push()</b>, <b>CRYPTO_mem_debug_pop()</b>, <b>CRYPTO_mem_leaks()</b>, <b>CRYPTO_mem_leaks_fp()</b>, <b>CRYPTO_mem_leaks_cb()</b>, <b>CRYPTO_set_mem_debug()</b>, <b>CRYPTO_mem_ctrl()</b> were deprecated in OpenSSL 3.0. The memory-leak checking has been deprecated in OpenSSL 3.0 in favor of clang's memory and leak sanitizer. <b>OPENSSL_aligned_alloc()</b>, <b>CRYPTO_aligned_alloc()</b>, <b>OPENSSL_strtoul()</b> were added in OpenSSL 3.4. <b>OPENSSL_malloc_array()</b>, <b>OPENSSL_calloc()</b>, <b>OPENSSL_aligned_alloc_array()</b>, <b>OPENSSL_realloc_array()</b>, <b>OPENSSL_clear_realloc_array()</b>, <b>CRYPTO_malloc_array()</b>, <b>CRYPTO_calloc()</b>, <b>CRYPTO_aligned_alloc_array()</b>, <b>CRYPTO_realloc_array()</b>, <b>CRYPTO_clear_realloc_array()</b> were added in OpenSSL 3.6.</p>
<p>Before OpenSSL 3.6, there was an <b>OPENSSL_aligned_malloc()</b> requirement that the size must be a multiple of the alignment, that was enforced only on platforms that do not provide <b><a href="/docs/linux/man/3-posix_memalign/">posix_memalign</a></b>(3), but do provide <b><a href="/docs/linux/man/3-aligned_alloc/">aligned_alloc</a></b>(3).</p>
<p>Before OpenSSL 4.0, the call to <b>OPENSSL_aligned_alloc()</b> may fail for reasons other than memory exhaustion or incorrect arguments, depending on the underlying implementation, and, most notably, OpenSSL library's build configuration: for example, it always returned &quot;NULL&quot; without setting any error if OpenSSL was built with &quot;OPENSSL_SMALL_FOOTPRINT&quot; macro defined. Consequently, the caller may need to fall back to a non-aligned memory allocation (and open-code the alignment routine if the alignment is a requirement).</p>
<p>Before OpenSSL 4.0, the call to <b>OPENSSL_aligned_alloc()</b> did not have an explicit upper limit on the value of <i>alignment</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
