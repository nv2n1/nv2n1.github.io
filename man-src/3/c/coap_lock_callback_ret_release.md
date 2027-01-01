---
title: "coap_lock_callback_ret_release(3)"
name: "coap_lock_callback_ret_release"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_lock_callback_ret_release/"
description: "coap_lock_callback_ret_release – Work with CoAP thread safe locking"
---

<p>coap_locking, coap_lock_init, coap_lock_lock, coap_lock_unlock, coap_lock_check_locked, coap_lock_callback, coap_lock_callback_release, coap_lock_callback_ret, coap_lock_callback_ret_release, coap_lock_invert - Work with CoAP thread safe locking</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
void coap_lock_init(void);
void coap_lock_lock(coap_context_t *context, coap_code_t failed_statement);
void coap_lock_unlock(coap_context_t *context);
void coap_lock_check_locked(coap_context_t *context);
void coap_lock_callback(coap_context_t *context, coap_func_t callback_function);
void coap_lock_callback_ret(void *return_value, coap_context_t *context, coap_func_t callback_function, coap_code_t failed_statement);
void coap_lock_callback_release(coap_context_t *context, coap_func_t callback_function_, coap_code_t failed_statement);
void coap_lock_callback_ret_release(void *return_value, coap_context_t *context, coap_func_t callback_function, coap_code_t failed_statement);
void coap_lock_invert(coap_context_t *context, coap_func_t locking_function, coap_code_t failed_statement);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>This man page focuses on the locking support provided for making libcoap thread safe. Usage is internal to libcoap library.</p>
<p>The functions are actually macros which create different code depending on what levels of locking has been configured. Locking uses <b>coap_mutex_</b>() functions.</p>
<p>So, <i>failed_statement</i> is the C code to execute if the locking fails for any reason. This should only happen when <b>coap_cleanup</b>(3) has been called, or <b>coap_startup</b>(3) has not been called. This code should prevent execution of the following code that would have been under the lock protection and certainly not cause the corresponding <b>coap_lock_unlock</b>() function to be called.</p>
<p>Likewise, <i>callback_function</i> is the callback handler function with all of its parameters.</p>
<p>Several definitions can be defined with configure or cmake. These are</p>
<p>COAP_THREAD_SAFE If set, simply does locking at the appropriate places. If not set, then no locking takes place, the code is faster (no locking code), but not multi-thread access safe.</p>
<p>COAP_THREAD_RECURSIVE_CHECK If set, and COAP_THREAD_SAFE is set, checks that if a lock is locked, it reports that the same lock is being (re-)locked.</p>
<p>Currently, locking is only done at the <b>global_lock</b> level for the Public API functions where appropriate.</p>
<p>In principal, libcoap code internally should only unlock <b>global_lock</b> when waiting on a <b>select</b>() or equivalent, or when calling a request handler, and then lock up again on function return. Any other unlock - app call-back - lock needs to be carefully analyzed as to any potential issues being created by the app call-back if it calls any Public API, updating any data that is relied on after lock takes place.</p>
<p><b>coap_lock_callback</b>() (or <b>coap_lock_callback_ret</b>()) wrapper leaves the <b>global_lock</b> locked when calling app call-back, but allows the app call-back to call a Public API when in the locked state.</p>
<p><b>coap_lock_callback_release</b>() (or <b>coap_lock_callback_ret_release</b>()) unlocks <b>global_lock</b> when calling app call-back. The allows the app call-back to go off and do other slow/blocking activity. Any calls to a Public API then locks up <b>global_lock</b> before preceding.</p>
<p>Any libcoap code that runs with <b>global_lock</b> locked should not call a Public API, but call the _lkd equivalent (if available).</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_lock_init()</b></p>
<p>The <b>coap_lock_init</b>() function is used to initialize the <b>global_lock</b> lock structure.</p>
<p><b>Function: coap_lock_lock()</b></p>
<p>The <b>coap_lock_lock</b>() function is used to lock <b>global_lock</b> from multiple thread access. If the locking fails for any reason, then <i>failed_statement</i> will get executed.</p>
<p><b>Function: coap_lock_unlock()</b></p>
<p>The <b>coap_lock_unlock</b>() function is used to unlock <b>global_lock</b> so that another thread can access libcoap and the underlying structures.</p>
<p><b>Function: coap_lock_check_lock()</b></p>
<p>The <b>coap_lock_check_lock</b>() function is used to check the internal version (potentially has <i>_lkd</i> appended in the name) of a public AP is getting called with <b>global_lock</b> locked.</p>
<p><b>Function: coap_lock_callback()</b></p>
<p>The <b>coap_lock_callback</b>() function is used whenever a callback handler is getting called, instead of calling the function directly. The lock information in <b>global_lock</b> is updated so that if a public API is called from within the handler, recursive locking is enabled for that particular thread. On return from the callback, the lock in <b>global_lock</b> is suitably restored. <i>callback_function</i> is the callback handler to be called, along with all of the appropriate parameters.</p>
<p><b>Function: coap_lock_callback_ret()</b></p>
<p>The <b>coap_lock_callback_ret</b>() function is similar to <b>coap_lock_callback</b>(), but in addition, it updates the return value from the callback handler function in <i>return_value</i>.</p>
<p><b>Function: coap_lock_callback_release()</b></p>
<p>The <b>coap_lock_callback_release</b>() function is used whenever a callback handler is getting called, instead of calling the function directly. The lock information in <b>global_lock</b> is released so that if a public API is called from within the handler, it can do its own lock. The intent here is to reduce lock contention. On return from the callback, the lock in <b>global_lock</b> is re-locked, but if there is a failure in re-locking, <i>failed_statement</i> is executed. <i>callback_function</i> is the callback handler to be called, along with all of the appropriate parameters.</p>
<p><b>Function: coap_lock_callback_ret_release()</b></p>
<p>The <b>coap_lock_callback_ret_release</b>() function is similar to <b>coap_lock_callback_release</b>(), but in addition, it updates the return value from the callback handler function in <i>return_value</i>.</p>
<p><b>Function: coap_lock_invert()</b></p>
<p>The <b>coap_lock_invert</b>() function is used where there are other locking mechanisms external to libcoap and the locking order needs to be external lock, then libcoap code locked. <b>global_lock</b> already needs to be locked before calling <b>coap_lock_invert</b>(). If <b>coap_lock_invert</b>() is called, then <b>global_lock</b> will get unlocked, <i>locking_function</i> with all of its parameters called, and then <b>global_lock</b> re-locked. If for any reason locking fails, then <i>failed_statement</i> will get executed.</p> <h2>SEE ALSO</h2>
<p><b>coap_supported</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
