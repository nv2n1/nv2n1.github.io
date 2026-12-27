---
title: "neon(3)"
name: "neon"
section: "3"
letter: "n"
url: "/docs/linux/man/3-neon/"
description: "neon – HTTP and WebDAV client library"
---

<p>neon – HTTP and WebDAV client library</p> <h2>DESCRIPTION</h2>
<p>neon is an HTTP and WebDAV client library. The major abstractions exposed are the HTTP <i>session</i>, created by <b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3); and the HTTP <i>request</i>, created by <b><a href="/docs/linux/man/3-ne_request_create/">ne_request_create</a></b>(3). HTTP authentication is handled transparently for server and proxy servers, see <b><a href="/docs/linux/man/3-ne_set_server_auth/">ne_set_server_auth</a></b>(3); complete SSL/TLS support is also included, see <b><a href="/docs/linux/man/3-ne_ssl_set_verify/">ne_ssl_set_verify</a></b>(3).</p> <h2>CONVENTIONS</h2>
<p>Some conventions are used throughout the neon API, to provide a consistent and simple interface; these are documented below.</p> <h3>Thread-safeness and global initialization</h3>
<p>neon itself is implemented to be thread-safe (avoiding any use of global state), but relies on the operating system providing a thread-safe resolver interface. Modern operating systems offer the thread-safe <b>getaddrinfo</b> interface, which neon supports; some others implement <b>gethostbyname</b> using thread-local storage.</p>
<p>To allow thread-safe use of SSL in the OpenSSL and GnuTLS libraries neon must be configured using the --enable-threadsafe-ssl; if this is done, locking callbacks will be registered by <b><a href="/docs/linux/man/3-ne_sock_init/">ne_sock_init</a></b>(3); note that care must be exercised if neon is used in conjunction with another library which uses OpenSSL or GnuTLS.</p>
<p>Some platforms and libraries used by neon require global initialization before use; notably:</p>

<p>•The SIGPIPE signal disposition must be set to <i>ignored</i> or otherwise handled to avoid process termination when writing to a socket which has been shutdown by the peer.</p>

<p>•OpenSSL and GnuTLS require global initialization to load shared lookup tables.</p>

<p>•The Win32 socket library requires initialization before use.</p>
<p>The <b><a href="/docs/linux/man/3-ne_sock_init/">ne_sock_init</a></b>(3) function should be called before any other use of neon to perform any necessary initialization needed for the particular platform. Applications wishing to perform all the necessary process-global initialization steps themselves may omit to call <b><a href="/docs/linux/man/3-ne_sock_init/">ne_sock_init</a></b>(3) (and <b><a href="/docs/linux/man/3-ne_sock_exit/">ne_sock_exit</a></b>(3)); neon neither checks whether these functions are called nor calls them itself.</p>
<p>For some applications and configurations it may be necessary to call <b><a href="/docs/linux/man/3-ne_i18n_init/">ne_i18n_init</a></b>(3) to initialize the support for internationalization in neon.</p> <h3>Asynchronous signal safety</h3>
<p>No function in neon is defined to be “async-signal safe” - that is, no function is safe to call from a signal handler. Any call into the neon library from a signal handler will have undefined behaviour - in other words, it may crash the process.</p> <h3>Functions using global state</h3>
<p>Any function in neon may modify the errno global variable as a side-effect. Except where explicitly documented, the value of errno is unspecified after any neon function call.</p>
<p>Other than in the use of errno, the only functions which use or modify process-global state in neon are as follows:</p>

<p>•<b><a href="/docs/linux/man/3-ne_sock_init/">ne_sock_init</a></b>(3), <b><a href="/docs/linux/man/3-ne_i18n_init/">ne_i18n_init</a></b>(3), and <b><a href="/docs/linux/man/3-ne_sock_exit/">ne_sock_exit</a></b>(3), as described above</p>

<p>•<b>ne_debug_init</b> and <b>ne_debug</b>, if enabled at compile time; for debugging output</p>

