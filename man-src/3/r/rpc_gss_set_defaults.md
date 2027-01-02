---
title: "rpc_gss_set_defaults(3)"
name: "rpc_gss_set_defaults"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_set_defaults/"
description: "rpc_gss_set_defaults – set service and quality of protection"
---

<p><code>rpc_gss_set_defaults</code> – set service and quality of protection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
bool_t
rpc_gss_set_defaults(AUTH *auth, rpc_gss_service_t service, const char *qop);</code></pre><h2>DESCRIPTION</h2>
<p>Set the service and quality of protection to be used for RPC requests. The new values apply for the rest of the lifetime of the context (unless changed again with this function).</p> <h2>PARAMETERS</h2>
<dl> 
<dt>service</dt> 
<dd>The service type to use for subsequent RPC requests</dd> 
<dt>qop</dt> 
<dd>The quality of protection to use or NULL for the default</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns <code>TRUE</code> if the values were set</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_set_defaults</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
