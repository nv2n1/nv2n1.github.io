---
title: "OSSL_THREAD_SUPPORT_FLAG_DEFAULT_SPAWN(3)"
name: "ossl_thread_support_flag_default_spawn"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_thread_support_flag_default_spawn/"
description: "CRYPTO_THREAD_run_once, CRYPTO_THREAD_lock_new, CRYPTO_THREAD_read_lock, CRYPTO_THREAD_write_lock, CRYPTO_THREAD_unlock, CRYPTO_THREAD_lock_free, CRYPTO_atomic_add, CRYPTO_atomic_add64, CRYPTO_atomic_and, CRYPTO_atomic_or, CRYPTO_atomic_load, CRYPTO_atomic_store, CRYPTO_atomic_load_int, CRYPTO_atomic_store_int, OSSL_set_max_threads, OSSL_get_max_threads, OSSL_get_thread_support_flags, OSSL_THREAD_SUPPORT_FLAG_THREAD_POOL, OSSL_THREAD_SUPPORT_FLAG_DEFAULT_SPAWN – OpenSSL thread support"
---

<p>CRYPTO_THREAD_run_once, CRYPTO_THREAD_lock_new, CRYPTO_THREAD_read_lock, CRYPTO_THREAD_write_lock, CRYPTO_THREAD_unlock, CRYPTO_THREAD_lock_free, CRYPTO_atomic_add, CRYPTO_atomic_add64, CRYPTO_atomic_and, CRYPTO_atomic_or, CRYPTO_atomic_load, CRYPTO_atomic_store, CRYPTO_atomic_load_int, CRYPTO_atomic_store_int, OSSL_set_max_threads, OSSL_get_max_threads, OSSL_get_thread_support_flags, OSSL_THREAD_SUPPORT_FLAG_THREAD_POOL, OSSL_THREAD_SUPPORT_FLAG_DEFAULT_SPAWN - OpenSSL thread support</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;
 CRYPTO_ONCE CRYPTO_ONCE_STATIC_INIT;
 int CRYPTO_THREAD_run_once(CRYPTO_ONCE *once, void (*init)(void));
 CRYPTO_RWLOCK *CRYPTO_THREAD_lock_new(void);
 int CRYPTO_THREAD_read_lock(CRYPTO_RWLOCK *lock);
 int CRYPTO_THREAD_write_lock(CRYPTO_RWLOCK *lock);
 int CRYPTO_THREAD_unlock(CRYPTO_RWLOCK *lock);
 void CRYPTO_THREAD_lock_free(CRYPTO_RWLOCK *lock);
 int CRYPTO_atomic_add(int *val, int amount, int *ret, CRYPTO_RWLOCK *lock);
 int CRYPTO_atomic_add64(uint64_t *val, uint64_t op, uint64_t *ret,
                         CRYPTO_RWLOCK *lock);
 int CRYPTO_atomic_and(uint64_t *val, uint64_t op, uint64_t *ret,
                       CRYPTO_RWLOCK *lock);
 int CRYPTO_atomic_or(uint64_t *val, uint64_t op, uint64_t *ret,
                      CRYPTO_RWLOCK *lock);
 int CRYPTO_atomic_load(uint64_t *val, uint64_t *ret, CRYPTO_RWLOCK *lock);
 int CRYPTO_atomic_store(uint64_t *dst, uint64_t val, CRYPTO_RWLOCK *lock);
 int CRYPTO_atomic_load_int(int *val, int *ret, CRYPTO_RWLOCK *lock);
 int CRYPTO_atomic_store_int(int *dst, int val, CRYPTO_RWLOCK *lock);
 int OSSL_set_max_threads(OSSL_LIB_CTX *ctx, uint64_t max_threads);
 uint64_t OSSL_get_max_threads(OSSL_LIB_CTX *ctx);
 uint32_t OSSL_get_thread_support_flags(void);
 #define OSSL_THREAD_SUPPORT_FLAG_THREAD_POOL
 #define OSSL_THREAD_SUPPORT_FLAG_DEFAULT_SPAWN</code></pre><h2>DESCRIPTION</h2>
