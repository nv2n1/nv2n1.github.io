---

title: "globus_gsi_callback_set_check_policy_for_self_signed_certs(3)"
name: "globus_gsi_callback_set_check_policy_for_self_signed_certs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_callback_set_check_policy_for_self_signed_certs/"
description: "globus_gsi_callback_data – Callback Data Functions"
---

<p>globus_gsi_callback_data – Callback Data Functions</p>
<p> <br/> - Callback Data Functions.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct globus_l_gsi_callback_data_s * globus_gsi_callback_data_t</code></pre><h3>Functions</h3><p>globus_result_t globus_gsi_callback_data_init (globus_gsi_callback_data_t *callback_data) Initialize a callback data structure. globus_result_t globus_gsi_callback_data_destroy (globus_gsi_callback_data_t callback_data) Initialize a callback data structure. globus_result_t globus_gsi_callback_data_copy (globus_gsi_callback_data_t source, globus_gsi_callback_data_t *dest) Copy a callback data structure. globus_result_t globus_gsi_callback_get_cert_depth (globus_gsi_callback_data_t callback_data, int *cert_depth) Getting the certificate chain depth. globus_result_t globus_gsi_callback_set_cert_depth (globus_gsi_callback_data_t callback_data, int cert_depth) Set the certificate chain depth. globus_result_t globus_gsi_callback_get_proxy_depth (globus_gsi_callback_data_t callback_data, int *proxy_depth) Get the proxychain"depth. globus_result_t globus_gsi_callback_set_proxy_depth (globus_gsi_callback_data_t callback_data, int proxy_depth) Set the proxychain"depth. globus_result_t globus_gsi_callback_get_cert_type (globus_gsi_callback_data_t callback_data, globus_gsi_cert_utils_cert_type_t *cert_type) Get the certificate type. globus_result_t globus_gsi_callback_set_cert_type (globus_gsi_callback_data_t callback_data, globus_gsi_cert_utils_cert_type_t cert_type) Set the certificate type. globus_result_t globus_gsi_callback_get_cert_chain (globus_gsi_callback_data_t callback_data, STACK_OF(X509) **cert_chain) Get the certificate chain. globus_result_t globus_gsi_callback_set_cert_chain (globus_gsi_callback_data_t callback_data, STACK_OF(X509) *cert_chain) Set the certificate chain. globus_result_t globus_gsi_callback_get_multiple_limited_proxy_ok (globus_gsi_callback_data_t callback_data, int *multiple_limited_proxy_ok) Get the limited proxy handling setting. globus_result_t globus_gsi_callback_set_multiple_limited_proxy_ok (globus_gsi_callback_data_t callback_data, int multiple_limited_proxy_ok) Set the limited proxy handling setting. globus_result_t globus_gsi_callback_get_extension_oids (globus_gsi_callback_data_t callback_data, void **extension_oids) Get X.509 extension OIDs. globus_result_t globus_gsi_callback_set_extension_oids (globus_gsi_callback_data_t callback_data, void *extension_oids) Set X.509 extension OIDs. globus_result_t globus_gsi_callback_get_cert_dir (globus_gsi_callback_data_t callback_data, char **cert_dir) Get the trusted certificate directory. globus_result_t globus_gsi_callback_set_cert_dir (globus_gsi_callback_data_t callback_data, char *cert_dir) Set the trusted certificate directory. globus_result_t globus_gsi_callback_get_extension_cb (globus_gsi_callback_data_t callback_data, globus_gsi_extension_callback_t *extension_cb) Get the unknown X.509 extension callback. globus_result_t globus_gsi_callback_set_extension_cb (globus_gsi_callback_data_t callback_data, globus_gsi_extension_callback_t extension_cb) globus_result_t globus_gsi_callback_get_error (globus_gsi_callback_data_t callback_data, globus_result_t *error) Get error status. globus_result_t globus_gsi_callback_set_error (globus_gsi_callback_data_t callback_data, globus_result_t error) Set error status. globus_result_t globus_gsi_callback_get_check_policy_for_self_signed_certs (globus_gsi_callback_data_t callback_data, globus_bool_t *check) Get the self-signed policy checking flag. globus_result_t globus_gsi_callback_set_check_policy_for_self_signed_certs (globus_gsi_callback_data_t callback_data, globus_bool_t check) Set the self-signed policy checking flag. globus_result_t globus_gsi_callback_get_allow_missing_signing_policy (globus_gsi_callback_data_t callback_data, globus_bool_t *allow) Get the allowmissingsigningpolicy"flag. globus_result_t globus_gsi_callback_set_allow_missing_signing_policy (globus_gsi_callback_data_t callback_data, globus_bool_t allow) Set the allowmissingsigningpolicy"flag.</p><h2>Detailed Description</h2>
<p>Callback Data Functions.</p>
<p>Functions that deal with the data structure that contains state associated with the path validation callback.</p> <h2>Typedef Documentation</h2> <h3>typedef struct globus_l_gsi_callback_data_s* <b>globus_gsi_callback_data_t</b></h3>
<p>Callback data typedef</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_gsi_callback_data_copy (<b>globus_gsi_callback_data_t</b> source, <b>globus_gsi_callback_data_t</b> * dest)</h3>
<p>Copy a callback data structure. This function copies a <b>globus_gsi_callback_data_t</b>.</p>