<p>•<b><a href="/docs/linux/man/3-ne_oom_callback/">ne_oom_callback</a></b>(3) for installing a process-global callback to be invoked on <b>malloc</b> failure</p> <h3>Namespaces</h3>
<p>To avoid possible collisions between names used for symbols and preprocessor macros by an application and the libraries it uses, it is good practice for each library to reserve a particular <i>namespace prefix</i>. An application which ensures it uses no names with these prefixes is then guaranteed to avoid such collisions.</p>
<p>The neon library reserves the use of the namespace prefixes ne_ and NE_. The libraries used by neon may also reserve certain namespaces; collisions between these libraries and a neon-based application will not be detected at compile time, since the underlying library interfaces are not exposed through the neon header files. Such collisions can only be detected at link time, when the linker attempts to resolve symbols. The following list documents some of the namespaces claimed by libraries used by neon; this list may be incomplete.</p>
<p>SSL, ssl, TLS, tls, ERR_, BIO_, d2i_, i2d_, ASN1_</p>
<p>Some of the many prefixes used by the OpenSSL library; little attempt has been made to keep exported symbols within any particular prefixes for this library.</p>
<p>gnutls_, gcry_, gpg_</p>
<p>Namespaces used by the GnuTLS library (and dependencies thereof)</p>
<p>XML_, Xml[A-Z]</p>
<p>Namespaces used by the expat library.</p>
<p>xml[A-Z], html[A-Z], docb[A-Z]</p>
<p>Namespaces used by the libxml2 library; a relatively small number of symbols are used without these prefixes.</p>
<p>inflate, deflate, crc32, compress, uncompress, adler32, zlib</p>
<p>Namespaces used by the zlib library; a relatively small number of symbols are used without these prefixes.</p>
<p>krb5, gss, GSS, asn1, decode_krb5, encode_krb5, profile, mit</p>
<p>Some of the prefixes used by the MIT GSSAPI library and dependencies thereof; a number of symbols lie outside these prefixes.</p>
<p>pakchois_</p>
<p>Namespace used by the pakchois library.</p>
<p>px_</p>
<p>Namespace used by the libproxy library.</p> <h3>Argument validation</h3>
<p>neon does not attempt to validate that the parameters passed to functions conform to the API (for instance, checking that pointer arguments are not NULL). Any use of the neon API which is not documented to produce a certain behaviour results is said to produce <i>undefined behaviour</i>; it is likely that neon will segfault under these conditions.</p> <h3>URI paths, WebDAV metadata</h3>
<p>The path strings passed to any function must be <i>URI-encoded</i> by the application; neon never performs any URI encoding or decoding internally. WebDAV property names and values must be valid UTF-8 encoded Unicode strings.</p> <h3>User interaction</h3>
<p>As a pure library interface, neon will never produce output on <b>stdout</b> or <b>stderr</b>; all user interaction is the responsibility of the application.</p> <h3>Memory handling</h3>
<p>neon does not attempt to cope gracefully with an out-of-memory situation; instead, by default, the <b>abort</b> function is called to immediately terminate the process. An application may register a custom function which will be called before <b>abort</b> in such a situation; see <b><a href="/docs/linux/man/3-ne_oom_callback/">ne_oom_callback</a></b>(3).</p> <h3>Callbacks and userdata</h3>
<p>Whenever a callback is registered, a userdata pointer is also used to allow the application to associate a context with the callback. The userdata is of type <b>void *</b>, allowing any pointer to be used.</p> <h3>Large File Support</h3>
<p>Since version 0.27.0, neon transparently uses the &quot;LFS transitional&quot; interfaces in functions which use file descriptors. This allows use of files larger than 2GiB on platforms with a native 32-bit off_t type, where LFS support is available.</p>
<p>Some neon interfaces use the ne_off_t type, which is defined to be either off_t or off64_t according to whether LFS support is detected at build time. neon does not use or require the -D_FILE_OFFSET_BITS=64 macro definition.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a>(3), <b><a href="/docs/linux/man/3-ne_oom_callback/">ne_oom_callback</a></b>(3), <b>https://notroj.github.io/neon/</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
