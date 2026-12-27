---

title: "globus_gsi_cred_verify_cert_chain_when(3)"
name: "globus_gsi_cred_verify_cert_chain_when"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_cred_verify_cert_chain_when/"
description: "globus_gsi_cred_handle – Credential Handle Management"
---

<p>globus_gsi_cred_handle – Credential Handle Management</p>
<p> <br/> - Credential Handle Management.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct globus_l_gsi_cred_handle_s * globus_gsi_cred_handle_t</code></pre><h3>Functions</h3><p>globus_result_t globus_gsi_cred_handle_init (globus_gsi_cred_handle_t *handle, globus_gsi_cred_handle_attrs_t handle_attrs) Initialize a Handle. globus_result_t globus_gsi_cred_handle_destroy (globus_gsi_cred_handle_t handle) Destroy the credential handle. globus_result_t globus_gsi_cred_handle_copy (globus_gsi_cred_handle_t source, globus_gsi_cred_handle_t *dest) Copy a handle. globus_result_t globus_gsi_cred_get_handle_attrs (globus_gsi_cred_handle_t handle, globus_gsi_cred_handle_attrs_t *attrs) Get the handle attributes. globus_result_t globus_gsi_cred_get_goodtill (globus_gsi_cred_handle_t cred_handle, time_t *goodtill) Get credential expiration. globus_result_t globus_gsi_cred_get_lifetime (globus_gsi_cred_handle_t cred_handle, time_t *lifetime) Get credential lifetime. globus_result_t globus_gsi_cred_get_key_bits (globus_gsi_cred_handle_t cred_handle, int *key_bits) Get credential strength. globus_result_t globus_gsi_cred_set_cert (globus_gsi_cred_handle_t handle, X509 *cert) Set the credential's certificate. globus_result_t globus_gsi_cred_get_cert (globus_gsi_cred_handle_t handle, X509 **cert) Get the credential's certificate. globus_result_t globus_gsi_cred_set_key (globus_gsi_cred_handle_t handle, EVP_PKEY *key) Set the credential's private key. globus_result_t globus_gsi_cred_get_key (globus_gsi_cred_handle_t handle, EVP_PKEY **key) Get the credential's private key. globus_result_t globus_gsi_cred_set_cert_chain (globus_gsi_cred_handle_t handle, STACK_OF(X509) *cert_chain) Set the certificate chain. globus_result_t globus_gsi_cred_get_cert_chain (globus_gsi_cred_handle_t handle, STACK_OF(X509) **cert_chain) Get the certificate chain. globus_result_t globus_gsi_cred_get_X509_subject_name (globus_gsi_cred_handle_t handle, X509_NAME **subject_name) Get credential subject name. globus_result_t globus_gsi_cred_get_X509_identity_name (globus_gsi_cred_handle_t handle, X509_NAME **identity_name) Get X.509 identity. globus_result_t globus_gsi_cred_get_subject_name (globus_gsi_cred_handle_t handle, char **subject_name) Get credential subject name. globus_result_t globus_gsi_cred_get_policies (globus_gsi_cred_handle_t handle, STACK_OF(OPENSSL_STRING) **policies) Get certificate chain policies. globus_result_t globus_gsi_cred_get_policy_languages (globus_gsi_cred_handle_t handle, STACK_OF(ASN1_OBJECT) **policy_languages) Get certificate chain policy languages. globus_result_t globus_gsi_cred_get_X509_issuer_name (globus_gsi_cred_handle_t handle, X509_NAME **issuer_name) Get credential issuer name object. globus_result_t globus_gsi_cred_get_issuer_name (globus_gsi_cred_handle_t handle, char **issuer_name) Get issuer name. globus_result_t globus_gsi_cred_get_identity_name (globus_gsi_cred_handle_t handle, char **identity_name) Get identity name. globus_result_t globus_gsi_cred_verify_cert_chain (globus_gsi_cred_handle_t cred_handle, globus_gsi_callback_data_t callback_data) Verify credential. globus_result_t globus_gsi_cred_verify_cert_chain_when (globus_gsi_cred_handle_t cred_handle, globus_gsi_callback_data_t callback_data_in, time_t check_time) Verify credential at a specific time. globus_result_t globus_gsi_cred_verify (globus_gsi_cred_handle_t handle) Verify a credential.</p><h2>Detailed Description</h2>
<p>Credential Handle Management.</p>
<p>Create/Destroy/Modify a GSI Credential Handle.</p>

