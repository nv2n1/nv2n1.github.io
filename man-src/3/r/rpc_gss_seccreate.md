---
title: "rpc_gss_seccreate(3)"
name: "rpc_gss_seccreate"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_seccreate/"
description: "rpc_gss_seccreate – create a security context using the RPCSEC_GSS protocol"
---

<p><code>rpc_gss_seccreate</code> – create a security context using the RPCSEC_GSS protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
AUTH *
rpc_gss_seccreate(CLIENT *clnt, const char *principal, const char *mechanism, rpc_gss_service_t service, const char *qop, rpc_gss_options_req_t *options_req, rpc_gss_options_ret_t *options_ret);</code></pre><h2>DESCRIPTION</h2>
<p>This function is used to establish a security context between an application and a remote peer using the RPSEC_GSS protocol.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>clnt</dt> 
<dd>An RPC handle which is connected to the remote peer</dd> 
<dt>principal</dt> 
<dd>The name of the service principal on the remote peer. For instance, a principal such as &quot;nfs@server.example.com&quot; might be used by an application which needs to contact an NFS server</dd> 
<dt>mechanism</dt> 
<dd>The name of the GSS_API mechanism to use for the new security context. &quot;kerberos_v5&quot; is currently the only supported mechanism.</dd> 
<dt>service</dt> 
<dd>Type of service requested. <dl> 
<dt>rpc_gss_svc_default</dt> 
<dd>The default - typically the same as <code>rpc_gss_svc_none</code>.</dd> 
<dt>rpc_gss_svc_none</dt> 
<dd>RPC headers only are integrity protected by a checksum.</dd> 
<dt>rpc_gss_svc_integrity</dt> 
<dd>RPC headers and data are integrity protected by a checksum.</dd> 
<dt>rpc_gss_svc_privacy</dt> 
<dd>RPC headers are integrity protected by a checksum and data is encrypted.</dd> </dl> </dd> 
<dt>qop</dt> 
<dd>The name of the Quality of Protection to use for the new security context, or NULL to use the default QOP. &quot;GSS_C_QOP_DEFAULT&quot; is currently the only supported QOP.</dd> 
<dt>options_req</dt> 
<dd>Extra security context options to be passed to the underlying GSS-API mechanism. Pass <code>NULL</code> to supply default values.</dd> 
<dt>options_ret</dt> 
<dd>Various values returned by the underlying GSS-API mechanism. Pass <code>NULL</code> if these values are not required.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>If the security context was created successfully, a pointer to an <var>AUTH</var> structure that represents the context is returned. To use this security context for subsequent RPC calls, set <var>clnt-&gt;cl_auth</var> to this value.</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_seccreate</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), <a href="/docs/linux/man/5-mech/">mech</a>(5), qop(5), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
