---
title: "globus_xio_gsi_get_allow_missing_signing_policy(3)"
name: "globus_xio_gsi_get_allow_missing_signing_policy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_gsi_get_allow_missing_signing_policy/"
description: "globus_xio_gsi_driver – Globus XIO GSI Driver"
---

<p>globus_xio_gsi_driver – Globus XIO GSI Driver</p>
<p> <br/> - Globus XIO GSI Driver.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef void(* globus_xio_gsi_delegation_init_callback_t) (globus_result_t result, void *user_arg)
typedef void(* globus_xio_gsi_delegation_accept_callback_t) (globus_result_t result, gss_cred_id_t delegated_cred, OM_uint32 time_rec, void *user_arg)</code></pre><h3>Enumerations</h3><p>enum globus_xio_gsi_error_t { GLOBUS_XIO_GSI_ERROR_INVALID_PROTECTION_LEVEL, GLOBUS_XIO_GSI_ERROR_WRAP_GSSAPI, GLOBUS_XIO_GSI_ERROR_EMPTY_TARGET_NAME, GLOBUS_XIO_GSI_ERROR_EMPTY_HOST_NAME, GLOBUS_XIO_GSI_AUTHORIZATION_FAILED, GLOBUS_XIO_GSI_ERROR_TOKEN_TOO_BIG } enum globus_xio_gsi_cmd_t { GLOBUS_XIO_GSI_SET_CREDENTIAL, GLOBUS_XIO_GSI_GET_CREDENTIAL, GLOBUS_XIO_GSI_SET_GSSAPI_REQ_FLAGS, GLOBUS_XIO_GSI_GET_GSSAPI_REQ_FLAGS, GLOBUS_XIO_GSI_SET_PROXY_MODE, GLOBUS_XIO_GSI_GET_PROXY_MODE, GLOBUS_XIO_GSI_SET_AUTHORIZATION_MODE, GLOBUS_XIO_GSI_GET_AUTHORIZATION_MODE, GLOBUS_XIO_GSI_SET_DELEGATION_MODE, GLOBUS_XIO_GSI_GET_DELEGATION_MODE, GLOBUS_XIO_GSI_SET_SSL_COMPATIBLE, GLOBUS_XIO_GSI_SET_ANON, GLOBUS_XIO_GSI_SET_WRAP_MODE, GLOBUS_XIO_GSI_GET_WRAP_MODE, GLOBUS_XIO_GSI_SET_BUFFER_SIZE, GLOBUS_XIO_GSI_GET_BUFFER_SIZE, GLOBUS_XIO_GSI_SET_PROTECTION_LEVEL, GLOBUS_XIO_GSI_GET_PROTECTION_LEVEL, GLOBUS_XIO_GSI_GET_TARGET_NAME, GLOBUS_XIO_GSI_SET_TARGET_NAME, GLOBUS_XIO_GSI_GET_CONTEXT, GLOBUS_XIO_GSI_GET_DELEGATED_CRED, GLOBUS_XIO_GSI_GET_PEER_NAME, GLOBUS_XIO_GSI_GET_LOCAL_NAME, GLOBUS_XIO_GSI_INIT_DELEGATION, GLOBUS_XIO_GSI_REGISTER_INIT_DELEGATION, GLOBUS_XIO_GSI_ACCEPT_DELEGATION, GLOBUS_XIO_GSI_REGISTER_ACCEPT_DELEGATION, GLOBUS_XIO_GSI_FORCE_SERVER_MODE, GLOBUS_XIO_GSI_SET_ALLOW_MISSING_SIGNING_POLICY, GLOBUS_XIO_GSI_GET_ALLOW_MISSING_SIGNING_POLICY, GLOBUS_XIO_GSI_SET_CREDENTIALS_DIR, GLOBUS_XIO_GSI_SET_APPLICATION_PROTOCOLS } enum globus_xio_gsi_protection_level_t { GLOBUS_XIO_GSI_PROTECTION_LEVEL_NONE, GLOBUS_XIO_GSI_PROTECTION_LEVEL_INTEGRITY, GLOBUS_XIO_GSI_PROTECTION_LEVEL_PRIVACY } enum globus_xio_gsi_delegation_mode_t { GLOBUS_XIO_GSI_DELEGATION_MODE_NONE, GLOBUS_XIO_GSI_DELEGATION_MODE_LIMITED, GLOBUS_XIO_GSI_DELEGATION_MODE_FULL } enum globus_xio_gsi_proxy_mode_t { GLOBUS_XIO_GSI_PROXY_MODE_FULL, GLOBUS_XIO_GSI_PROXY_MODE_LIMITED, GLOBUS_XIO_GSI_PROXY_MODE_MANY } enum globus_xio_gsi_authorization_mode_t { GLOBUS_XIO_GSI_NO_AUTHORIZATION, GLOBUS_XIO_GSI_SELF_AUTHORIZATION, GLOBUS_XIO_GSI_IDENTITY_AUTHORIZATION, GLOBUS_XIO_GSI_HOST_AUTHORIZATION }</p><h3>Functions</h3><pre><code>globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_CREDENTIAL, gss_cred_id_t credential)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_SET_CREDENTIAL, gss_cred_id_t credential)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_GET_CREDENTIAL, gss_cred_id_t *credential)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_GET_CREDENTIAL, gss_cred_id_t *credential)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_GSSAPI_REQ_FLAGS, OM_uint32 req_flags)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_GET_GSSAPI_REQ_FLAGS, OM_uint32 *req_flags)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_PROXY_MODE, globus_xio_gsi_proxy_mode_t proxy_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_GET_PROXY_MODE, globus_xio_gsi_proxy_mode_t *proxy_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_AUTHORIZATION_MODE, globus_xio_gsi_authorization_mode_t authz_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_GET_AUTHORIZATION_MODE, globus_xio_gsi_authorization_mode_t *authz_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_DELEGATION_MODE, globus_xio_gsi_delegation_mode_t delegation_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_GET_DELEGATION_MODE, globus_xio_gsi_delegation_mode_t *delegation_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_SSL_COMPATIBLE, globus_bool_t ssl_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_ANON, globus_bool_t anon_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_WRAP_MODE, globus_bool_t wrap_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_GET_WRAP_MODE, globus_bool_t *wrap_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_BUFFER_SIZE, globus_size_t buffer_size)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_GET_BUFFER_SIZE, globus_size_t *buffer_size)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_PROTECTION_LEVEL, globus_xio_gsi_protection_level_t protection_level)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_GET_PROTECTION_LEVEL, globus_xio_gsi_protection_level_t *protection_level)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_GET_TARGET_NAME, gss_name_t *target_name)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_TARGET_NAME, gss_name_t target_name)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_GET_CONTEXT, gss_ctx_id_t *context)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_GET_DELEGATED_CRED, gss_cred_id_t *credential)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_GET_PEER_NAME, gss_name_t *peer_name)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_GET_LOCAL_NAME, gss_name_t *local_name)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_INIT_DELEGATION, gss_cred_id_t credential, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 time_req)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_REGISTER_INIT_DELEGATION, gss_cred_id_t credential, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 time_req, globus_xio_gsi_delegation_init_callback_t callback, void *callback_arg)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_ACCEPT_DELEGATION, gss_cred_id_t *credential, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 time_req)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_REGISTER_ACCEPT_DELEGATION, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 time_req, globus_xio_gsi_delegation_accept_callback_t callback, void *callback_arg)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_FORCE_SERVER_MODE, globus_bool_t server_mode)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_ALLOW_MISSING_SIGNING_POLICY, globus_bool_t allow)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_GET_ALLOW_MISSING_SIGNING_POLICY, globus_bool_t *allow)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_CREDENTIALS_DIR, const char *directory)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_SET_CREDENTIALS_DIR, const char *directory)
globus_result_t globus_xio_gsi_attr_cntl (attr, driver, GLOBUS_XIO_GSI_SET_APPLICATION_PROTOCOLS, char **protocols)
globus_result_t globus_xio_gsi_handle_cntl (handle, driver, GLOBUS_XIO_GSI_SET_APPLICATION_PROTOCOLS, char **protocols)</code></pre><h2>Detailed Description</h2>
<p>Globus XIO GSI Driver.</p>

 <h2>Opening/Closing</h2>
