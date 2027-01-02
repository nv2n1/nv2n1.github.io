---
title: "rpc_gss_get_principal_name(3)"
name: "rpc_gss_get_principal_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_get_principal_name/"
description: "rpc_gss_get_principal_name – Get a principal name"
---

<p><code>rpc_gss_get_principal_name</code> – Get a principal name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
bool_t
rpc_gss_get_principal_name(rpc_gss_principal_t *principal, const char *mech, const char *name, const char *node, const char *domain);</code></pre><h2>DESCRIPTION</h2>
<p>This function can be used to generate a client principal name from various strings.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>principal</dt> 
<dd>If the principal is created successfully, <var>*principal</var> will be set to point at the new principal in GSS-API exported name form</dd> 
<dt>mech</dt> 
<dd>The name of the mechanism for this principal</dd> 
<dt>name</dt> 
<dd>The name part of the principal</dd> 
<dt>node</dt> 
<dd>If non-null, the hostname or instance part of the principal</dd> 
<dt>domain</dt> 
<dd>If non-null, the domain or realm part of the principal</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns <code>TRUE</code> if the principal was created or <code>FALSE</code> otherwise</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_get_principal_name</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), <a href="/docs/linux/man/3-gss_export_name/">gss_export_name</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
