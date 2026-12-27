---

title: "globus_gsi_proxy_handle_get_proxy_cert_info_openssl(3)"
name: "globus_gsi_proxy_handle_get_proxy_cert_info_openssl"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_proxy_handle_get_proxy_cert_info_openssl/"
description: "globus_gsi_proxy_handle – Handle Management"
---

<p>globus_gsi_proxy_handle – Handle Management</p>
<p> <br/> - Create/Destroy/Modify a GSI Proxy Handle.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct globus_l_gsi_proxy_handle_s * globus_gsi_proxy_handle_t
GSI Proxy Handle.</code></pre><h3>Functions</h3><p>globus_result_t globus_gsi_proxy_handle_init (globus_gsi_proxy_handle_t *handle, globus_gsi_proxy_handle_attrs_t handle_attrs) Initialize a GSI Proxy handle. globus_result_t globus_gsi_proxy_handle_get_req (globus_gsi_proxy_handle_t handle, X509_REQ **req) Get the certificate request from a GSI Proxy handle. globus_result_t globus_gsi_proxy_handle_get_private_key (globus_gsi_proxy_handle_t handle, EVP_PKEY **proxy_key) Get the private key from a GSI Proxy handle. globus_result_t globus_gsi_proxy_handle_get_type (globus_gsi_proxy_handle_t handle, globus_gsi_cert_utils_cert_type_t *type) Get Proxy Type. globus_result_t globus_gsi_proxy_handle_set_type (globus_gsi_proxy_handle_t handle, globus_gsi_cert_utils_cert_type_t type) Get Proxy Type. globus_result_t globus_gsi_proxy_handle_set_policy (globus_gsi_proxy_handle_t handle, const unsigned char *policy_data, int policy_length, int policy_language_NID) Set Policy. globus_result_t globus_gsi_proxy_handle_get_policy (globus_gsi_proxy_handle_t handle, unsigned char **policy_data, int *policy_length, int *policy_NID) Get Policy. globus_result_t globus_gsi_proxy_handle_add_extension (globus_gsi_proxy_handle_t handle, X509_EXTENSION *ext) Add X.509 Extensions. globus_result_t globus_gsi_proxy_handle_set_extensions (globus_gsi_proxy_handle_t handle, STACK_OF(X509_EXTENSION) *exts) Set X.509 Extensions. globus_result_t globus_gsi_proxy_handle_get_extensions (globus_gsi_proxy_handle_t handle, STACK_OF(X509_EXTENSION) **exts) Get X.509 Extensions. globus_result_t globus_gsi_proxy_handle_set_pathlen (globus_gsi_proxy_handle_t handle, long pathlen) Set Path Length. globus_result_t globus_gsi_proxy_handle_get_pathlen (globus_gsi_proxy_handle_t handle, int *pathlen) Get Path Length. globus_result_t globus_gsi_proxy_handle_get_time_valid (globus_gsi_proxy_handle_t handle, int *time_valid) Get Time Valid. globus_result_t globus_gsi_proxy_handle_set_time_valid (globus_gsi_proxy_handle_t handle, int time_valid) Set Time Valid. globus_result_t globus_gsi_proxy_handle_clear_cert_info (globus_gsi_proxy_handle_t handle) Clear Cert Info. globus_result_t globus_gsi_proxy_handle_get_proxy_cert_info_openssl (globus_gsi_proxy_handle_t handle, PROXY_CERT_INFO_EXTENSION **pci) Get Cert Info. globus_result_t globus_gsi_proxy_handle_set_proxy_cert_info_openssl (globus_gsi_proxy_handle_t handle, PROXY_CERT_INFO_EXTENSION *pci) Set Cert Info. globus_result_t globus_gsi_proxy_handle_get_signing_algorithm (globus_gsi_proxy_handle_t handle, const EVP_MD **signing_algorithm) Get Signing Algorithm. globus_result_t globus_gsi_proxy_handle_get_keybits (globus_gsi_proxy_handle_t handle, int *key_bits) Get Key Bits. globus_result_t globus_gsi_proxy_handle_get_init_prime (globus_gsi_proxy_handle_t handle, int *init_prime) Get Init Prime. globus_result_t globus_gsi_proxy_handle_get_clock_skew_allowable (globus_gsi_proxy_handle_t handle, int *skew) Get Clock Skew. globus_result_t globus_gsi_proxy_handle_get_key_gen_callback (globus_gsi_proxy_handle_t handle, void(**callback)(int, int, void *)) Get Callback for Creating Keys. globus_result_t globus_gsi_proxy_handle_get_common_name (globus_gsi_proxy_handle_t handle, char **common_name) Get/Set Proxy Common Name. globus_result_t globus_gsi_proxy_handle_set_is_limited (globus_gsi_proxy_handle_t handle, globus_bool_t is_limited) Set/Check Proxy Is Limited.</p><h2>Detailed Description</h2>
<p>Create/Destroy/Modify a GSI Proxy Handle.</p>
<p>Within the Globus GSI Proxy Library, all proxy operations require a handle parameter. Currently, only one proxy operation may be in progress at once per proxy handle.</p>

