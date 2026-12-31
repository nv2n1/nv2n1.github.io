---

title: "getdns_context_set_context_update_callback(3)"
name: "getdns_context_set_context_update_callback"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_context_set_context_update_callback/"
description: "getdns_context_set_context_update_callback – get informed on getdns context updates"
---

<p><b>getdns_context_set_context_update_callback</b> -- get informed on getdns context updates</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_context_set_context_update_callback (getdns_context ** context,</p><pre><code>void (*cbfun)(getdns_context *context, getdns_context_code_t changed_item)</code></pre><h2>DESCRIPTION</h2>
<p>Changes to the context such as in response to system files that affect the contet (/etc/resolv.conf etc.) trigger a call to the callback function specified as <b>cbfun</b></p>

<p><i>context</i> a previously initialized context</p>

<p><i>cbfun</i> callback function to invoked when the specified context changes. If this argument is NULL then updates to the context will not invoke a callback.</p>
 <h2>RETURN VALUES</h2>
<p>Upon successful completion each of these functions return <b>GETDNS_RETURN_GOOD</b> , otherwise the following error values are returned:</p>

<p><b>GETDNS_RETURN_GENERIC_ERROR</b> memory allocation failed or some other untoward thing happened</p>

<p><b>GETDNS_RETURN_BAD_CONTEXT</b> if the context pointer is invalid</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3), <b><a href="/docs/linux/man/3-getdns_context_create/">getdns_context_create</a></b>(3), <b><a href="/docs/linux/man/3-getdns_context_set/">getdns_context_set</a></b>(3), <b><a href="/docs/linux/man/3-getdns_context_set_context_update_callback/">getdns_context_set_context_update_callback</a></b>(3),</p>
