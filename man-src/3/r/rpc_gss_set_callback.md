---
title: "rpc_gss_set_callback(3)"
name: "rpc_gss_set_callback"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_set_callback/"
description: "rpc_gss_set_callback – Register a security context creation callback"
---

<p><code>rpc_gss_set_callback</code> – Register a security context creation callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
bool_t
(*callback)(struct svc_req *req, gss_cred_id_t deleg, gss_ctx_id_t gss_context, rpc_gss_lock_t *lock, void **cookie);
bool_t
rpc_gss_set_callback(rpc_gss_callback_t *cb);</code></pre><h2>DESCRIPTION</h2>
<p>Register a function which will be called when new security contexts are created on a server. This function will be called on the first RPC request which uses that context and has the opportunity of rejecting the request (for instance after matching the request credentials to an access control list). To accept the new security context, the callback should return <code>TRUE</code>, otherwise <code>FALSE</code>. If the callback accepts a context, it becomes responsible for the lifetime of the delegated client credentials (if any).</p>
<p>It is also possible to 'lock' the values of service and quality of protection used by the context. If a context is locked, any subsequent requests which use different values for service and quality of protection will be rejected.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>cb</dt> 
<dd>A structure containing the RPC program and version for this callback and a function which will be called when new contexts are created for the given RPC program and version</dd> 
<dt>req</dt> 
<dd>The RPC request using the new context</dd> 
<dt>deleg</dt> 
<dd>GSS-API delegated credentials (if any)</dd> 
<dt>gss_context</dt> 
<dd>The GSS-API context</dd> 
<dt>lock</dt> 
<dd>A structure used to enforce a particular QOP and service. Set <var>lock-&gt;locked</var> to <code>TRUE</code> to lock the service and QOP values</dd> 
<dt>cookie</dt> 
<dd>The callback function may set <var>*cookie</var> to any pointer sized value. This value can be accessed during the lifetime of the context via <code>rpc_gss_getcred</code>().</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns <code>TRUE</code> if the callback was registered successfully or <code>FALSE</code> otherwise</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_set_callback</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpc_gss_getcred(3) rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p> <h2>BUGS</h2>
<p>There is no mechanism for informing a server when a security context has been deleted. This makes it difficult to allocate resources (e.g. to return via the callback's <var>cookie</var> argument).</p>