<p>This section defines operations to create, modify and destroy GSI Proxy handles.</p> <h2>Typedef Documentation</h2> <h3>typedef struct globus_l_gsi_proxy_handle_s* <b>globus_gsi_proxy_handle_t</b></h3>
<p>GSI Proxy Handle. An GSI Proxy handle is used to associate state with a group of operations. Handles can have immutable <b>attributes</b> associated with them. All proxy <b>operations </b> take a handle pointer as a parameter.</p>

<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_init()</b>, <b>globus_gsi_proxy_handle_destroy()</b>, <b>Handle Attributes</b></p> <h2>Function Documentation</h2> <h3>globus_result_t globus_gsi_proxy_handle_add_extension (<b>globus_gsi_proxy_handle_t</b> handle, X509_EXTENSION * ext)</h3>
<p>Add X.509 Extensions. Add an X.509 extension to the GSI Proxy handle to be added to certificate</p>

<p>This function adds a X.509 extension to the proxy certificate.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle for the proxy to which the extension should be added.
<br/>
<i>ext</i> The extension to be added.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the addition was successful, otherwise an error is returned.</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_get_extensions()</b></p>
<p><b>globus_gsi_proxy_handle_set_extensions()</b></p> <h3>globus_result_t globus_gsi_proxy_handle_clear_cert_info (<b>globus_gsi_proxy_handle_t</b> handle)</h3>
<p>Clear Cert Info. Clear the proxy cert info extension stored in the GSI Proxy handle.</p>

<p>This function clears proxy cert info extension related setting in the GSI Proxy handle.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle for which to clear the proxy cert info extension.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the handle is valid, otherwise an error is returned</p> <h3>globus_result_t globus_gsi_proxy_handle_get_clock_skew_allowable (<b>globus_gsi_proxy_handle_t</b> handle, int * skew)</h3>
<p>Get Clock Skew. Get the clock skew of the proxy handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to get the clock skew of
<br/>
<i>skew</i> The resulting clock skew</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case an error object identifier (in the form of a globus_result_t) is returned</p> <h3>globus_result_t globus_gsi_proxy_handle_get_common_name (<b>globus_gsi_proxy_handle_t</b> handle, char ** common_name)</h3>
<p>Get/Set Proxy Common Name. Get the proxy common name stored in the GSI Proxy handle.</p>

<p>This function retrieves the proxy common name from the GSI Proxy handle. The common name only impacts draft compliant proxies.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle from which to get the proxy common name.
<br/>
<i>common_name</i> Contains the proxy common name upon successful return. If the handle does not contain a common name, this parameter will be NULL upon return.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS upon success GLOBUS_GSI_PROXY_ERROR_WITH_HANDLE if handle is invalid</p> <h3>globus_result_t globus_gsi_proxy_handle_get_extensions (<b>globus_gsi_proxy_handle_t</b> handle, STACK_OF(X509_EXTENSION) ** exts)</h3>
<p>Get X.509 Extensions. Get the X.509 extensions from a GSI Proxy handle</p>

<p>This function returns the X.509 extensions from the proxy certificate.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle for the proxy from which the extensions should be retrieved.
<br/>
<i>exts</i> The variable to hold the extensions. The caller is responsible for freeing the extensions with sk_X509_EXTENSION_free() when they are done with them.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the retrieval was successful, otherwise an error is returned.</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_add_extension()</b></p>
<p><b>globus_gsi_proxy_handle_set_extensions()</b></p> <h3>globus_result_t globus_gsi_proxy_handle_get_init_prime (<b>globus_gsi_proxy_handle_t</b> handle, int * init_prime)</h3>
<p>Get Init Prime. Get the init prime of the proxy handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to get the init prime used in generating the key pair
<br/>
<i>init_prime</i> The resulting init prime</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case an error object identifier (in the form of a globus_result_t) is returned</p> <h3>globus_result_t globus_gsi_proxy_handle_get_key_gen_callback (<b>globus_gsi_proxy_handle_t</b> handle, void(** callback )(int, int, void *))</h3>
<p>Get Callback for Creating Keys. Get the callback for creating the public/private key pair</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The proxy handle to get the callback from
<br/>
<i>callback</i> Parameter used for returning the callback</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error object identifier</p> <h3>globus_result_t globus_gsi_proxy_handle_get_keybits (<b>globus_gsi_proxy_handle_t</b> handle, int * key_bits)</h3>
<p>Get Key Bits. Get the key bits used for the pub/private key pair of the proxy</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The proxy handle to get the key bits of
<br/>
<i>key_bits</i> key bits of the proxy handle</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_proxy_handle_get_pathlen (<b>globus_gsi_proxy_handle_t</b> handle, int * pathlen)</h3>
<p>Get Path Length. Get the path length from the GSI Proxy handle.</p>

