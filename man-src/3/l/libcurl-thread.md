---
title: "libcurl-thread(3)"
name: "libcurl-thread"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcurl-thread/"
description: "libcurl-thread – libcurl thread safety"
---

<p>libcurl-thread – libcurl thread safety</p> <h2>Multi-threading with libcurl</h2>
<p>libcurl is thread-safe but has no internal thread synchronization. You may have to provide your own locking should you meet any of the thread safety exceptions below.</p> <h2>Handles</h2>
<p>You must <b>never</b> share the same handle in multiple threads. You can pass the handles around among threads, but you must never use a single handle from more than one thread at any given time.</p> <h2>Shared objects</h2>
<p>You can share certain data between multiple handles by using the share interface but you must provide your own locking and set <i><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a>(3)</i> CURLSHOPT_LOCKFUNC and CURLSHOPT_UNLOCKFUNC.</p>
<p>Note that some items are specifically documented as not thread-safe in the share API (the connection pool and HSTS cache for example).</p> <h2>TLS</h2>
<p>All current TLS libraries libcurl supports are thread-safe.</p>
<dl> 
<dt>OpenSSL</dt> 
<dd>OpenSSL 1.1.0+ can be safely used in multi-threaded applications provided that support for the underlying OS threading API is built-in. For older versions of OpenSSL, the user must set mutex callbacks. <p>libcurl may not be able to fully clean up after multi-threaded OpenSSL depending on how OpenSSL was built and loaded as a library. It is possible in some rare circumstances a memory leak could occur unless you implement your own OpenSSL thread cleanup.</p> <p>For example, on Windows if both libcurl and OpenSSL are linked statically to a DLL or application then OpenSSL may leak memory unless the DLL or application calls OPENSSL_thread_stop() before each thread terminates. If OpenSSL is built as a DLL then it does this cleanup automatically and there is no leak. If libcurl is built as a DLL and OpenSSL is linked statically to it then libcurl does this cleanup automatically and there is no leak (added in libcurl 8.8.0).</p> <p>Please review the OpenSSL documentation for a full list of circumstances: https://docs.openssl.org/3.0/man3/OPENSSL_init_crypto/#notes</p> </dd> 
<dt>mbedTLS</dt> 
<dd>mbedTLS can be used safely in a multi-threaded environment provided that mbedTLS is compiled with MBEDTLS_THREADING_C enabled. <p>https://mbed-tls.readthedocs.io/en/latest/kb/development/thread-safety-and-multi-threading</p> </dd>
</dl> <h2>Signals</h2>
<p>Signals are used for timing out name resolves (during DNS lookup) - when built without using either the c-ares or threaded resolver backends. On systems that have a signal concept.</p>
<p>When using multiple threads you should set the <i><a href="/docs/linux/man/3-curlopt_nosignal/">CURLOPT_NOSIGNAL</a>(3)</i> option to 1L for all handles. Everything works fine except that timeouts cannot be honored during DNS lookups - which you can work around by building libcurl with c-ares or threaded-resolver support. c-ares is a library that provides asynchronous name resolves. On some platforms, libcurl cannot function properly multi-threaded unless the <i><a href="/docs/linux/man/3-curlopt_nosignal/">CURLOPT_NOSIGNAL</a>(3)</i> option is set.</p>
<p>When <i><a href="/docs/linux/man/3-curlopt_nosignal/">CURLOPT_NOSIGNAL</a>(3)</i> is set to 1L, your application needs to deal with the risk of a SIGPIPE (that at least the OpenSSL backend can trigger). Note that setting <i><a href="/docs/linux/man/3-curlopt_nosignal/">CURLOPT_NOSIGNAL</a>(3)</i> to 0L does not work in a threaded situation as there is a race condition where libcurl risks restoring the former signal handler while another thread should still ignore it.</p> <h2>Name resolving</h2>
<p>The <b>gethostbyname</b> or <b>getaddrinfo</b> and other name resolving system calls used by libcurl are provided by your operating system and must be thread-safe. It is important that libcurl can find and use thread-safe versions of these and other system calls, as otherwise it cannot function fully thread-safe. Some operating systems are known to have faulty thread implementations. We have previously received problem reports on *BSD (at least in the past, they may be working fine these days). Some operating systems that are known to have solid and working thread support are Linux, Solaris and Windows.</p> <h2>curl_global_* functions</h2>
<p>These functions are thread-safe since libcurl 7.84.0 if <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> has the <b>CURL_VERSION_THREADSAFE</b> feature bit set (most platforms).</p>
<p>If these functions are not thread-safe and you are using libcurl with multiple threads it is especially important that before use you call <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i> or <i><a href="/docs/linux/man/3-curl_global_init_mem/">curl_global_init_mem</a>(3)</i> to explicitly initialize the library and its dependents, rather than rely on the &quot;lazy&quot; fail-safe initialization that takes place the first time <i><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a>(3)</i> is called. For an in-depth explanation refer to <i><a href="/docs/linux/man/3-libcurl/">libcurl</a>(3)</i> section <b>GLOBAL CONSTANTS</b>.</p> <h2>Memory functions</h2>
<p>These functions, provided either by your operating system or your own replacements, must be thread-safe. You can use <i><a href="/docs/linux/man/3-curl_global_init_mem/">curl_global_init_mem</a>(3)</i> to set your own replacement memory functions.</p> <h2>Non-safe functions</h2>
<p><i><a href="/docs/linux/man/3-curlopt_dns_use_global_cache/">CURLOPT_DNS_USE_GLOBAL_CACHE</a>(3)</i> is not thread-safe.</p>
<p><i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> is not thread-safe before libcurl initialization.</p> <h2>SEE ALSO</h2>
<p><b>libcurl-security</b>(3)</p>
