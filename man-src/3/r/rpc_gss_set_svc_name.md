---
title: "rpc_gss_set_svc_name(3)"
name: "rpc_gss_set_svc_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_set_svc_name/"
description: "rpc_gss_set_svc_name – Associate a GSS-API service principal with an RPC service"
---

<p><code>rpc_gss_set_svc_name</code> – Associate a GSS-API service principal with an RPC service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
bool_t
rpc_gss_set_svc_name(const char *principal, const char *mechanism, u_int req_time, u_int program, u_int version);</code></pre><h2>DESCRIPTION</h2>
<p>This function registers a service principal which will be used to authenticate RPCSEC_GSS security contexts for a given RPC program and version.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>principal</dt> 
<dd>A string representing the service principal in the form &quot;service@hostname&quot;</dd> 
<dt>mechanism</dt> 
<dd>The name of the security mechanism</dd> 
<dt>req_time</dt> 
<dd>The time in seconds that the service credentials should remain valid. See <a href="/docs/linux/man/3-gss_acquire_cred/">gss_acquire_cred</a>(3) for more details. principal.</dd> 
<dt>program</dt> 
<dd>RPC program number for this service</dd> 
<dt>version</dt> 
<dd>RPC program version for this service</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns <code>TRUE</code> if the service principal was registered or <code>FALSE</code> otherwise.</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_set_svc_name</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), <a href="/docs/linux/man/3-gss_acquire_cred/">gss_acquire_cred</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