<p>This function gets the path length that is being used in the proxy cert info extension.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to be interrogated.
<br/>
<i>pathlen</i> The maximum allowable path length</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the handle is valid, otherwise an error is returned</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_set_pathlen()</b></p> <h3>globus_result_t globus_gsi_proxy_handle_get_policy (<b>globus_gsi_proxy_handle_t</b> handle, unsigned char ** policy_data, int * policy_length, int * policy_NID)</h3>
<p>Get Policy. Get the policy from the GSI Proxy handle.</p>

<p>This function gets the policy that is being used in the proxy cert info extension.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to be interrogated.
<br/>
<i>policy_data</i> The policy data.
<br/>
<i>policy_length</i> The length of the returned policy
<br/>
<i>policy_NID</i> The NID of the policy language.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the handle is valid, otherwise an error is returned</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_set_policy()</b></p> <h3>globus_result_t globus_gsi_proxy_handle_get_private_key (<b>globus_gsi_proxy_handle_t</b> handle, EVP_PKEY ** proxy_key)</h3>
<p>Get the private key from a GSI Proxy handle. Copies the private key associated with the proxy handle to the value pointed to by the proxy_key parameter.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> The handle from which to get the private key
<br/>
<i>proxy_key</i> Parameter used to return the key. It is the users responsibility to free the returned key by calling EVP_PKEY_free().</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p>
<p><b>See also</b></p>
<p>globus_gsi_proxy_handle_set_private_key()</p> <h3>globus_result_t globus_gsi_proxy_handle_get_proxy_cert_info_openssl (<b>globus_gsi_proxy_handle_t</b> handle, PROXY_CERT_INFO_EXTENSION ** pci)</h3>
<p>Get Cert Info. Get the proxy cert info extension stored in the GSI Proxy handle.</p>

<p>This function retrieves the proxy cert info extension from the GSI Proxy handle.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle from which to get the proxy cert info extension.
<br/>
<i>pci</i> Contains the proxy cert info extension upon successful return. If the handle does not contain a pci extension, this parameter will be NULL upon return.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS upon success GLOBUS_GSI_PROXY_ERROR_WITH_HANDLE if handle is invalid GLOBUS_GSI_PROXY_ERROR_WITH_PROXYCERTINFO if the pci pointer is invalid or if the get failed.</p> <h3>globus_result_t globus_gsi_proxy_handle_get_req (<b>globus_gsi_proxy_handle_t</b> handle, X509_REQ ** req)</h3>
<p>Get the certificate request from a GSI Proxy handle. Copies the certificate request associated with the proxy handle to the req parameter.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle from which to get the certificate request
<br/>
<i>req</i> Parameter used to return the request. It is the users responsibility to free the returned request.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p>
<p><b>See also</b></p>
<p>globus_gsi_proxy_handle_set_req()</p> <h3>globus_result_t globus_gsi_proxy_handle_get_signing_algorithm (<b>globus_gsi_proxy_handle_t</b> handle, const EVP_MD ** signing_algorithm)</h3>
<p>Get Signing Algorithm. Get the signing algorithm used to sign the proxy cert request</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The proxy handle containing the type of signing algorithm used
<br/>
<i>signing_algorithm</i> signing algorithm of the proxy handle</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_proxy_handle_get_time_valid (<b>globus_gsi_proxy_handle_t</b> handle, int * time_valid)</h3>
<p>Get Time Valid. Get the validity time of the proxy</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The proxy handle to get the expiration date of
<br/>
<i>time_valid</i> expiration date of the proxy handle</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_proxy_handle_get_type (<b>globus_gsi_proxy_handle_t</b> handle, globus_gsi_cert_utils_cert_type_t * type)</h3>
<p>Get Proxy Type. Determine the type of proxy that will be generated when using this handle.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle from which to get the type
<br/>
<i>type</i> Parameter used to return the type.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_set_type()</b></p> <h3>globus_result_t globus_gsi_proxy_handle_init (<b>globus_gsi_proxy_handle_t</b> * handle, <b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs)</h3>
<p>Initialize a GSI Proxy handle. Initialize a proxy handle which can be used in subsequent operations. The handle may only be used in one sequence of operations at a time.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> A pointer to the handle to be initialized. If the handle is originally NULL, space is allocated for it. Otherwise, the current values of the handle are overwritten.
<br/>
<i>handle_attrs</i> Initial attributes to be used to create this handle.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p>
<p><b>See also</b></p>
<p>globus_gsi_proxy_handle_destroy()</p> <h3>globus_result_t globus_gsi_proxy_handle_set_extensions (<b>globus_gsi_proxy_handle_t</b> handle, STACK_OF(X509_EXTENSION) * exts)</h3>
<p>Set X.509 Extensions. Set the X.509 extensions from a GSI Proxy handle</p>