<p><b>Parameters</b></p>
<p><i>source</i> The structure to be copied
<br/>
<i>dest</i> The destination of the copy</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_data_destroy (<b>globus_gsi_callback_data_t</b> callback_data)</h3>
<p>Initialize a callback data structure. This function destroys a <b>globus_gsi_callback_data_t</b>.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The structure to be destroyed</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_data_init (<b>globus_gsi_callback_data_t</b> * callback_data)</h3>
<p>Initialize a callback data structure. This function initializes a <b>globus_gsi_callback_data_t</b>.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> Reference to the structure to be initialized</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_get_allow_missing_signing_policy (<b>globus_gsi_callback_data_t</b> callback_data, globus_bool_t * allow)</h3>
<p>Get the &quot;allow missing signing policy&quot; flag. This function gets the value of the &quot;allow missing signing policy&quot; flag in the callback data. If this is TRUE then the CA signing policy need not be present.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to get the error from
<br/>
<i>allow</i> Contains the value of the flag upon successful return.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p>
<p><b>Since</b></p>
<p>Globus Toolkit 5.2.0</p> <h3>globus_result_t globus_gsi_callback_get_cert_chain (<b>globus_gsi_callback_data_t</b> callback_data, STACK_OF(X509) ** cert_chain)</h3>
<p>Get the certificate chain. This function returns the certificate chain associated with the callback data.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to retrieve the certificate chain from.
<br/>
<i>cert_chain</i> Contains the certificate chain upon successful return</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_get_cert_depth (<b>globus_gsi_callback_data_t</b> callback_data, int * cert_depth)</h3>
<p>Getting the certificate chain depth. This function returns the certificate chain depth.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to retrieve the depth from
<br/>
<i>cert_depth</i> The returned certificate chain depth</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_get_cert_dir (<b>globus_gsi_callback_data_t</b> callback_data, char ** cert_dir)</h3>
<p>Get the trusted certificate directory. This function gets the trusted certificate directory from the callback data.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to get the trusted certificates directory from.
<br/>
<i>cert_dir</i> Contains the path to the trusted certificate directory upon successful return.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_get_cert_type (<b>globus_gsi_callback_data_t</b> callback_data, globus_gsi_cert_utils_cert_type_t * cert_type)</h3>
<p>Get the certificate type. This function returns the certificate type of the certificate currently being processed</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to retrieve the certificate type from
<br/>
<i>cert_type</i> Variable containing the certificate type on return</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_get_check_policy_for_self_signed_certs (<b>globus_gsi_callback_data_t</b> callback_data, globus_bool_t * check)</h3>
<p>Get the self-signed policy checking flag. This function gets the value of the &quot;check policy for self-signedcertificates flag&quot; in the callback data. If this is set than the CA signing policy for a self-signed certificate must include a policy line that allows it to sign itself.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to get the error from
<br/>
<i>check</i> Contains the value of the flag upon successful return.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p>
<p><b>Since</b></p>
<p>Globus Toolkit 4.2.1</p> <h3>globus_result_t globus_gsi_callback_get_error (<b>globus_gsi_callback_data_t</b> callback_data, globus_result_t * error)</h3>
<p>Get error status. This function gets the error status stored in the callback data.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to get the error from
<br/>
<i>error</i> Contains the error upon successful return.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_get_extension_cb (<b>globus_gsi_callback_data_t</b> callback_data, <b>globus_gsi_extension_callback_t</b> * extension_cb)</h3>
<p>Get the unknown X.509 extension callback. This function gets the callback that is called for unknown X.509 extensions</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to get the callback information from
<br/>
<i>extension_cb</i> Contains the extension callback upon successful return.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_get_extension_oids (<b>globus_gsi_callback_data_t</b> callback_data, void ** extension_oids)</h3>
<p>Get X.509 extension OIDs. This function gets a list of X.509 extension OIDs that may be used by the extensions callback to allow or disallow certain extensions.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to get the array of extension OIDs from.
<br/>
<i>extension_oids</i> Contains the list of extension OIDs upon successful return.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_get_multiple_limited_proxy_ok (<b>globus_gsi_callback_data_t</b> callback_data, int * multiple_limited_proxy_ok)</h3>
<p>Get the limited proxy handling setting. This function gets the value of the limited proxy handling setting. This setting determines whether path validation will accept limited proxies that have been further delegated, i.e. certificate chains with a limited proxy followed by further proxies.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to get the limited proxy setting from
<br/>
<i>multiple_limited_proxy_ok</i> Contains the value of the setting upon successful return.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_get_proxy_depth (<b>globus_gsi_callback_data_t</b> callback_data, int * proxy_depth)</h3>
<p>Get the &quot;proxy chain&quot; depth. This function returns the number of proxies in the certificate chain.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to retrieve the depth from
<br/>
<i>proxy_depth</i> The returned &quot;proxy chain&quot; depth</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_set_allow_missing_signing_policy (<b>globus_gsi_callback_data_t</b> callback_data, globus_bool_t allow)</h3>
<p>Set the &quot;allow missing signing policy&quot; flag. This function sets the value of the &quot;allow missing signing policy&quot; flag in the callback data. If this is TRUE then the CA signing policy need not be present.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to set the error on
<br/>
<i>allow</i> New value of the flag</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p>
<p><b>Since</b></p>
<p>Globus Toolkit 5.2.0</p> <h3>globus_result_t globus_gsi_callback_set_cert_chain (<b>globus_gsi_callback_data_t</b> callback_data, STACK_OF(X509) * cert_chain)</h3>
<p>Set the certificate chain. This function sets the certificate chain associated with the callback data.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to set the certificate chain on
<br/>
<i>cert_chain</i> The certificate chain</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_set_cert_depth (<b>globus_gsi_callback_data_t</b> callback_data, int cert_depth)</h3>
<p>Set the certificate chain depth. This function sets the certificate chain depth</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to retrieve the depth from
<br/>
<i>cert_depth</i> The certificate chain depth</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_set_cert_dir (<b>globus_gsi_callback_data_t</b> callback_data, char * cert_dir)</h3>
<p>Set the trusted certificate directory. This function sets the trusted certificate directory on the callback data.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to set the trusted certificates directory on.
<br/>
<i>cert_dir</i> The path to the trusted certificate directory</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_set_cert_type (<b>globus_gsi_callback_data_t</b> callback_data, globus_gsi_cert_utils_cert_type_t cert_type)</h3>
<p>Set the certificate type. This function sets the certificate type of the certificate currently being processed</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to set the certificate type on
<br/>
<i>cert_type</i> The certificate type</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_set_check_policy_for_self_signed_certs (<b>globus_gsi_callback_data_t</b> callback_data, globus_bool_t check)</h3>
<p>Set the self-signed policy checking flag. This function sets the value of the &quot;check policy for self-signedcertificates flag&quot; in the callback data. If this is set than the CA signing policy for a self-signed certificate must include a policy line that allows it to sign itself.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to set the error on
<br/>
<i>check</i> New value of the flag</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p>
<p><b>Since</b></p>
<p>Globus Toolkit 4.2.1</p> <h3>globus_result_t globus_gsi_callback_set_error (<b>globus_gsi_callback_data_t</b> callback_data, globus_result_t error)</h3>
<p>Set error status. This function sets the error status stored in the callback data.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to set the error on
<br/>
<i>error</i> The error</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_set_extension_cb (<b>globus_gsi_callback_data_t</b> callback_data, <b>globus_gsi_extension_callback_t</b> extension_cb)</h3>
<p>Set the unknown X.509 extension callback</p>

