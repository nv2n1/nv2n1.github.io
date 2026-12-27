---

title: "globus_gram_client_job_contact_free(3)"
name: "globus_gram_client_job_contact_free"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gram_client_job_contact_free/"
description: "globus_gram_client – GRAM Client API"
---

<p>globus_gram_client – GRAM Client API</p>
<p> <br/> - GRAM Client API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Job state callbacks Job state callbacks. GRAM Job Functions GRAM Job Functions. GRAM Client Attribute Functions GRAM Client Attribute Functions.</p><h3>Functions</h3><p>void globus_gram_client_debug (void) Enable GRAM debugging. int globus_gram_client_version (void) Return GRAM protocol version. int globus_gram_client_set_credentials (gss_cred_id_t new_credentials) Set the default GRAM credential. const char * globus_gram_client_error_string (int error_code) Get a description of a a GRAM error code. int globus_gram_client_job_contact_free (char *job_contact) Free a job contact string. void globus_gram_client_job_info_destroy (globus_gram_client_job_info_t *info) Free memory associated with a globus_gram_client_job_info_t structure.</p><h2>Detailed Description</h2>
<p>GRAM Client API.</p>
<p>The resource management API provides function for requesting that a job be started or terminated, as well as for requesting information about the status of a job.</p> <h2>Function Documentation</h2> <h3>void globus_gram_client_debug (void )</h3>
<p>Enable GRAM debugging. The <b>globus_gram_client_debug()</b> function enables the displaying of internal GRAM debug messages to standard output. Most of the information printed by this debugging system is related to errors that occur during GRAM Client API functions. The messages printed to standard output are not structured in any way.</p> <h3>const char * globus_gram_client_error_string (int error_code)</h3>
<p>Get a description of a a GRAM error code. The <b>globus_gram_client_error_string()</b> function takes a GRAM error code value and returns the associated error code string. The string is statically allocated by the Globus GRAM Client library and should not be modified or freed. The string is intended to complete a sentence of the form &quot;[operation] failed because ...&quot;</p>

<p><b>Parameters</b></p>
<p><i>error_code</i> The error code to translate into a string.</p>
<p><b>Returns</b></p>
<p>The <b>globus_gram_client_error_string()</b> function returns a static string containing an explanation of the error.</p> <h3>int globus_gram_client_job_contact_free (char * job_contact)</h3>
<p>Free a job contact string. The <b>globus_gram_client_job_contact_free()</b> function frees a job contact string that was allocated by a call to one of the functions in the <b>globus_gram_client_job_request()</b> family. The free() function can be used in place of this function. After this function returns, the string pointed to by the <i>job_contact</i> parameter has an undefined value.</p>

<p><b>Parameters</b></p>
<p><i>job_contact</i> Pointer to a job contact string returned by a GRAM client API function.</p>
<p><b>Returns</b></p>
<p>This function always returns GLOBUS_SUCCESS.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success</p> <h3>void globus_gram_client_job_info_destroy (<b>globus_gram_client_job_info_t</b> * info)</h3>
<p>Free memory associated with a <b>globus_gram_client_job_info_t</b> structure. The <b>globus_gram_client_job_info_destroy()</b> function frees data pointed to by the <i>extensions</i> and <i>job_contact</i> fields of the <i></i><b>globus_gram_client_job_info_t</b><i></i><b> structure pointed to by the </b><i>info</i><b> parameter.</b></p>

<p><b>Parameters</b></p>
<p><i>info</i> A structure containing data to free.</p> <h3>int globus_gram_client_set_credentials (gss_cred_id_t new_credentials)</h3>
<p>Set the default GRAM credential. The <b>globus_gram_client_set_credentials()</b> function causes subsequent GRAM operations to use the GSSAPI credential <i>new_credentials</i>. These operations include job requests, job signals, callback registration, and job state callbacks. After this function returns, the caller must not use the credential, as it may be freed by GRAM when it is no longer needed.</p>

<p><b>Parameters</b></p>
<p><i>new_credentials</i> New GSSAPI credential to use.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_client_set_credentials()</b> returns GLOBUS_SUCCESS. There are no error values returned by this fucntion.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success</p> <h3>int globus_gram_client_version (void )</h3>
<p>Return GRAM protocol version. The <b>globus_gram_client_version()</b> function returns the version of the GRAM protocol understood by this implementation.</p>

<p><b>Returns</b></p>
<p>The integer protocol revision.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gram_client from the source code.</p>