<p>Within the Globus GSI Credential Library, all credential operations require a handle parameter. Currently only one operation may be in progress at once per credential handle.</p>

<p>This section defines operations to create, modify and destroy GSI Credential handles.</p> <h2>Typedef Documentation</h2> <h3>typedef struct globus_l_gsi_cred_handle_s* <b>globus_gsi_cred_handle_t</b></h3>
<p>GSI Credential Handle.</p>

<p>A GSI Credential handle keeps track of state relating to a credential. Handles can have immutable <b>attributes</b> associated with them. All credential <b>operations </b> take a credential handle pointer as a parameter.</p>

<p><b>See also</b></p>
<p><b>globus_gsi_cred_handle_init()</b>, <b>globus_gsi_cred_handle_destroy()</b>, <b>globus_gsi_cred_handle_attrs_t</b></p> <h2>Function Documentation</h2> <h3>globus_result_t globus_gsi_cred_get_cert (<b>globus_gsi_cred_handle_t</b> handle, X509 ** cert)</h3>
<p>Get the credential's certificate. Get the certificate of a credential</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle to get the certificate from
<br/>
<i>cert</i> The resulting X509 certificate, a duplicate of the certificate in the credential handle. This variable should be freed when the user is finished with it using the function X509_free.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, otherwise an error object id is returned</p> <h3>globus_result_t globus_gsi_cred_get_cert_chain (<b>globus_gsi_cred_handle_t</b> handle, STACK_OF(X509) ** cert_chain)</h3>
<p>Get the certificate chain. Get the certificate chain of the credential handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle containing the certificate chain to get
<br/>
<i>cert_chain</i> The certificate chain to set as a duplicate of the cert chain in the credential handle. This variable (or the variable it points to) needs to be freed when the user is finished with it using sk_X509_free.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, otherwise an error object id is returned</p> <h3>globus_result_t globus_gsi_cred_get_goodtill (<b>globus_gsi_cred_handle_t</b> cred_handle, time_t * goodtill)</h3>
<p>Get credential expiration. This function retrieves the expiration time of the credential contained in the handle</p>

<p><b>Parameters</b></p>
<p><i>cred_handle</i> The credential handle to retrieve the expiration time from
<br/>
<i>goodtill</i> Contains the expiration time on return</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error captured in a globus_result_t</p> <h3>globus_result_t globus_gsi_cred_get_handle_attrs (<b>globus_gsi_cred_handle_t</b> handle, <b>globus_gsi_cred_handle_attrs_t</b> * attrs)</h3>
<p>Get the handle attributes. This function retrieves a copy of the credential handle attributes</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle to retrieve the attributes from
<br/>
<i>attrs</i> Contains the credential attributes on return</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error captured in a globus_result_t</p> <h3>globus_result_t globus_gsi_cred_get_identity_name (<b>globus_gsi_cred_handle_t</b> handle, char ** identity_name)</h3>
<p>Get identity name. Get the identity's subject name from the credential handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle containing the certificate to get the identity of
<br/>
<i>identity_name</i> The identity certificate's subject name</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, otherwise an error object identifier is returned</p> <h3>globus_result_t globus_gsi_cred_get_issuer_name (<b>globus_gsi_cred_handle_t</b> handle, char ** issuer_name)</h3>
<p>Get issuer name. Get the issuer's subject name from the credential handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle containing the certificate to get the issuer of
<br/>
<i>issuer_name</i> The issuer certificate's subject name</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, otherwise an error object identifier is returned</p> <h3>globus_result_t globus_gsi_cred_get_key (<b>globus_gsi_cred_handle_t</b> handle, EVP_PKEY ** key)</h3>
<p>Get the credential's private key. Get the credential handle's private key</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle containing the private key to get
<br/>
<i>key</i> The private key which after this function returns is set to a duplicate of the private key of the credential handle. This variable needs to be freed by the user when it is no longer used via the function EVP_PKEY_free.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error object identifier</p> <h3>globus_result_t globus_gsi_cred_get_key_bits (<b>globus_gsi_cred_handle_t</b> cred_handle, int * key_bits)</h3>
<p>Get credential strength. This function retrieves the key strength of the credential contained in a handle</p>