<p>An XIO handle with the gsi driver can be created with either globus_xio_handle_create () or globus_xio_server_register_accept ().</p>

<p>If the handle is created with globus_xio_server_register_accept (), the globus_xio_register_open () call will proceed to accept a GSSAPI security context. Upon successful completion of the open (after the open callback has been called) the application may proceed to read or write data associated with the GSI session.</p>

<p>If the handle is created with globus_xio_handle_create (), then the XIO handle will implement the client-side (init) of the GSSAPI call sequence and establish a security context with the accepting side indicated by the contact_string passed to globus_xio_register_open ().</p> <h2>Reading/Writing</h2>
<p>The GSI driver behaves similar to the underlying transport driver with respect to reads and writes, except for the try-read and try-write operations (ie. waitforbytes ==0) which always return immediately. This is due to the fact that the security layer needs to read and write tokens of a certain minimal size and thus needs to rely on the underlying transport to handle greater than 0 reads/write which is not possible in &quot;try&quot; mode.</p> <h2>Server</h2>
<p>globus_xio_server_create() causes a new transport-specific listener socket to be created to handle new GSI connections. globus_xio_server_register_accept() will accept a new connection for processing. globus_xio_server_register_close() cleans up the internal resources associated with the http server and calls close on the listener.</p>

<p>All accepted handles inherit all GSI-specific attributes set in the attr to globus_xio_server_create(), but can be overridden with the attr to globus_xio_register_open(). Furthermore, accepted handles will use the GSSAPI accept security context call unless explicitly overridden during the globus_xio_register_open() call ( GLOBUS_XIO_GSI_FORCE_SERVER_MODE).</p> <h2>Environment Variables</h2>
<p>The gsi driver uses the following environment variables</p>
<ul> <li>X509_USER_PROXY</li> <li>X509_USER_CERT</li> <li>X509_USER_KEY</li> <li>X509_CERT_DIR</li>
</ul>
<p>For details see Globus: GSI Environment Variables</p> <h2>Attributes and Cntls</h2>
<p>GSI driver specific attrs and cntls</p>

