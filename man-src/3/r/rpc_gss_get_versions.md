---
title: "rpc_gss_get_versions(3)"
name: "rpc_gss_get_versions"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_get_versions/"
description: "rpc_gss_get_versions – Get supported protocol version"
---

<p><code>rpc_gss_get_versions</code> – Get supported protocol version</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
bool_t
rpc_gss_get_versions(u_int *vers_hi, u_int *vers_lo);</code></pre><h2>DESCRIPTION</h2>
<p>Return the highest and lowest supported versions of the RPCSEC_GSS protocol.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>vers_hi</dt> 
<dd>The value of <var>*vers_hi</var> is set to the highest supported protocol version</dd> 
<dt>vers_lo</dt> 
<dd>The value of <var>*vers_lo</var> is set to the lowest supported protocol version</dd>
</dl> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_get_versions</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
