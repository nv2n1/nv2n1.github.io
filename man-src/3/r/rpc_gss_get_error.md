---
title: "rpc_gss_get_error(3)"
name: "rpc_gss_get_error"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_get_error/"
description: "rpc_gss_get_error – Get error details"
---

<p><code>rpc_gss_get_error</code> – Get error details</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
void
rpc_gss_get_error(rpc_gss_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>Get details of the last RPCSEC_GSS error.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>error</dt> 
<dd>A pointer to a structure where the error details will be returned</dd>
</dl> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_get_error</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
