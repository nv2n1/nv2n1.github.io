---

title: "globus_gss_assist_authorization_host_name(3)"
name: "globus_gss_assist_authorization_host_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gss_assist_authorization_host_name/"
description: "globus_gss_assist – Globus GSS Assist"
---

<p>globus_gss_assist – Globus GSS Assist</p>
<p> <br/> - Convenience Functions for GSSAPI.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Activation Module Activation. Token Transport Send and Receive Security Tokens. Credential Management Acquire Credential. Security Context Management Security Context Creation and Use. GSSAPI Result Status Strings Display Error Status from a GSSAPI Result. Gridmap Authorization Gridmap Authorization and Local User Mapping. GSI GSS Assist Constants Constant Definitions.</p><h3>Functions</h3><p>globus_result_t globus_gss_assist_authorization_host_name (char *hostname, gss_name_t *authorization_hostname) OM_uint32 globus_gss_assist_wrap_send (OM_uint32 *minor_status, const gss_ctx_id_t context_handle, char *data, size_t length, int *token_status, int(*gss_assist_send_token)(void *, void *, size_t), void *gss_assist_send_context, FILE *fperr) Wrap.</p><h2>Detailed Description</h2>
<p>Convenience Functions for GSSAPI.</p>
<p>The GSS Assist code provides convenience functions for using the Globus GSS-API.</p>

<p>This API includes</p>
<ul> <li><b>Activation</b></li> <li><b>Credential Management</b></li> <li><b>Security Context Management</b></li> <li><b>Gridmap Authorization</b></li> <li><b>Token Transport</b></li> <li><b>GSSAPI Result Status Strings</b></li> <li><b>GSI GSS Assist Constants</b></li>
</ul> <h2>Function Documentation</h2> <h3>globus_result_t globus_gss_assist_authorization_host_name (char * hostname, gss_name_t * authorization_hostname)</h3>
<p>Create a GSS Name structure from the given hostname. This function tries to resolve the given host name string to the canonical DNS name for the host.</p>

<p><b>Parameters</b></p>
<p><i>hostname</i> The host name or numerical address to be resolved and transform into a GSS Name
<br/>
<i>authorization_hostname</i> The resulting GSS Name</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS on successful completion, a error object otherwise</p> <h3>OM_uint32 globus_gss_assist_wrap_send (OM_uint32 * minor_status, const gss_ctx_id_t context_handle, char * data, size_t length, int * token_status, int(* gss_assist_send_token )(void *, void *, size_t), void * gss_assist_send_context, FILE * fperr)</h3>
<p>Wrap.</p>
<p><b>Parameters</b></p>
<p><i>minor_status</i> GSSAPI return code. If the call was successful, the minor status is equal to GLOBUS_SUCCESS. Otherwise, it is an error object ID for which globus_error_get() and globus_object_free() can be used to get and destroy it.
<br/>
<i>context_handle</i> the context.
<br/>
<i>data</i> pointer to application data to wrap and send
<br/>
<i>length</i> length of the <i>data</i> array
<br/>
<i>token_status</i> assist routine get/send token status
<br/>
<i>gss_assist_send_token</i> a send_token routine
<br/>
<i>gss_assist_send_context</i> first arg for the send_token
<br/>
<i>fperr</i> file handle to write error message to.</p>
<p><b>Returns</b></p>
<p>GSS_S_COMPLETE on success Other GSSAPI errors on failure.</p>
<p><b>See also</b></p>
<p>gss_wrap()</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gss_assist from the source code.</p>