<p>This function sets the X.509 extensions for a proxy certificate.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle for the proxy from which the extension should be set.
<br/>
<i>exts</i> The extensions to be set. Can be NULL to clear extensions.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the addition was successful, otherwise an error is returned.</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_add_extension()</b></p>
<p><b>globus_gsi_proxy_handle_get_extensions()</b></p> <h3>globus_result_t globus_gsi_proxy_handle_set_is_limited (<b>globus_gsi_proxy_handle_t</b> handle, globus_bool_t is_limited)</h3>
<p>Set/Check Proxy Is Limited. Set the limited proxy flag on the proxy handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> the proxy handle
<br/>
<i>is_limited</i> boolean value to set on the proxy handle</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_proxy_handle_set_pathlen (<b>globus_gsi_proxy_handle_t</b> handle, long pathlen)</h3>
<p>Set Path Length. Set the path length to be used in the GSI Proxy handle.</p>

<p>This function sets the path length to be used in the proxy cert info extension.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to be modified.
<br/>
<i>pathlen</i> The maximum allowable path length</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the handle is valid, otherwise an error is returned</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_get_pathlen()</b></p> <h3>globus_result_t globus_gsi_proxy_handle_set_policy (<b>globus_gsi_proxy_handle_t</b> handle, const unsigned char * policy_data, int policy_length, int policy_language_NID)</h3>
<p>Set Policy. Set the policy to be used in the GSI Proxy handle.</p>

<p>This function sets the policy to be used in the proxy cert info extension.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to be modified.
<br/>
<i>policy_data</i> The policy data.
<br/>
<i>policy_length</i> The length of the policy data
<br/>
<i>policy_language_NID</i> The NID of the policy language.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the handle and its associated fields are valid otherwise an error is returned</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_get_policy()</b></p> <h3>globus_result_t globus_gsi_proxy_handle_set_proxy_cert_info_openssl (<b>globus_gsi_proxy_handle_t</b> handle, PROXY_CERT_INFO_EXTENSION * pci)</h3>
<p>Set Cert Info. Set the proxy cert info extension stored in the GSI Proxy handle.</p>

<p>This function sets the proxy cert info extension in the GSI Proxy handle.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle for which to set the proxy cert info extension.
<br/>
<i>pci</i> The proxy cert info extension to set.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GSI_PROXY_ERROR_WITH_HANDLE</i> Handle is invalid
<br/>
<i>GLOBUS_GSI_PROXY_ERROR_WITH_PROXYCERTINFO</i> pci pointer is invalid or if the set failed.</p> <h3>globus_result_t globus_gsi_proxy_handle_set_time_valid (<b>globus_gsi_proxy_handle_t</b> handle, int time_valid)</h3>
<p>Set Time Valid. Set the validity time of the proxy</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The proxy handle to set the expiration date for
<br/>
<i>time_valid</i> desired expiration date of the proxy</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_proxy_handle_set_type (<b>globus_gsi_proxy_handle_t</b> handle, globus_gsi_cert_utils_cert_type_t type)</h3>
<p>Get Proxy Type. Set the type of proxy that will be generated when using this handle. Note that this will have no effect when generating a proxy from a proxy. In that case the generated proxy will inherit the type of the parent.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle for which to set the type
<br/>
<i>type</i> Parameter used to pass the type.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_set_type()</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_proxy_core from the source code.</p>
