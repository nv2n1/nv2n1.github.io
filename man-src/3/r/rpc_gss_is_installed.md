---
title: "rpc_gss_is_installed(3)"
name: "rpc_gss_is_installed"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_is_installed/"
description: "rpc_gss_is_installed – Query for the presence of a security mechanism"
---

<p><code>rpc_gss_is_installed</code> – Query for the presence of a security mechanism</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
bool_t
rpc_gss_is_installed(const char *mech);</code></pre><h2>DESCRIPTION</h2>
<p>This function indicates whether the GSS_API mechanism named &quot;mech&quot; is installed and enabled.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>mech</dt> 
<dd>The name of a GSS_API mechanism. &quot;kerberos_v5&quot; is currently the only supported mechanism.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns <code>TRUE</code> if the named GSS_API mechanism is installed and enabled, <code>FALSE</code> otherwise.</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_is_installed</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
