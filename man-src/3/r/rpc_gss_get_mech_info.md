---
title: "rpc_gss_get_mech_info(3)"
name: "rpc_gss_get_mech_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_get_mech_info/"
description: "rpc_gss_get_mech_info – Get Quality of Protection information for a security mechanism"
---

<p><code>rpc_gss_get_mech_info</code> – Get Quality of Protection information for a security mechanism</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
const char **
rpc_gss_get_mech_info(const char *mech, rpc_gss_service_t *service);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the list of QOP names supported by the GSS_API mechanism named &quot;mech&quot;.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>mech</dt> 
<dd>The name of a GSS_API mechanism. &quot;kerberos_v5&quot; is currently the only supported mechanism.</dd> 
<dt>service</dt> 
<dd>Buffer in which maximum service type is planted</dd>
</dl> <h2>RETURN VALUES</h2>
<p>If the named GSS_API mechanism is recognized, a list of the supported Qualities of Protection is returned. The maximum supported service type for the mechanism is returned in <var>*service</var>. Otherwise <code>NULL</code> is returned.</p>
<p>Note: The returned QOP list is statically allocated memory. The caller must not free this array.</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_get_mech_info</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