<p><b>See also</b></p>
<p>globus_xio_attr_cntl ()</p>
<p>globus_xio_handle_cntl ()</p> <h2>Error Types</h2>
<p>The GSI driver uses mostly GSSAPI calls, so it generally just wraps the underlying GSSAPI errors or uses generic XIO errors.</p>

<p><b>See also</b></p>
<p>globus_xio_driver_error_match ()</p>
<p>globus_error_gssapi_match ()</p>

<p>globus_error_match_openssl_error ()</p> <h2>Typedef Documentation</h2> <h3>typedef void(* globus_xio_gsi_delegation_accept_callback_t) (globus_result_t result, gss_cred_id_t delegated_cred, OM_uint32 time_rec, void *user_arg)</h3>
<p>Globus XIO GSI init delegation callback</p> <h3>typedef void(* globus_xio_gsi_delegation_init_callback_t) (globus_result_t result, void *user_arg)</h3>
<p>Globus XIO GSI init delegation callback</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_gsi_authorization_mode_t</b></h3>
<p>Globus XIO GSI authorization modes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_GSI_NO_AUTHORIZATION </i></b></dt> 
<dd>Do not perform any authorization. This will cause a error when used in conjunction with delegation on the init/client side.</dd> 
<dt><b><i>GLOBUS_XIO_GSI_SELF_AUTHORIZATION </i></b></dt> 
<dd>Authorize the peer if the peer has the same identity as ourselves</dd> 
<dt><b><i>GLOBUS_XIO_GSI_IDENTITY_AUTHORIZATION </i></b></dt> 
<dd>Authorize the peer if the peer identity matches the identity set in the target name.</dd> 
<dt><b><i>GLOBUS_XIO_GSI_HOST_AUTHORIZATION </i></b></dt> 
<dd>Authorize the peer if the identity of the peer matches the identity of the peer hostname.</dd>
</dl> <h3>enum <b>globus_xio_gsi_cmd_t</b></h3>
<p>GSI driver specific cntls</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_GSI_SET_CREDENTIAL </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b>, <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_CREDENTIAL </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b>, <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_GSSAPI_REQ_FLAGS </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_GSSAPI_REQ_FLAGS </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_PROXY_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_PROXY_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_AUTHORIZATION_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_AUTHORIZATION_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_DELEGATION_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_DELEGATION_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_SSL_COMPATIBLE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_ANON </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_WRAP_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_WRAP_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_BUFFER_SIZE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_BUFFER_SIZE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_PROTECTION_LEVEL </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_PROTECTION_LEVEL </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_TARGET_NAME </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_TARGET_NAME </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_CONTEXT </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_DELEGATED_CRED </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_PEER_NAME </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_LOCAL_NAME </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_INIT_DELEGATION </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_REGISTER_INIT_DELEGATION </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_ACCEPT_DELEGATION </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_REGISTER_ACCEPT_DELEGATION </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_FORCE_SERVER_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_ALLOW_MISSING_SIGNING_POLICY </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_GET_ALLOW_MISSING_SIGNING_POLICY </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_CREDENTIALS_DIR </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b>, <b>globus_xio_gsi_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GSI_SET_APPLICATION_PROTOCOLS </i></b></dt> 
<dd>See usage for: <b>globus_xio_gsi_attr_cntl </b>, <b>globus_xio_gsi_handle_cntl </b></dd>
</dl> <h3>enum <b>globus_xio_gsi_delegation_mode_t</b></h3>
<p>Globus XIO GSI delegation modes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_GSI_DELEGATION_MODE_NONE </i></b></dt> 
<dd>No delegation</dd> 
<dt><b><i>GLOBUS_XIO_GSI_DELEGATION_MODE_LIMITED </i></b></dt> 
<dd>Delegate a limited proxy</dd> 
<dt><b><i>GLOBUS_XIO_GSI_DELEGATION_MODE_FULL </i></b></dt> 
<dd>Delegate a full proxy</dd>
</dl> <h3>enum <b>globus_xio_gsi_error_t</b></h3>
<p>GSI driver specific error types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_GSI_ERROR_INVALID_PROTECTION_LEVEL </i></b></dt> 
<dd>Indicates that the established context does not meet the required protection level</dd> 
<dt><b><i>GLOBUS_XIO_GSI_ERROR_WRAP_GSSAPI </i></b></dt> 
<dd>Wraps a GSSAPI error</dd> 
<dt><b><i>GLOBUS_XIO_GSI_ERROR_EMPTY_TARGET_NAME </i></b></dt> 
<dd>Indicates that GLOBUS_XIO_GSI_IDENTITY_AUTHORIZATION is set but that the target name is empty</dd> 
<dt><b><i>GLOBUS_XIO_GSI_ERROR_EMPTY_HOST_NAME </i></b></dt> 
<dd>Indicates that GLOBUS_XIO_GSI_HOST_AUTHORIZATION is set but that no host name is available</dd> 
<dt><b><i>GLOBUS_XIO_GSI_AUTHORIZATION_FAILED </i></b></dt> 
<dd>Indicates that the peer is not authorized</dd> 
<dt><b><i>GLOBUS_XIO_GSI_ERROR_TOKEN_TOO_BIG </i></b></dt> 
<dd>Indicates the token being read is too big. Usually happens when someone tries to establish a non secure session with a endpoint that expects security</dd>
</dl> <h3>enum <b>globus_xio_gsi_protection_level_t</b></h3>
<p>Globus XIO GSI protection levels</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_GSI_PROTECTION_LEVEL_NONE </i></b></dt> 
<dd>No security</dd> 
<dt><b><i>GLOBUS_XIO_GSI_PROTECTION_LEVEL_INTEGRITY </i></b></dt> 
<dd>Messages are signed</dd> 
<dt><b><i>GLOBUS_XIO_GSI_PROTECTION_LEVEL_PRIVACY </i></b></dt> 
<dd>Messages are signed and encrypted</dd>
</dl> <h3>enum <b>globus_xio_gsi_proxy_mode_t</b></h3>
<p>Globus XIO GSI proxy modes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_GSI_PROXY_MODE_FULL </i></b></dt> 
<dd>Accept only full proxies</dd> 
<dt><b><i>GLOBUS_XIO_GSI_PROXY_MODE_LIMITED </i></b></dt> 
<dd>Accept full proxies and limited proxies if they are the only limited proxy in the cert chain.</dd> 
<dt><b><i>GLOBUS_XIO_GSI_PROXY_MODE_MANY </i></b></dt> 
<dd>Accept both full and limited proxies unconditionally</dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_FORCE_SERVER_MODE</b> , globus_bool_t server_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Force the server mode setting.</p>