<p><b>Parameters</b></p>
<p><i>cred_handle</i> The credential handle to retrieve the strength from
<br/>
<i>key_bits</i> Contains the number of bits in the key on return</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error captured in a globus_result_t</p> <h3>globus_result_t globus_gsi_cred_get_lifetime (<b>globus_gsi_cred_handle_t</b> cred_handle, time_t * lifetime)</h3>
<p>Get credential lifetime. This function retrieves the lifetime of the credential contained in a handle</p>

<p><b>Parameters</b></p>
<p><i>cred_handle</i> The credential handle to retrieve the lifetime from
<br/>
<i>lifetime</i> Contains the lifetime on return</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error captured in a globus_result_t</p> <h3>globus_result_t globus_gsi_cred_get_policies (<b>globus_gsi_cred_handle_t</b> handle, STACK_OF(OPENSSL_STRING) ** policies)</h3>
<p>Get certificate chain policies. Get the Policies from the Cert Chain in the handle. The policies will be null-terminated as they are added to the handle. If a policy for a cert in the chain doesn't exist, the string in the stack will be set to the static string GLOBUS_NULL_POLICIES</p>

<p><b>Parameters</b></p>
<p><i>handle</i> the handle to get the cert chain containing the policies
<br/>
<i>policies</i> the stack of policies retrieved from the handle's cert chain</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error object if an error occurred</p> <h3>globus_result_t globus_gsi_cred_get_policy_languages (<b>globus_gsi_cred_handle_t</b> handle, STACK_OF(ASN1_OBJECT) ** policy_languages)</h3>
<p>Get certificate chain policy languages. Get the policy languages from the cert chain in the handle.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> the handle to get the cert chain containing the policies
<br/>
<i>policy_languages</i> the stack of policies retrieved from the handle's cert chain</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error object if an error occurred</p> <h3>globus_result_t globus_gsi_cred_get_subject_name (<b>globus_gsi_cred_handle_t</b> handle, char ** subject_name)</h3>
<p>Get credential subject name. Get the credential handle's certificate subject name</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle containing the certificate to get the subject name of
<br/>
<i>subject_name</i> The subject name as a string. This should be freed using OPENSSL_free() when the user is finished with it</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, a error object id otherwise</p> <h3>globus_result_t globus_gsi_cred_get_X509_identity_name (<b>globus_gsi_cred_handle_t</b> handle, X509_NAME ** identity_name)</h3>
<p>Get X.509 identity. Get the identity's X.509 subject name from the credential handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle containing the certificate to get the identity from
<br/>
<i>identity_name</i> The identity certificate's X509 subject name</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, otherwise an error object identifier is returned</p> <h3>globus_result_t globus_gsi_cred_get_X509_issuer_name (<b>globus_gsi_cred_handle_t</b> handle, X509_NAME ** issuer_name)</h3>
<p>Get credential issuer name object. Get the credential handle's certificate issuer name</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle containing the certificate to get the issuer name of
<br/>
<i>issuer_name</i> The issuer name as an X509_NAME object. This should be freed using X509_NAME_free when the user is finished with it</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, a error object id otherwise</p> <h3>globus_result_t globus_gsi_cred_get_X509_subject_name (<b>globus_gsi_cred_handle_t</b> handle, X509_NAME ** subject_name)</h3>
<p>Get credential subject name. Get the credential handle's certificate subject name</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle containing the certificate to get the subject name of
<br/>
<i>subject_name</i> The subject name as an X509_NAME object. This should be freed using X509_NAME_free when the user is finished with it</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, a error object id otherwise</p> <h3>globus_result_t globus_gsi_cred_handle_copy (<b>globus_gsi_cred_handle_t</b> source, <b>globus_gsi_cred_handle_t</b> * dest)</h3>
<p>Copy a handle. Copies a credential handle.</p>