<p>OpenSSL can be safely used in multi-threaded applications provided that support for the underlying OS threading API is built-in. Currently, OpenSSL supports the pthread and Windows APIs. OpenSSL can also be built without any multi-threading support, for example on platforms that don't provide any threading support or that provide a threading API that is not yet supported by OpenSSL.</p>
<p>The following multi-threading function are provided:</p>
<ul> <li><b>CRYPTO_THREAD_run_once()</b> can be used to perform one-time initialization. The <i>once</i> argument must be a pointer to a static object of type <b>CRYPTO_ONCE</b> that was statically initialized to the value <b>CRYPTO_ONCE_STATIC_INIT</b>. The <i>init</i> argument is a pointer to a function that performs the desired exactly once initialization. In particular, this can be used to allocate locks in a thread-safe manner, which can then be used with the locking functions below.</li> <li><b>CRYPTO_THREAD_lock_new()</b> allocates, initializes and returns a new read/write lock.</li> <li><b>CRYPTO_THREAD_read_lock()</b> locks the provided <i>lock</i> for reading.</li> <li><b>CRYPTO_THREAD_write_lock()</b> locks the provided <i>lock</i> for writing.</li> <li><b>CRYPTO_THREAD_unlock()</b> unlocks the previously locked <i>lock</i>.</li> <li><b>CRYPTO_THREAD_lock_free()</b> frees the provided <i>lock</i>. If the argument is NULL, nothing is done.</li> <li><b>CRYPTO_atomic_add()</b> atomically adds <i>amount</i> to <i>*val</i> and returns the result of the operation in <i>*ret</i>. <i>lock</i> will be locked, unless atomic operations are supported on the specific platform. Because of this, if a variable is modified by <b>CRYPTO_atomic_add()</b> then <b>CRYPTO_atomic_add()</b> must be the only way that the variable is modified. If atomic operations are not supported and <i>lock</i> is NULL, then the function will fail.</li> <li><b>CRYPTO_atomic_add64()</b> atomically adds <i>op</i> to <i>*val</i> and returns the result of the operation in <i>*ret</i>. <i>lock</i> will be locked, unless atomic operations are supported on the specific platform. Because of this, if a variable is modified by <b>CRYPTO_atomic_add64()</b> then <b>CRYPTO_atomic_add64()</b> must be the only way that the variable is modified. If atomic operations are not supported and <i>lock</i> is NULL, then the function will fail.</li> <li><b>CRYPTO_atomic_and()</b> performs an atomic bitwise and of <i>op</i> and <i>*val</i> and stores the result back in <i>*val</i>. It also returns the result of the operation in <i>*ret</i>. <i>lock</i> will be locked, unless atomic operations are supported on the specific platform. Because of this, if a variable is modified by <b>CRYPTO_atomic_and()</b> or read by <b>CRYPTO_atomic_load()</b> then <b>CRYPTO_atomic_and()</b> must be the only way that the variable is modified. If atomic operations are not supported and <i>lock</i> is NULL, then the function will fail.</li> <li><b>CRYPTO_atomic_or()</b> performs an atomic bitwise or of <i>op</i> and <i>*val</i> and stores the result back in <i>*val</i>. It also returns the result of the operation in <i>*ret</i>. <i>lock</i> will be locked, unless atomic operations are supported on the specific platform. Because of this, if a variable is modified by <b>CRYPTO_atomic_or()</b> or read by <b>CRYPTO_atomic_load()</b> then <b>CRYPTO_atomic_or()</b> must be the only way that the variable is modified. If atomic operations are not supported and <i>lock</i> is NULL, then the function will fail.</li> <li><b>CRYPTO_atomic_load()</b> atomically loads the contents of <i>*val</i> into <i>*ret</i>. <i>lock</i> will be locked, unless atomic operations are supported on the specific platform. Because of this, if a variable is modified by <b>CRYPTO_atomic_or()</b> or read by <b>CRYPTO_atomic_load()</b> then <b>CRYPTO_atomic_load()</b> must be the only way that the variable is read. If atomic operations are not supported and <i>lock</i> is NULL, then the function will fail.</li> <li><b>CRYPTO_atomic_store()</b> atomically stores the contents of <i>val</i> into <i>*dst</i>. <i>lock</i> will be locked, unless atomic operations are supported on the specific platform.</li> <li><b>CRYPTO_atomic_load_int()</b> works identically to <b>CRYPTO_atomic_load()</b> but operates on an <i>int</i> value instead of a <i>uint64_t</i> value.</li> <li><b>CRYPTO_atomic_store_int()</b> works identically to <b>CRYPTO_atomic_store()</b> but operates on an <i>int</i> value instead of a <i>uint64_t</i> value.</li> <li><b>OSSL_set_max_threads()</b> sets the maximum number of threads to be used by the thread pool. If the argument is 0, thread pooling is disabled. OpenSSL will not create any threads and existing threads in the thread pool will be torn down. The maximum thread count is a limit, not a target. Threads will not be spawned unless (and until) there is demand. Thread polling is disabled by default. To enable threading you must call <b>OSSL_set_max_threads()</b> explicitly. Under no circumstances is this done for you.</li> <li><b>OSSL_get_thread_support_flags()</b> determines what thread pool functionality OpenSSL is compiled with and is able to support in the current run time environment. <b>OSSL_THREAD_SUPPORT_FLAG_THREAD_POOL</b> indicates that the base thread pool functionality is available, and <b>OSSL_THREAD_SUPPORT_FLAG_DEFAULT_SPAWN</b> indicates that the default thread pool model is available. The default thread pool model is currently the only model available, therefore both of these flags must be set for thread pool functionality to be used.</li>
</ul> <h2>RETURN VALUES</h2>
<p><b>CRYPTO_THREAD_run_once()</b> returns 1 on success, or 0 on error.</p>
<p><b>CRYPTO_THREAD_lock_new()</b> returns the allocated lock, or NULL on error.</p>
<p><b>CRYPTO_THREAD_lock_free()</b> returns no value.</p>
<p><b>OSSL_set_max_threads()</b> returns 1 on success and 0 on failure. Returns failure if OpenSSL-managed thread pooling is not supported (for example, if it is not supported on the current platform, or because OpenSSL is not built with the necessary support).</p>
<p><b>OSSL_get_max_threads()</b> returns the maximum number of threads currently allowed to be used by the thread pool. If thread pooling is disabled or not available, returns 0.</p>
<p><b>OSSL_get_thread_support_flags()</b> returns zero or more <b>OSSL_THREAD_SUPPORT_FLAG</b> values.</p>
<p>The other functions return 1 on success, or 0 on error.</p> <h2>NOTES</h2>
<p>On Windows platforms the CRYPTO_THREAD_* types and functions in the <i>&lt;openssl/crypto.h&gt;</i> header are dependent on some of the types customarily made available by including <i>&lt;windows.h&gt;</i>. The application developer is likely to require control over when the latter is included, commonly as one of the first included headers. Therefore, it is defined as an application developer's responsibility to include <i>&lt;windows.h&gt;</i> prior to <i>&lt;openssl/crypto.h&gt;</i> where use of CRYPTO_THREAD_* types and functions is required.</p> <h2>EXAMPLES</h2>
<p>You can find out if OpenSSL was configured with thread support:</p>