<p>This explicitly sets the directionality of context establishment and delegation.</p>

<p><b>Parameters</b></p>
<p><i>server_mode</i> The server mode.</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_GET_ALLOW_MISSING_SIGNING_POLICY</b> , globus_bool_t * allow)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the allow missing signing policy flag</p>

<p><b>Parameters</b></p>
<p><i>allow</i> The flag currently set</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_GET_AUTHORIZATION_MODE</b> , <b>globus_xio_gsi_authorization_mode_t</b> * authz_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the authorization mode</p>

<p><b>Parameters</b></p>
<p><i>authz_mode</i> The authorization mode that is currently in effect</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_GET_BUFFER_SIZE</b> , globus_size_t * buffer_size)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the read buffer size</p>

<p>The read buffer is used for buffering wrapped data, is initialized with a default size of 128K and scaled dynamically to always be able to fit whole tokens.</p>

<p><b>Parameters</b></p>
<p><i>buffer_size</i> The size of the read buffer</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_GET_CREDENTIAL</b> , gss_cred_id_t * credential)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the credential to be used</p>

<p><b>Parameters</b></p>
<p><i>credential</i> The credential that is currently set. This will only return a credential if a credential was explicitly set prior to this call. It will not return any credential automatically acquired during context initialization.</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_GET_DELEGATION_MODE</b> , <b>globus_xio_gsi_delegation_mode_t</b> * delegation_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the delegation mode</p>

