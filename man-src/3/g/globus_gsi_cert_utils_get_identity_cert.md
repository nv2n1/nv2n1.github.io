---

title: "globus_gsi_cert_utils_get_identity_cert(3)"
name: "globus_gsi_cert_utils_get_identity_cert"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_cert_utils_get_identity_cert/"
description: "globus_gsi_cert_utils – Globus GSI Certificate Handling Utilities"
---

<p>globus_gsi_cert_utils – Globus GSI Certificate Handling Utilities</p>
<p> <br/> - Globus GSI Certificate Handling Utilities.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Activation Activation. Cert Utils Constants Cert Utils Constants.</p><h3>Functions</h3><p>globus_result_t globus_gsi_cert_utils_make_time (const ASN1_TIME *ctm, time_t *newtime) Convert ASN1_TIME to time_t. globus_result_t globus_gsi_cert_utils_get_cert_type (X509 *cert, globus_gsi_cert_utils_cert_type_t *type) Get the X509 certificate type. globus_result_t globus_gsi_cert_utils_get_x509_name (const char *subject_string, int length, X509_NAME *x509_name) Get the certificate name. globus_result_t globus_gsi_cert_utils_get_base_name (X509_NAME *subject, STACK_OF(X509) *cert_chain) Get the base certificate name from a certificate chain. globus_result_t globus_gsi_cert_utils_get_eec (STACK_OF(X509) *cert_chain, X509 **eec) Get the end-entity certificate from a certificate chain. globus_result_t globus_gsi_cert_utils_get_identity_cert (STACK_OF(X509) *cert_chain, X509 **identity_cert) Get the identity certificate from a certificate chain.</p><h2>Detailed Description</h2>
<p>Globus GSI Certificate Handling Utilities.</p>
<p>The Globus GSI Certificate Handling Utilities library. This library contains helper functions for dealing with certificates.</p>

<ul> <li><b>Activation</b></li> <li><b>Globus GSI Certificate Handling Utilities</b></li> <li><b>Cert Utils Constants</b></li>
</ul> <h2>Function Documentation</h2> <h3>globus_result_t globus_gsi_cert_utils_get_base_name (X509_NAME * subject, STACK_OF(X509) * cert_chain)</h3>
<p>Get the base certificate name from a certificate chain. Get the base name of a proxy certificate. Given an X509 name, strip off the proxy related /CN components to get the base name of the certificate's subject</p>

<p><b>Parameters</b></p>
<p><i>subject</i> Pointer to an X509_NAME object which gets stripped
<br/>
<i>cert_chain</i> The certificate chain used to detect the number of CNs to strip. This is done by figuring out the number of proxies in the chain.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_cert_utils_get_cert_type (X509 * cert, <b>globus_gsi_cert_utils_cert_type_t</b> * type)</h3>
<p>Get the X509 certificate type. Determine the type of the given X509 certificate For the list of possible values returned, see <b>globus_gsi_cert_utils_cert_type_t</b>.</p>

<p><b>Parameters</b></p>
<p><i>cert</i> The X509 certificate
<br/>
<i>type</i> The returned X509 certificate type</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error captured in a globus_result_t</p> <h3>globus_result_t globus_gsi_cert_utils_get_eec (STACK_OF(X509) * cert_chain, X509 ** eec)</h3>
<p>Get the end-entity certificate from a certificate chain. Get the end-entity certificate associated with a certificate chain</p>

<p><b>Parameters</b></p>
<p><i>cert_chain</i> Certificate chain to inspect.
<br/>
<i>eec</i> Pointer to be set to the EEC value from within the cert chain. Must freed by the caller.</p> <h3>globus_result_t globus_gsi_cert_utils_get_identity_cert (STACK_OF(X509) * cert_chain, X509 ** identity_cert)</h3>
<p>Get the identity certificate from a certificate chain. Get the identity-providing certificate associated with a certificate chain. This may be an independent proxy or a end-entity certificate.</p>

<p><b>Parameters</b></p>
<p><i>cert_chain</i> Certificate chain to inspect.
<br/>
<i>identity_cert</i> Pointer to be set to the certificate value from within the cert chain. Must freed by the caller.</p> <h3>globus_result_t globus_gsi_cert_utils_get_x509_name (const char * subject_string, int length, X509_NAME * x509_name)</h3>
<p>Get the certificate name. Get the X509_NAME from a subject string. OpenSSL doesn't provide this function, probably because it shouldn't be used. If you are getting an X509_NAME from just a string, its impossible to verify its integrity.</p>

<p><b>Parameters</b></p>
<p><i>subject_string</i> The subject in the format: &quot;/O=Grid/OU=...&quot;
<br/>
<i>length</i> The length of the subject string
<br/>
<i>x509_name</i> The resulting X509_NAME object</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p> <h3>globus_result_t globus_gsi_cert_utils_make_time (const ASN1_TIME * ctm, time_t * newtime)</h3>
<p>Convert ASN1_TIME to time_t. Convert a ASN1_TIME structure to a time_t</p>

<p><b>Parameters</b></p>
<p><i>ctm</i> The ASN1_TIME to convert
<br/>
<i>newtime</i> The converted time</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or GLOBUS_FAILURE on error</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_cert_utils from the source code.</p>