<p><b>Parameters</b></p>
<p><i>source</i> The handle to be copied
<br/>
<i>dest</i> The destination of the copy</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error captured in a globus_result_t</p> <h3>globus_result_t globus_gsi_cred_handle_destroy (<b>globus_gsi_cred_handle_t</b> handle)</h3>
<p>Destroy the credential handle. Destroys the credential handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle to be destroyed</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_cred_handle_init (<b>globus_gsi_cred_handle_t</b> * handle, <b>globus_gsi_cred_handle_attrs_t</b> handle_attrs)</h3>
<p>Initialize a Handle. Initializes a credential handle to be used credential handling functions. Takes a set of handle attributes that are immutable to the handle. The handle attributes are only pointed to by the handle, so the lifetime of the attributes needs to be as long as that of the handle.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to be initialized
<br/>
<i>handle_attrs</i> The immutable attributes of the handle</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error captured in a globus_result_t</p> <h3>globus_result_t globus_gsi_cred_set_cert (<b>globus_gsi_cred_handle_t</b> handle, X509 * cert)</h3>
<p>Set the credential's certificate. Set the Credential's Certificate. The X509 cert that is passed in should be a valid X509 certificate object</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle to set the certificate on
<br/>
<i>cert</i> The X509 cert to set in the cred handle. The cert passed in can be NULL which will set the cert in the handle to NULL, freeing the current cert in the handle.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error object id if an error</p> <h3>globus_result_t globus_gsi_cred_set_cert_chain (<b>globus_gsi_cred_handle_t</b> handle, STACK_OF(X509) * cert_chain)</h3>
<p>Set the certificate chain. Set the certificate chain of the credential handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle containing the certificate chain field to set
<br/>
<i>cert_chain</i> The certificate chain to set the handle's certificate chain to</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, otherwise an error object id is returned</p> <h3>globus_result_t globus_gsi_cred_set_key (<b>globus_gsi_cred_handle_t</b> handle, EVP_PKEY * key)</h3>
<p>Set the credential's private key. Set the private key of the credential handle.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle on which to set the key.
<br/>
<i>key</i> The private key to set the handle's key to. This value can be NULL, in which case the current handle's key is freed.</p> <h3>globus_result_t globus_gsi_cred_verify (<b>globus_gsi_cred_handle_t</b> handle)</h3>
<p>Verify a credential. This function checks that the certificate is signed by the public key of the issuer cert (the first cert in the chain). Note that this function DOES NOT check the private key or the public of the certificate, as stated in a previous version of the documentation.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The credential handle containing the certificate and key to be validated</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, otherwise an error object identifier is returned</p> <h3>globus_result_t globus_gsi_cred_verify_cert_chain (<b>globus_gsi_cred_handle_t</b> cred_handle, globus_gsi_callback_data_t callback_data)</h3>
<p>Verify credential. This function performs path validation on the certificate chain contained in the credential handle.</p>

<p><b>Parameters</b></p>
<p><i>cred_handle</i> The credential handle containing the certificate chain to be validated
<br/>
<i>callback_data</i> A initialized callback data structure</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, otherwise an error object identifier is returned</p> <h3>globus_result_t globus_gsi_cred_verify_cert_chain_when (<b>globus_gsi_cred_handle_t</b> cred_handle, globus_gsi_callback_data_t callback_data_in, time_t check_time)</h3>
<p>Verify credential at a specific time. This function performs path validation on the certificate chain contained in the credential handle. Expiration checks are done at the time given.</p>

<p><b>Parameters</b></p>
<p><i>cred_handle</i> The credential handle containing the certificate chain to be validated
<br/>
<i>callback_data_in</i> A callback data structure. If NULL, one will be initialized with only the default cert dir set.
<br/>
<i>check_time</i> Check if the cert chain was valid at this time. Set to 0 to use a time that the cert is valid, essentially bypassing the expiration check.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error, otherwise an error object identifier is returned</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_credential from the source code.</p>