<p><b>Parameters</b></p>
<p><i>delegation_mode</i> The delegation mode currently in effect</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_GET_GSSAPI_REQ_FLAGS</b> , OM_uint32 * req_flags)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the GSSAPI req_flags to be used</p>

<p><b>Parameters</b></p>
<p><i>req_flags</i> The req flags currently in effect</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_GET_PROTECTION_LEVEL</b> , <b>globus_xio_gsi_protection_level_t</b> * protection_level)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the protection level</p>

<p><b>Parameters</b></p>
<p><i>protection_level</i> The current protection level</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_GET_PROXY_MODE</b> , <b>globus_xio_gsi_proxy_mode_t</b> * proxy_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the proxy mode</p>

<p><b>Parameters</b></p>
<p><i>proxy_mode</i> The proxy mode that is currently in effect</p>
<p><b>Note</b></p>
<p>Changing the proxy mode changes the req_flags</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_GET_TARGET_NAME</b> , gss_name_t * target_name)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the expected peer name</p>

<p><b>Parameters</b></p>
<p><i>target_name</i> The expected peer name</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_GET_WRAP_MODE</b> , globus_bool_t * wrap_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the wrapping mode</p>

<p>This mode determines whether tokens will be wrapped with a Globus IO style header or not.</p>

<p><b>Parameters</b></p>
<p><i>wrap_mode</i> The wrapping mode currently in use.</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_ALLOW_MISSING_SIGNING_POLICY</b> , globus_bool_t allow)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the allow missing signing policy flag</p>

<p><b>Parameters</b></p>
<p><i>allow</i> The flag setting to use</p>
<p><b>Note</b></p>
<p>Changing this flag changes the req_flags</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_ANON</b> , globus_bool_t anon_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Do anonymous authentication</p>

<p><b>Parameters</b></p>
<p><i>anon_mode</i> The ssl compatibility mode to use</p>
<p><b>Note</b></p>
<p>Changing the ssl compatibility mode changes the req_flags and the wrapping mode</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_APPLICATION_PROTOCOLS</b> , char ** protocols)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the list of application protocols to negotiate during TLS handshake. This uses tht TLS ALPN extension.</p>

<p><b>Parameters</b></p>
<p><i>protocols</i> An array of protocol names. The array must be terminated by a NULL pointer.</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_AUTHORIZATION_MODE</b> , <b>globus_xio_gsi_authorization_mode_t</b> authz_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the authorization mode</p>