<p>This function sets the callback that is called for unknown X.509 extensions.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to set the callback information on
<br/>
<i>extension_cb</i> The extension callback</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_set_extension_oids (<b>globus_gsi_callback_data_t</b> callback_data, void * extension_oids)</h3>
<p>Set X.509 extension OIDs. This function sets a list of X.509 extension OIDs that may be used by the extensions callback to allow or disallow certain extensions.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to get the array of extension OIDs from.
<br/>
<i>extension_oids</i> The list of extension OIDs</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_set_multiple_limited_proxy_ok (<b>globus_gsi_callback_data_t</b> callback_data, int multiple_limited_proxy_ok)</h3>
<p>Set the limited proxy handling setting. This function sets the value of the limited proxy handling setting. This setting determines whether path validation will accept limited proxies that have been further delegated, i.e. certificate chains with a limited proxy followed by further proxies.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to set the limited proxy setting on
<br/>
<i>multiple_limited_proxy_ok</i> The value of the setting</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_callback_set_proxy_depth (<b>globus_gsi_callback_data_t</b> callback_data, int proxy_depth)</h3>
<p>Set the &quot;proxy chain&quot; depth. This function sets the number of proxies in the certificate chain.</p>

<p><b>Parameters</b></p>
<p><i>callback_data</i> The <b>globus_gsi_callback_data_t</b> to retrieve the depth from
<br/>
<i>proxy_depth</i> The &quot;proxy chain&quot; depth</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_callback from the source code.</p>
