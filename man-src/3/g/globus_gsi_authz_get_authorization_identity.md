---

title: "globus_gsi_authz_get_authorization_identity(3)"
name: "globus_gsi_authz_get_authorization_identity"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_authz_get_authorization_identity/"
description: "globus_gsi_authz – GSI Authorization API"
---

<p>globus_gsi_authz – GSI Authorization API</p>
<p> <br/> - Authorization Callouts.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>GSI Credential Constants GSI Credential Constants.</p><h3>Functions</h3><p>globus_result_t globus_gsi_authz_handle_init (globus_gsi_authz_handle_t *handle, const char *service_name, const gss_ctx_id_t context, globus_gsi_authz_cb_t callback, void *callback_arg) Initialize an authorization handle. globus_result_t globus_gsi_authorize (globus_gsi_authz_handle_t handle, const void *action, const void *object, globus_gsi_authz_cb_t callback, void *callback_arg) Start the authorization decision-making process. globus_result_t globus_gsi_cancel_authz (globus_gsi_authz_handle_t handle) Cancel Authorization. globus_result_t globus_gsi_authz_handle_destroy (globus_gsi_authz_handle_t handle, globus_gsi_authz_cb_t callback, void *callback_arg) Destroy an authz handle. globus_result_t globus_gsi_authz_get_authorization_identity (globus_gsi_authz_handle_t handle, char **identity_ptr, globus_gsi_authz_cb_t callback, void *callback_arg) Query for authorization identity.</p><h2>Detailed Description</h2>
<p>Authorization Callouts.</p>
<p>The GSI Authorization API provides an interface for making generic authorization decisions using dynamically-loaded authorization modules. The API documentation is divided into the following sections:</p>

<ul> <li><b>GSI Authorization API</b></li> <li><b>GSI Credential Constants</b></li>
</ul> <h2>Function Documentation</h2> <h3>globus_result_t globus_gsi_authorize (globus_gsi_authz_handle_t handle, const void * action, const void * object, globus_gsi_authz_cb_t callback, void * callback_arg)</h3>
<p>Start the authorization decision-making process. Processes an authorization decision by calling the GLOBUS_GSI_AUTHORIZE_ASYNC function named in the authorization configuration file. The parameters to this function are passed to the authorization callout. Once the authorization decision is made, the callback function will be called, with the result and the callback_arg passed to it.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Pointer to an authorization handle
<br/>
<i>action</i> Action to authorize
<br/>
<i>object</i> Object that the action pertains to.
<br/>
<i>callback</i> Callback function to call when authorization completes
<br/>
<i>callback_arg</i> Argument to callback function</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if successful, or a Globus error object on failure.</p> <h3>globus_result_t globus_gsi_authz_get_authorization_identity (globus_gsi_authz_handle_t handle, char ** identity_ptr, globus_gsi_authz_cb_t callback, void * callback_arg)</h3>
<p>Query for authorization identity. Query for authorization identity by calling the GLOBUS_GSI_GET_AUTHORIZATION_IDENTITY callout.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> The handle that is to be used for the identity check.
<br/>
<i>identity_ptr</i> The authorization identity determined by the authorization handle. This is must be freed by the caller. If the value is NULL (and this function returned GLOBUS_SUCCESS), the caller should use the authenticated identity.
<br/>
<i>callback</i> Callback function to call when identity is determined.
<br/>
<i>callback_arg</i> Argument to callback function.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_authz_handle_destroy (globus_gsi_authz_handle_t handle, globus_gsi_authz_cb_t callback, void * callback_arg)</h3>
<p>Destroy an authz handle. Initialize an authorization handle by calling the GLOBUS_GSI_AUTHZ_HANDLE_DESTROY function named in the authorization configuration file. Once the initialization is complete, the callback function is called, with the result and the callback_arg passed to it.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> The handle that is to be destroyed
<br/>
<i>callback</i> Callback function to call when handle is destroyed
<br/>
<i>callback_arg</i> Argument to callback function</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_authz_handle_init (globus_gsi_authz_handle_t * handle, const char * service_name, const gss_ctx_id_t context, globus_gsi_authz_cb_t callback, void * callback_arg)</h3>
<p>Initialize an authorization handle. Initialize an authorization handle by calling the GLOBUS_GSI_AUTHZ_HANDLE_INIT function named in the authorization configuration file. The parameters to this function are passed to the authorization callout. Once the initialization is complete, the callback function is called, with the result and the callback_arg passed to it.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Pointer to the handle that is to be initialized
<br/>
<i>service_name</i> Service to authorize access to
<br/>
<i>context</i> Security context used to contact the service
<br/>
<i>callback</i> Callback function to call when authz handle init completes
<br/>
<i>callback_arg</i> Argument to callback function</p>
<p><b>Return values</b></p>
<p><i>The</i> <b>globus_gsi_authz_handle_init()</b> function returns GLOBUS_SUCCESS if successful, or a Globus error object on failure</p>
<p><b>See also</b></p>
<p><b>globus_gsi_authz_handle_destroy()</b></p> <h3>globus_result_t globus_gsi_cancel_authz (globus_gsi_authz_handle_t handle)</h3>
<p>Cancel Authorization. Cancel an authorization decision by calling the GLOBUS_GSI_AUTHZ_CANCEL function named in the authorization configuration file.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The authorization handle to cancel</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_authz from the source code.</p>