<p><b>Parameters</b></p>
<p><i>authz_mode</i> The authorization mode to set</p>
<p>string opt: auth=&quot;none&quot;|&quot;self&quot;|&quot;host&quot;|&quot;id&quot;</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_BUFFER_SIZE</b> , globus_size_t buffer_size)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the read buffer size</p>

<p>The read buffer is used for buffering wrapped data, is initialized with a default size of 128K and scaled dynamically to always be able to fit whole tokens.</p>

<p><b>Parameters</b></p>
<p><i>buffer_size</i> The size of the read buffer</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_CREDENTIAL</b> , gss_cred_id_t credential)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the credential to be used</p>

<p><b>Parameters</b></p>
<p><i>credential</i> The credential to set. The credential structure needs to remain valid for the lifetime of any XIO data structure it is used by.</p>
<p><b>Note</b></p>
<p>If this is called with the handle_cntl, there must be no outstanding operations on the handle.</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_CREDENTIALS_DIR</b> , const char * directory)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the directory for credentials to use when accepting a security context. This is used when a service requires different credentials based on the SNI TLS extension.</p>

<p><b>Parameters</b></p>
<p><i>directory</i> The path to the directory containing credentials. string opt: credentials_dir=<i>string</i><i></i></p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_DELEGATION_MODE</b> , <b>globus_xio_gsi_delegation_mode_t</b> delegation_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the delegation mode</p>

<p><b>Parameters</b></p>
<p><i>delegation_mode</i> The delegation mode to use</p>
<p><b>Note</b></p>
<p>Changing the delegation mode changes the req_flags</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_GSSAPI_REQ_FLAGS</b> , OM_uint32 req_flags)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the GSSAPI req_flags to be used</p>

<p><b>Parameters</b></p>
<p><i>req_flags</i> The req_flags to set</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_PROTECTION_LEVEL</b> , <b>globus_xio_gsi_protection_level_t</b> protection_level)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the protection level</p>

<p><b>Parameters</b></p>
<p><i>protection_level</i> The protection level to set</p>
<p><b>Note</b></p>
<p>Changing the proxy mode changes the req_flags</p>
<p>string opt: protection=&quot;none&quot;|&quot;private&quot;|&quot;integrity&quot;</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_PROXY_MODE</b> , <b>globus_xio_gsi_proxy_mode_t</b> proxy_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the proxy mode</p>

<p><b>Parameters</b></p>
<p><i>proxy_mode</i> The proxy mode to set</p>
<p><b>Note</b></p>
<p>Changing the proxy mode changes the req_flags</p>
<p>string opt: proxy=&quot;many&quot;|&quot;full&quot;|&quot;limited&quot;</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_SSL_COMPATIBLE</b> , globus_bool_t ssl_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Make the on the wire protocol SSL compatible.</p>

<p>This implies no wrapping of security tokens and no delegation</p>

<p><b>Parameters</b></p>
<p><i>ssl_mode</i> The ssl compatibility mode to use</p>
<p><b>Note</b></p>
<p>Changing the ssl compatibility mode changes the req_flags
</p>
<p>string opt: ssl_compatible=&quot;true&quot;|&quot;false&quot;</p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_TARGET_NAME</b> , gss_name_t target_name)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the expected peer name</p>

<p><b>Parameters</b></p>
<p><i>target_name</i> The expected peer name</p>
<p>string opt: subject=<i>string</i><i></i></p> <h3>globus_result_t globus_xio_gsi_attr_cntl (attr , driver , <b>GLOBUS_XIO_GSI_SET_WRAP_MODE</b> , globus_bool_t wrap_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the wrapping mode</p>

<p>This mode determines whether tokens will be wrapped with a Globus IO style header or not.</p>

<p><b>Parameters</b></p>
<p><i>wrap_mode</i> The wrapping mode to use</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_ACCEPT_DELEGATION</b> , gss_cred_id_t * credential, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 time_req)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Accept delegation-at-any-time process</p>

<p><b>Parameters</b></p>
<p><i>credential</i> The delegated GSS credential
<br/>
<i>restriction_oids</i> The OIDS for X.509 extensions to embed in the delegated credential
<br/>
<i>restriction_buffers</i> The corresponding bodies for the X.509 extensions
<br/>
<i>time_req</i> The requested lifetime of the delegated credential</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_GET_CONTEXT</b> , gss_ctx_id_t * context)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the GSS context</p>

