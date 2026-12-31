---

title: "getdns_cancel_callback(3)"
name: "getdns_cancel_callback"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_cancel_callback/"
description: "getdns_cancel_callback – cancel an outstanding asyn getdns request"
---

<p><b>getdns_cancel_callback</b> -- cancel an outstanding asyn getdns request</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_cancel_callback (getdns_context_t context,</p><pre><code>getdns_transaction_t *transaction_id)</code></pre><h2>DESCRIPTION</h2>
<p>To cancel an outstanding callback, use getdns_cancel_callback. This causes the API to call the callback with a callback_type of GETDNS_CALLBACK_CANCEL if the callback for this transaction_id has not already been called. The callback code for cancellation should clean up any memory related to the identified call, such as to deallocate the memory for the userarg. getdns_cancel_callback() may return immediately, even before the callback finishes its work and returns.</p>

<p><i>context</i> see getdns_context (3)</p>

<p><i>transaction_id</i> populated by the API and used to identify the callback (for example to getdns_cancel_callback), can be NULL, set to 0 if the function fails</p>
 <h2>RETURN VALUES</h2>
<p>Upon successful completion the functions return <b>GETDNS_RETURN_GOOD</b> , otherwise the following error values are returned:</p>

<p><b>GETDNS_RETURN_INVALID_PARAMETER</b> if context == NULL</p>
<p><b>GETDNS_RETURN_UNKNOWN_TRANSACTION</b> if the transaction_id that is unknown or belongs to a callback that has already been called</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>FILES</h2>
<p>/etc/hosts <br/> /etc/resolv.conf</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3), <b><a href="/docs/linux/man/3-getdns_context/">getdns_context</a></b>(3), <b><a href="/docs/linux/man/3-getdns_general/">getdns_general</a></b>(3), <b><a href="/docs/linux/man/3-getdns_hostname/">getdns_hostname</a></b>(3), <b><a href="/docs/linux/man/3-getdns_service/">getdns_service</a></b>(3),</p>