<pre> #include &lt;openssl/opensslconf.h&gt;
 #if defined(OPENSSL_THREADS)
     /* thread support enabled */
 #else
     /* no thread support */
 #endif
</pre>
<p>This example safely initializes and uses a lock.</p>

<pre> #ifdef _WIN32
 # include &lt;windows.h&gt;
 #endif
 #include &lt;openssl/crypto.h&gt;
 static CRYPTO_ONCE once = CRYPTO_ONCE_STATIC_INIT;
 static CRYPTO_RWLOCK *lock;
 static void myinit(void)
 {
     lock = CRYPTO_THREAD_lock_new();
 }
 static int mylock(void)
 {
     if (!CRYPTO_THREAD_run_once(&amp;once, void init) || lock == NULL)
         return 0;
     return CRYPTO_THREAD_write_lock(lock);
 }
 static int myunlock(void)
 {
     return CRYPTO_THREAD_unlock(lock);
 }
 int serialized(void)
 {
     int ret = 0;
     if (!mylock()) {
        /* Do not unlock unless the lock was successfully acquired. */
        return 0;
     }
     /* Your code here, do not return without releasing the lock! */
     ret = ... ;
     myunlock();
     return ret;
 }
</pre>
<p>Finalization of locks is an advanced topic, not covered in this example. This can only be done at process exit or when a dynamically loaded library is no longer in use and is unloaded. The simplest solution is to just &quot;leak&quot; the lock in applications and not repeatedly load/unload shared libraries that allocate locks.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>openssl-threads</b>(7).</p> <h2>HISTORY</h2>
<p><b>CRYPTO_atomic_load_int()</b>, <b>OSSL_set_max_threads()</b>, <b>OSSL_get_max_threads()</b>, <b>OSSL_get_thread_support_flags()</b> were added in OpenSSL 3.2.</p>
<p><b>CRYPTO_atomic_store()</b>, <b>CRYPTO_atomic_add64()</b>, <b>CRYPTO_atomic_and()</b> were added in OpenSSL 3.4.</p>
<p><b>CRYPTO_atomic_store_int()</b> was added in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
