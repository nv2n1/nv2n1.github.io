---
title: "rpc_gss_qop_to_num(3)"
name: "rpc_gss_qop_to_num"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_qop_to_num/"
description: "rpc_gss_qop_to_num – Convert a Quality of Protection name to number"
---

<p><code>rpc_gss_qop_to_num</code> – Convert a Quality of Protection name to number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
bool_t
rpc_gss_qop_to_num(const char *qop, const char *mech, u_int *num_ret);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the numeric QOP value associated with the GSS_API QOP &quot;qop&quot; and mechanism &quot;mech.&quot;</p> <h2>PARAMETERS</h2>
<dl> 
<dt>qop</dt> 
<dd>The name of Quality of Protection associated with the GSS_API mechanism &quot;mech&quot;. &quot;GSS_C_QOP_DEFAULT&quot; is currently the only supported QOP.</dd> 
<dt>mech</dt> 
<dd>The name of a GSS_API mechanism. &quot;kerberos_v5&quot; is currently the only supported mechanism.</dd> 
<dt>number_ret</dt> 
<dd>Buffer in which to place the returned QOP number</dd>
</dl> <h2>RETURN VALUES</h2>
<p>If the QOP and mechanism names are recognized, <code>TRUE</code> is returned. The corresponding QOP number is returned in <var>*num_ret</var>. Otherwise <code>FALSE</code> is returned and <br/> is left untouched.</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_qop_to_num</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
