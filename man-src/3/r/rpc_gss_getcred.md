---
title: "rpc_gss_getcred(3)"
name: "rpc_gss_getcred"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_getcred/"
description: "rpc_gss_getcred – Get authorization information for an RPC request"
---

<p><code>rpc_gss_getcred</code> – Get authorization information for an RPC request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
AUTH *
rpc_gss_getcred(struct svc_req *req, rpc_gss_rawcred_t **rcred, rpc_gss_ucred_t **ucred, void **cookie);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the RPCSEC_GSS authenticated credentials associated with an RPC request.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>req</dt> 
<dd>The RPC request to query</dd> 
<dt>rcred</dt> 
<dd>If non-null, <var>*rcred</var> is set to point at the raw credentials for this request</dd> 
<dt>ucred</dt> 
<dd>If non-null, <var>*ucred</var> is set to point at the corresponding unix credentials</dd> 
<dt>cookie</dt> 
<dd>If non-null, <var>*cookie</var> is set to the cookie value returned by a callback function registered with <code>rpc_gss_set_callback</code>()</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns <code>TRUE</code> if successful, <code>FALSE</code> otherwise.</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_getcred</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpc_gss_set_callback(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
