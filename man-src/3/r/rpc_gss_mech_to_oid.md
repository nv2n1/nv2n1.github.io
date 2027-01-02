---
title: "rpc_gss_mech_to_oid(3)"
name: "rpc_gss_mech_to_oid"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_mech_to_oid/"
description: "rpc_gss_mech_to_oid – Convert a mechanism name to a GSS-API oid"
---

<p><code>rpc_gss_mech_to_oid</code> – Convert a mechanism name to a GSS-API oid</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
bool_t
rpc_gss_mech_to_oid(const char *mech, gss_OID *oid_ret);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the GSS OID associated with the GSS_API mechanism &quot;mech&quot;.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>mech</dt> 
<dd>The name of a GSS_API mechanism. &quot;kerberos_v5&quot; is currently the only supported mechanism.</dd> 
<dt>oid_ret</dt> 
<dd>Buffer in which to place the returned OID</dd>
</dl> <h2>RETURN VALUES</h2>
<p>If the GSS_API mechanism name is recognized, <code>TRUE</code> is returned. The corresponding GSS-API oid is returned in <var>*oid_ret</var>. Otherwise <code>FALSE</code> is returned and <var>*oid_ret</var> is left untouched.</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_mech_to_oid</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
