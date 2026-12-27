---
title: "OPENSSL_INIT_set_config_file_flags(3)"
name: "openssl_init_set_config_file_flags"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_init_set_config_file_flags/"
description: "OPENSSL_INIT_new, OPENSSL_INIT_set_config_filename, OPENSSL_INIT_set_config_appname, OPENSSL_INIT_set_config_file_flags, OPENSSL_INIT_free, OPENSSL_init_crypto, OPENSSL_cleanup, OPENSSL_thread_stop_ex, OPENSSL_thread_stop – OpenSSL initialisation and deinitialisation functions"
---

<p>OPENSSL_INIT_new, OPENSSL_INIT_set_config_filename, OPENSSL_INIT_set_config_appname, OPENSSL_INIT_set_config_file_flags, OPENSSL_INIT_free, OPENSSL_init_crypto, OPENSSL_cleanup, OPENSSL_thread_stop_ex, OPENSSL_thread_stop - OpenSSL initialisation and deinitialisation functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;
 void OPENSSL_cleanup(void);
 int OPENSSL_init_crypto(uint64_t opts, const OPENSSL_INIT_SETTINGS *settings);
 void OPENSSL_thread_stop_ex(OSSL_LIB_CTX *ctx);
 void OPENSSL_thread_stop(void);
 OPENSSL_INIT_SETTINGS *OPENSSL_INIT_new(void);
 int OPENSSL_INIT_set_config_filename(OPENSSL_INIT_SETTINGS *init,
                                      const char* filename);
 int OPENSSL_INIT_set_config_file_flags(OPENSSL_INIT_SETTINGS *init,
                                        unsigned long flags);
 int OPENSSL_INIT_set_config_appname(OPENSSL_INIT_SETTINGS *init,
                                     const char* name);
 void OPENSSL_INIT_free(OPENSSL_INIT_SETTINGS *init);</code></pre><h2>DESCRIPTION</h2>
<p>During normal operation OpenSSL (libcrypto) will allocate various resources at start up that must, subsequently, be freed on close down of the library. Additionally some resources are allocated on a per thread basis (if the application is multi-threaded), and these resources must be freed prior to the thread closing.</p>
<p>As of version 1.1.0 OpenSSL will automatically allocate all resources that it needs so no explicit initialisation is required.</p>
<p>However, there may be situations when explicit initialisation is desirable or needed, for example when some nondefault initialisation is required. The function <b>OPENSSL_init_crypto()</b> can be used for this purpose for libcrypto (see also <b>OPENSSL_init_ssl</b>(3) for the libssl equivalent).</p>
<p>Numerous internal OpenSSL functions call <b>OPENSSL_init_crypto()</b>. Therefore, in order to perform nondefault initialisation, <b>OPENSSL_init_crypto()</b> MUST be called by application code prior to any other OpenSSL function calls.</p>
<p>The <b>opts</b> parameter specifies which aspects of libcrypto should be initialised. Valid options are:</p>
<dl> 
<dt>OPENSSL_INIT_NO_LOAD_CRYPTO_STRINGS</dt> 
<dd>Suppress automatic loading of the libcrypto error strings. This option is not a default option. Once selected subsequent calls to <b>OPENSSL_init_crypto()</b> with the option <b>OPENSSL_INIT_LOAD_CRYPTO_STRINGS</b> will be ignored.</dd> 
<dt>OPENSSL_INIT_LOAD_CRYPTO_STRINGS</dt> 
<dd>Automatic loading of the libcrypto error strings. With this option the library will automatically load the libcrypto error strings. This option is a default option. Once selected subsequent calls to <b>OPENSSL_init_crypto()</b> with the option <b>OPENSSL_INIT_NO_LOAD_CRYPTO_STRINGS</b> will be ignored.</dd> 
<dt>OPENSSL_INIT_ADD_ALL_CIPHERS</dt> 
<dd>With this option the library will automatically load and make available all libcrypto ciphers. This option is a default option. Once selected subsequent calls to <b>OPENSSL_init_crypto()</b> with the option <b>OPENSSL_INIT_NO_ADD_ALL_CIPHERS</b> will be ignored.</dd> 
<dt>OPENSSL_INIT_ADD_ALL_DIGESTS</dt> 
<dd>With this option the library will automatically load and make available all libcrypto digests. This option is a default option. Once selected subsequent calls to <b>OPENSSL_init_crypto()</b> with the option <b>OPENSSL_INIT_NO_ADD_ALL_DIGESTS</b> will be ignored.</dd> 
<dt>OPENSSL_INIT_NO_ADD_ALL_CIPHERS</dt> 
<dd>With this option the library will suppress automatic loading of libcrypto ciphers. This option is not a default option. Once selected subsequent calls to <b>OPENSSL_init_crypto()</b> with the option <b>OPENSSL_INIT_ADD_ALL_CIPHERS</b> will be ignored.</dd> 
<dt>OPENSSL_INIT_NO_ADD_ALL_DIGESTS</dt> 
<dd>With this option the library will suppress automatic loading of libcrypto digests. This option is not a default option. Once selected subsequent calls to <b>OPENSSL_init_crypto()</b> with the option <b>OPENSSL_INIT_ADD_ALL_DIGESTS</b> will be ignored.</dd> 
<dt>OPENSSL_INIT_LOAD_CONFIG</dt> 
<dd>With this option an OpenSSL configuration file will be automatically loaded and used by calling <b>OPENSSL_config()</b>. This is a default option. Note that in OpenSSL 1.1.1 this was the default for libssl but not for libcrypto (see <b>OPENSSL_init_ssl</b>(3) for further details about libssl initialisation). In OpenSSL 1.1.0 this was a nondefault option for both libssl and libcrypto. See the description of <b>OPENSSL_INIT_new()</b>, below.</dd> 
<dt>OPENSSL_INIT_NO_LOAD_CONFIG</dt> 
<dd>With this option the loading of OpenSSL configuration files will be suppressed. It is the equivalent of calling <b>OPENSSL_no_config()</b>. This is not a default option.</dd> 
<dt>OPENSSL_INIT_ASYNC</dt> 
<dd>With this option the library with automatically initialise the libcrypto async sub-library (see <b>ASYNC_start_job</b>(3)). This is a default option.</dd> 
<dt>OPENSSL_INIT_ATFORK</dt> 
<dd>With this option the library will register its fork handlers. See <b>OPENSSL_fork_prepare</b>(3) for details.</dd> 
<dt>OPENSSL_INIT_NO_ATEXIT</dt> 
<dd>The option has no effect in 4.0 and later.</dd>
</dl>
<p>Multiple options may be combined together in a single call to <b>OPENSSL_init_crypto()</b>. For example:</p>