<p><b>Parameters</b></p>
<p><i>context</i> The GSS context</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_GET_CREDENTIAL</b> , gss_cred_id_t * credential)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the credential to be used</p>

<p><b>Parameters</b></p>
<p><i>credential</i> The credential that is currently set. This will only return a credential if a credential was explicitly set prior to this call. It will not return any credential automatically acquired during context initialization.</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_GET_DELEGATED_CRED</b> , gss_cred_id_t * credential)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the delegated credential</p>

<p><b>Parameters</b></p>
<p><i>credential</i> The delegated credential</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_GET_LOCAL_NAME</b> , gss_name_t * local_name)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the GSS name associated with the local credentials</p>

<p><b>Parameters</b></p>
<p><i>local_name</i> The GSS name of the local credentials</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_GET_PEER_NAME</b> , gss_name_t * peer_name)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the name of the peer</p>

<p><b>Parameters</b></p>
<p><i>peer_name</i> The GSS name of the peer.</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_INIT_DELEGATION</b> , gss_cred_id_t credential, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 time_req)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Initialize delegation-at-any-time process</p>

<p><b>Parameters</b></p>
<p><i>credential</i> The GSS credential to delegate
<br/>
<i>restriction_oids</i> The OIDs for X.509 extensions to embed in the delegated credential
<br/>
<i>restriction_buffers</i> The corresponding bodies for the X.509 extensions
<br/>
<i>time_req</i> The lifetime of the delegated credential</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_REGISTER_ACCEPT_DELEGATION</b> , gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 time_req, <b>globus_xio_gsi_delegation_accept_callback_t</b> callback, void * callback_arg)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Accept non-blocking delegation-at-any-time process</p>

<p><b>Parameters</b></p>
<p><i>restriction_oids</i> The OIDS for X.509 extensions to embed in the delegated credential
<br/>
<i>restriction_buffers</i> The corresponding bodies for the X.509 extensions
<br/>
<i>time_req</i> The lifetime of the delegated credential
<br/>
<i>callback</i> The callback to call when the operation completes
<br/>
<i>callback_arg</i> The arguments to pass to the callback</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_REGISTER_INIT_DELEGATION</b> , gss_cred_id_t credential, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 time_req, <b>globus_xio_gsi_delegation_init_callback_t</b> callback, void * callback_arg)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Initialize non-blocking delegation-at-any-time process</p>

<p><b>Parameters</b></p>
<p><i>credential</i> The GSS credential to delegate
<br/>
<i>restriction_oids</i> The OIDS for X.509 extensions to embed in the delegated credential
<br/>
<i>restriction_buffers</i> The corresponding bodies for the X.509 extensions
<br/>
<i>time_req</i> The lifetime of the delegated credential
<br/>
<i>callback</i> The callback to call when the operation completes
<br/>
<i>callback_arg</i> The arguments to pass to the callback</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_SET_APPLICATION_PROTOCOLS</b> , char ** protocols)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the list of application protocols to negotiate during TLS handshake. This uses tht TLS ALPN extension.</p>

<p><b>Parameters</b></p>
<p><i>protocols</i> An array of protocol names. The array must be terminated by a NULL pointer.</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_SET_CREDENTIAL</b> , gss_cred_id_t credential)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the credential to be used</p>

<p><b>Parameters</b></p>
<p><i>credential</i> The credential to set. The credential structure needs to remain valid for the lifetime of any XIO data structure it is used by.</p>
<p><b>Note</b></p>
<p>If this is called with the handle_cntl, there must be no outstanding operations on the handle.</p> <h3>globus_result_t globus_xio_gsi_handle_cntl (handle , driver , <b>GLOBUS_XIO_GSI_SET_CREDENTIALS_DIR</b> , const char * directory)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the directory for credentials to use when accepting a security context. This is used when a service requires different credentials based on the SNI TLS extension.</p>

<p><b>Parameters</b></p>
<p><i>directory</i> The path to the directory containing credentials. string opt: credentials_dir=<i>string</i><i></i></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio_gsi_driver from the source code.</p>
