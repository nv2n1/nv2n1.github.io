---
title: "rpc_gss_svc_max_data_length(3)"
name: "rpc_gss_svc_max_data_length"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_svc_max_data_length/"
description: "rpc_gss_svc_max_data_length – calculate maximum data size"
---

<p><code>rpc_gss_svc_max_data_length</code> – calculate maximum data size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
int
rpc_gss_svc_max_data_length(struct svc_req *req, int max_tp_unit_len);</code></pre><h2>DESCRIPTION</h2>
<p>Calculate the maximum message size that will fit into a packet of size <var>max_tp_unit_len</var>, given the current service and QoP setting.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>req</dt> 
<dd>An RPC request</dd> 
<dt>max_tp_unit_len</dt> 
<dd>Maximum packet size of the underlying transport protocol</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The maximum message size that can be encoded</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_svc_max_data_length</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