<pre> OPENSSL_init_crypto(OPENSSL_INIT_NO_ADD_ALL_CIPHERS
                     | OPENSSL_INIT_NO_ADD_ALL_DIGESTS, NULL);
</pre>
<p>The <b>OPENSSL_cleanup()</b> function requests deinitialization of OpenSSL (both libcrypto and libssl). OpenSSL installs a global destructor function at initialization time if the toolchain supports this. This destructor is run after exit and after subordinate library destructors have run. By default the destructor does nothing. If deinitialization has been requested by a call to <b>OPENSSL_cleanup()</b>, then the destructor frees all global resources allocated by OpenSSL.</p>
<p>If the toolchain building OpenSSL does not support a global destructor, by default OPENSSL_cleanup will do nothing, as this is the safest option, allowing the operating system to then reap all library resources on process exit. Note, this may, on some leak detection tools (like valgrind) result in reports that indicate reachable memory remains on exit in certain configurations. As these are not formally leaks, it is recommended that reachable memory reports be suppressed when running such tools.</p>
<p>If OpenSSL is compiled with the compile time option of DO_NOT_SKIP_OPENSSL_CLEANUP <b>OPENSSL_cleanup()</b> will deinitialize the library immediately when called. This is not normally recommended unless you are certain that the global resources will not be used by something after the point at which <b>OPENSSL_cleanup()</b> is called.</p>
<p>Once <b>OPENSSL_cleanup()</b> has been called the library cannot be reinitialised. Attempts to call <b>OPENSSL_init_crypto()</b> will fail and an ERR_R_INIT_FAIL error will be added to the error stack. Note that because initialisation has failed OpenSSL error strings will not be available, only an error code. This code can be put through the openssl errstr command line application to produce a human readable error (see <b>openssl-errstr</b>(1)).</p>
<p>The <b>OPENSSL_thread_stop_ex()</b> function deallocates resources associated with the current thread for the given OSSL_LIB_CTX <b>ctx</b>. The <b>ctx</b> parameter can be NULL in which case the default OSSL_LIB_CTX is used.</p>
<p>Typically, this function will be called automatically by the library when the thread exits as long as the OSSL_LIB_CTX has not been freed before the thread exits. If <b>OSSL_LIB_CTX_free()</b> is called OPENSSL_thread_stop_ex will be called automatically for the current thread (but not any other threads that may have used this OSSL_LIB_CTX).</p>
<p>OPENSSL_thread_stop_ex should be called on all threads that will exit after the OSSL_LIB_CTX is freed. Typically this is not necessary for the default OSSL_LIB_CTX (because all resources are cleaned up on library exit) except if thread local resources should be freed before library exit, or under the circumstances described in the NOTES section below.</p>
<p><b>OPENSSL_thread_stop()</b> is the same as <b>OPENSSL_thread_stop_ex()</b> except that the default OSSL_LIB_CTX is always used.</p>
<p>The <b>OPENSSL_INIT_LOAD_CONFIG</b> flag will load a configuration file, as with <b>CONF_modules_load_file</b>(3) with, by default, NULL filename and application name and the <b>CONF_MFLAGS_IGNORE_MISSING_FILE</b>, <b>CONF_MFLAGS_IGNORE_RETURN_CODES</b> and <b>CONF_MFLAGS_DEFAULT_SECTION</b> flags. The filename, application name, and flags can be customized by providing a non-null <b>OPENSSL_INIT_SETTINGS</b> object. The object can be allocated via <b>OPENSSL_INIT_new()</b>. The <b>OPENSSL_INIT_set_config_filename()</b> function can be used to specify a nondefault filename, which is copied and need not refer to persistent storage. Similarly, <b>OPENSSL_INIT_set_config_appname()</b> can be used to specify a nondefault application name. Finally, OPENSSL_INIT_set_file_flags can be used to specify nondefault flags. If the <b>CONF_MFLAGS_IGNORE_RETURN_CODES</b> flag is not included, any errors in the configuration file will cause an error return from <b>OPENSSL_init_crypto</b> or indirectly <b>OPENSSL_init_ssl</b>(3). The object can be released with <b>OPENSSL_INIT_free()</b> when done. If the argument to <b>OPENSSL_INIT_free()</b> is NULL, nothing is done.</p> <h2>NOTES</h2>
<p>Resources local to a thread are deallocated automatically when the thread exits (e.g. in a pthreads environment, when <b>pthread_exit()</b> is called). On Windows platforms this is done in response to a DLL_THREAD_DETACH message being sent to the libcrypto32.dll entry point. Some windows functions may cause threads to exit without sending this message (for example <b>ExitProcess()</b>). If the application uses such functions, then the application must free up OpenSSL resources directly via a call to <b>OPENSSL_thread_stop()</b> on each thread. Similarly this message will also not be sent if OpenSSL is linked statically, and therefore applications using static linking should also call <b>OPENSSL_thread_stop()</b> on each thread. Additionally if OpenSSL is loaded dynamically via <b>LoadLibrary()</b> and the threads are not destroyed until after <b>FreeLibrary()</b> is called then each thread should call <b>OPENSSL_thread_stop()</b> prior to the <b>FreeLibrary()</b> call.</p>
<p>On Linux/Unix where OpenSSL has been loaded via <b>dlopen()</b> and the application is multi-threaded and if <b>dlclose()</b> is subsequently called prior to the threads being destroyed then OpenSSL will not be able to deallocate resources associated with those threads. The application should either call <b>OPENSSL_thread_stop()</b> on each thread prior to the <b>dlclose()</b> call, or alternatively the original <b>dlopen()</b> call should use the RTLD_NODELETE flag (where available on the platform).</p>
<p>Thread cleanup does not unwind an OpenSSL function interrupted by cancellation or thread exit; see <b>openssl-threads</b>(7).</p> <h2>RETURN VALUES</h2>
<p>The functions OPENSSL_init_crypto, and <b>OPENSSL_INIT_set_config_appname()</b> return 1 on success or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>OPENSSL_init_ssl</b>(3), <b>openssl-threads</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>OPENSSL_init_crypto()</b>, <b>OPENSSL_cleanup()</b> <b>OPENSSL_thread_stop()</b>, <b>OPENSSL_INIT_new()</b>, <b>OPENSSL_INIT_set_config_appname()</b> and <b>OPENSSL_INIT_free()</b> functions were added in OpenSSL 1.1.0.</p>
<p><b>OPENSSL_INIT_ENGINE_RDRAND</b>, <b>OPENSSL_INIT_ENGINE_DYNAMIC</b>, <b>OPENSSL_INIT_ENGINE_OPENSSL</b>, <b>OPENSSL_INIT_ENGINE_CRYPTODEV</b>, <b>OPENSSL_INIT_ENGINE_CAPI</b>, <b>OPENSSL_INIT_ENGINE_PADLOCK</b>, <b>OPENSSL_INIT_ENGINE_AFALG</b> <b>OPENSSL_init_crypto()</b> <i>opts</i> were removed in OpenSSL 4.0.</p>
<p><b>OPENSSL_INIT_ENGINE_ALL_BUILTIN</b> is defined to 0 since OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
