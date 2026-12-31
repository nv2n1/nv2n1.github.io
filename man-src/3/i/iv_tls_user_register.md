---

title: "iv_tls_user_register(3)"
name: "iv_tls_user_register"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_tls_user_register/"
description: "iv_tls_user_register, iv_tls_user_ptr – thread-local storage handling for ivykis modules"
---

<p>iv_tls_user_register, iv_tls_user_ptr – thread-local storage handling for ivykis modules</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv_tls.h&gt;
struct iv_tls_user {
        size_t          sizeof_state;
        void            (*init_thread)(void *st);
        void            (*deinit_thread)(void *st);
};
void iv_tls_user_register(struct iv_tls_user *tu);
void *iv_tls_user_ptr(const struct iv_tls_user *tu);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iv_tls</b> interface provides thread-local storage handling to <b>ivykis</b> modules.</p>
<p>An ivykis module can arrange for an amount of memory to be allocated for its use in each ivykis thread by calling <b>iv_tls_user_register.</b> This must be done before any calls to <b>iv_init</b> have been made in this process, and is typically done from a module initialization function marked as a constructor function.</p>
<p>The <b>-&gt;sizeof_state</b> member of the passed-in structure indicates how many bytes of memory the module wants allocated for its use in every ivykis thread.</p>
<p>When a thread calls <b>iv_init,</b> <b>-&gt;sizeof_state</b> bytes of memory will be allocated for use by this module in that thread, and initialised to zero. A pointer to this memory area can be obtained by calling <b>iv_tls_user_ptr</b> (which returns NULL in non-ivykis threads).</p>
<p>If the specified <b>-&gt;init_thread</b> function pointer is not NULL, it will be invoked at the end of <b>iv_init,</b> with its argument pointing to this thread's memory area allocation for this module.</p>
<p>If <b>-&gt;deinit_thread</b> is not NULL, it will be invoked at the start of <b>iv_deinit,</b> or if the thread fails to call <b>iv_deinit</b> before terminating, at thread termination time. The argument passed into <b>-&gt;deinit_thread</b> is the same as for <b>-&gt;init_thread.</b></p>
<p>It is permitted to call any ivykis API functions from the <b>-&gt;init_thread</b> and <b>-&gt;deinit_thread</b> callbacks.</p>
<p>There is no explicit serialization on calls to <b>-&gt;init_thread</b> and <b>-&gt;deinit_thread.</b></p>
<p>Care must be taken when calling <b>iv_tls_user_ptr</b> from a signal handler, as there is a time window where it will return a non-NULL value before <b>-&gt;init_thread</b> or after <b>-&gt;deinit_thread</b> have been called.</p>
<p>Use of <b>iv_tls</b> for managing thread-local state is preferred over direct use of the <b>__thread</b> keyword, as not all platforms that ivykis runs on provide the <b>__thread</b> keyword.</p>
<p>Use of <b>iv_tls</b> for managing thread-local state is preferred over direct use of the <b>pthread_key_create</b> and <b>pthread_setspecific</b> APIs, as <b>iv_tls</b> provides a thread init hook as well as a destructor hook, and properly sequences <b>-&gt;init_thread</b> and <b>-&gt;deinit_thread</b> calls with core ivykis initialization and cleanup.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iv_init/">iv_init</a></b>(3)</p>
