---

title: "globus_gram_protocol_pack_status_update_message_with_extensions(3)"
name: "globus_gram_protocol_pack_status_update_message_with_extensions"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gram_protocol_pack_status_update_message_with_extensions/"
description: "globus_gram_protocol_pack – Message Packing"
---

<p>globus_gram_protocol_pack – Message Packing</p>
<p> <br/> - Message Packing.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int globus_gram_protocol_pack_job_request (int job_state_mask, const char *callback_url, const char *rsl, globus_byte_t **query, globus_size_t *querysize) Pack a GRAM Job Request. int globus_gram_protocol_pack_job_request_reply (int status, const char *job_contact, globus_byte_t **reply, globus_size_t *replysize) Pack a GRAM reply message. int globus_gram_protocol_pack_job_request_reply_with_extensions (int status, const char *job_contact, globus_hashtable_t *extensions, globus_byte_t **reply, globus_size_t *replysize) Pack a GRAM reply message with extension attributes. int globus_gram_protocol_pack_status_request (const char *status_request, globus_byte_t **query, globus_size_t *querysize) Pack a GRAM query message. int globus_gram_protocol_pack_status_reply (int job_status, int failure_code, int job_failure_code, globus_byte_t **reply, globus_size_t *replysize) Pack a GRAM query reply message. int globus_gram_protocol_pack_status_reply_with_extensions (int job_status, int failure_code, int job_failure_code, globus_hashtable_t *extensions, globus_byte_t **reply, globus_size_t *replysize) Pack a GRAM query reply message with extensions. int globus_gram_protocol_pack_status_update_message (char *job_contact, int status, int failure_code, globus_byte_t **reply, globus_size_t *replysize) Pack a GRAM status update message. int globus_gram_protocol_pack_status_update_message_with_extensions (char *job_contact, int status, int failure_code, globus_hashtable_t *extensions, globus_byte_t **reply, globus_size_t *replysize) Pack a GRAM status update message with extensions. globus_gram_protocol_extension_t * globus_gram_protocol_create_extension (const char *attribute, const char *format,...) int globus_gram_protocol_pack_version_request (char **request, size_t *requestsize) Pack a GRAM version request message.</p><h2>Detailed Description</h2>
<p>Message Packing.</p>

 <h2>Function Documentation</h2> <h3><b>globus_gram_protocol_extension_t</b> * globus_gram_protocol_create_extension (const char * attribute, const char * format, ...)</h3>
<p>Create a GRAM5 protocol extension entry</p>

<p>Allocates a new GRAM5 protocol extension entry containing an attribute-value pair. The <i>attribute</i> parameter is copied into the extension, and the <i>format</i> parameter is a printf-style format string used to construct the value of the extension.</p>

<p>The caller is responsible for freeing the extension when done with it. The quoting rules described in <b>GRAM Protocol</b> must be implemented by the caller in the format string.</p>

<p><b>Parameters</b></p>
<p><i>attribute</i> Name of the extension attribute
<br/>
<i>format</i> Printf-style format string used along with the varargs to construct the extension's value string.</p>
<p><b>Return values</b></p>
<p><i>A</i> new GRAM5 extension structure, or NULL if a malloc error occurred.</p> <h3>int globus_gram_protocol_pack_job_request (int job_state_mask, const char * callback_url, const char * rsl, globus_byte_t ** query, globus_size_t * querysize)</h3>
<p>Pack a GRAM Job Request. The <b>globus_gram_protocol_pack_job_request()</b> function combines its parameters into a GRAM job request message body. The caller may frame and send the resulting message by calling <b>globus_gram_protocol_post()</b> or just frame it by calling <b>globus_gram_protocol_frame_request()</b> and send it by some other mechanism. The <b>globus_gram_protocol_pack_job_request()</b> function returns the packed message by modifying the <i>query</i> parameter to point to a new string containing the message. The caller is responsible for freeing that string.</p>

<p><b>Parameters</b></p>
<p><i>job_state_mask</i> The bitwise-or of the GRAM job states which the client would like to register for job state change callbacks.
<br/>
<i>callback_url</i> A callback contact string which will be contacted when a job state change which matches the <i>job_state_mask</i> occurs. This may be NULL, if the client does not wish to register a callback contact with this job request. Typically, this value is returned in the <i>url</i> parameter to <b>globus_gram_protocol_allow_attach()</b>.
<br/>
<i>rsl</i> An RSL string which contains the job request. This will be processed on the server side.
<br/>
<i>query</i> An output parameter which will be set to a new string containing the packed job request message. The caller must free this memory by calling free()
<br/>
<i>querysize</i> An output parameter which will be populated with the length of the job request message returned in <i>query</i>.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_pack_job_request()</b> returns GLOBUS_SUCCESS and modifies the <i>query</i> and <i>querysize</i> parameters to point to the values described above.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NULL_PARAMETER</i> Null parameter</p> <h3>int globus_gram_protocol_pack_job_request_reply (int status, const char * job_contact, globus_byte_t ** reply, globus_size_t * replysize)</h3>
<p>Pack a GRAM reply message. The <b>globus_gram_protocol_pack_job_request_reply()</b> function combines its parameters into a GRAM reply message body. The caller may frame and send the resulting message by calling <b>globus_gram_protocol_reply()</b> or just frame it by calling <b>globus_gram_protocol_frame_reply()</b> and send it by some other mechanism. The <b>globus_gram_protocol_pack_job_request_reply()</b> function returns the packed message by modifying the <i>reply</i> parameter to point to a new string containing the message. The caller is responsible for freeing that string.</p>

<p><b>Parameters</b></p>
<p><i>status</i> The job's failure code if the job failed, or 0, if the job request was processed successfully.
<br/>
<i>job_contact</i> A string containing the job contact string. This may be NULL, if the job request was not successful.
<br/>
<i>reply</i> A pointer which will be set to the packed reply string The caller must free this string by calling free().
<br/>
<i>replysize</i> A pointer which will be set to the length of the reply string.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_pack_job_request_reply()</b> returns <i>GLOBUS_SUCCESS</i> and modifies the <i>reply</i> and <i>replysize</i> parameters to point to the values described above. If an error occurs, an integer error code is returned and the values pointed to by <i>reply</i> and <i>replysize</i> are undefined.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_MALLOC_FAILED</i> Out of memory</p> <h3>int globus_gram_protocol_pack_job_request_reply_with_extensions (int status, const char * job_contact, globus_hashtable_t * extensions, globus_byte_t ** reply, globus_size_t * replysize)</h3>
<p>Pack a GRAM reply message with extension attributes. The <b>globus_gram_protocol_pack_job_request_reply_with_extensions()</b> function combines its parameters into a GRAM reply message body. The caller may frame and send the resulting message by calling <b>globus_gram_protocol_reply()</b> or just frame it by calling <b>globus_gram_protocol_frame_reply()</b> and send it by some other mechanism. The <b>globus_gram_protocol_pack_job_request_reply_with_extensions()</b> function returns the packed message by modifying the <i>reply</i> parameter to point to a new string containing the message. The caller is responsible for freeing that string.</p>

<p><b>Parameters</b></p>
<p><i>status</i> The job's failure code if the job failed, or 0, if the job request was processed successfully.
<br/>
<i>job_contact</i> A string containing the job contact string. This may be NULL, if the job request was not successful.
<br/>
<i>extensions</i> A pointer to a hash table keyed on a string attribute name with the hash values being pointers to <i></i><b>globus_gram_protocol_extension_t</b><i></i><b> structures. These will be encoded in the reply message after the standard attributes.</b>
<br/>
<i>reply</i> A pointer which will be set to the packed reply string The caller must free this string by calling free().
<br/>
<i>replysize</i> A pointer which will be set to the length of the reply string.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_pack_job_request_reply_with_extensions()</b> returns <i>GLOBUS_SUCCESS</i> and modifies the <i>reply</i> and <i>replysize</i> parameters to point to the values described above. If an error occurs, an integer error code is returned and the values pointed to by <i>reply</i> and <i>replysize</i> are undefined.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_MALLOC_FAILED</i> Out of memory</p> <h3>int globus_gram_protocol_pack_status_reply (int job_status, int failure_code, int job_failure_code, globus_byte_t ** reply, globus_size_t * replysize)</h3>
<p>Pack a GRAM query reply message. The <b>globus_gram_protocol_pack_status_reply()</b> function combines its parameters into a GRAM status reply message body. The caller may frame and send the resulting message by calling <b>globus_gram_protocol_reply()</b> or just frame it by calling <b>globus_gram_protocol_frame_reply()</b> and send it by some other mechanism. The <b>globus_gram_protocol_pack_status_reply()</b> function returns the packed message by modifying the <i>reply</i> parameter to point to a new string containing the message. The caller is responsible for freeing that string.</p>

<p><b>Parameters</b></p>
<p><i>job_status</i> The job's current <b>job state</b>.
<br/>
<i>failure_code</i> The error code generated by the query. This may be GLOBUS_SUCCESS if the query succeeded.
<br/>
<i>job_failure_code</i> The error code associated with the job if it has failed. This may be GLOBUS_SUCCESS if the job has not failed.
<br/>
<i>reply</i> An output parameter which will be set to a new string containing the packed reply message.
<br/>
<i>replysize</i> An output parameter which will be set to the length of the reply message returned in <i>reply</i>.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_pack_status_reply()</b> returns <i>GLOBUS_SUCCESS</i> and modifies the <i>reply</i> and <i>replysize</i> parameters to point to the values described above. If an error occurs, an integer error code is returned and the values pointed to by <i>reply</i> and <i>replysize</i> are undefined.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_MALLOC_FAILED</i> Out of memory</p> <h3>int globus_gram_protocol_pack_status_reply_with_extensions (int job_status, int failure_code, int job_failure_code, globus_hashtable_t * extensions, globus_byte_t ** reply, globus_size_t * replysize)</h3>
<p>Pack a GRAM query reply message with extensions. The <b>globus_gram_protocol_pack_status_reply_with_extensions()</b> function combines its parameters into a GRAM status reply message body. The caller may frame and send the resulting message by calling <b>globus_gram_protocol_reply()</b> or just frame it by calling <b>globus_gram_protocol_frame_reply()</b> and send it by some other mechanism. The <b>globus_gram_protocol_pack_status_reply_with_extensions()</b> function returns the packed message by modifying the <i>reply</i> parameter to point to a new string containing the message. The caller is responsible for freeing that string.</p>

<p><b>Parameters</b></p>
<p><i>job_status</i> The job's current <b>job state</b>.
<br/>
<i>failure_code</i> The error code generated by the query. This may be GLOBUS_SUCCESS if the query succeeded.
<br/>
<i>job_failure_code</i> The error code associated with the job if it has failed. This may be GLOBUS_SUCCESS if the job has not failed.
<br/>
<i>extensions</i> A pointer to a hash table containing the names and values of the protocol extensions to add to this message.
<br/>
<i>reply</i> An output parameter which will be set to a new string containing the packed reply message.
<br/>
<i>replysize</i> An output parameter which will be set to the length of the reply message returned in <i>reply</i>.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_pack_status_reply_with_extensions()</b> returns <i>GLOBUS_SUCCESS</i> and modifies the <i>reply</i> and <i>replysize</i> parameters to point to the values described above. If an error occurs, an integer error code is returned and the values pointed to by <i>reply</i> and <i>replysize</i> are undefined.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_MALLOC_FAILED</i> Out of memory</p> <h3>int globus_gram_protocol_pack_status_request (const char * status_request, globus_byte_t ** query, globus_size_t * querysize)</h3>
<p>Pack a GRAM query message. The <b>globus_gram_protocol_pack_status_request()</b> function combines its parameters into a GRAM status query message body. The caller may frame and send the resulting message by calling <b>globus_gram_protocol_post()</b> or just frame it by calling <b>globus_gram_protocol_frame_request()</b> and send it by some other mechanism. The <b>globus_gram_protocol_pack_status_request()</b> function returns the packed message by modifying the <i>query</i> parameter to point to a new string containing the message. The caller is responsible for freeing that string.</p>

<p><b>Parameters</b></p>
<p><i>status_request</i> A string containing the type of query message to send, including any query parameters. The valid strings supported by GRAM in GT5 are:</p><ul> <li>status</li> <li>register</li> <li>unregister</li> <li>signal</li> <li>renew</li> <li>cancel</li>
</ul>
<p><i>query</i> An output parameter which will be set to a new string containing the packed job query message. <br/> <i>querysize</i> An output parameter which will be set to the length of the job query message returned in <i>query</i>.</p> <p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_pack_status_request()</b> returns <i>GLOBUS_SUCCESS</i> and modifies the <i>query</i> and <i>querysize</i> parameters to point to the values described above. If an error occurs, an integer error code is returned and the values pointed to by <i>query</i> and <i>querysize</i> are undefined.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_MALLOC_FAILED</i> Out of memory</p> <h3>int globus_gram_protocol_pack_status_update_message (char * job_contact, int status, int failure_code, globus_byte_t ** reply, globus_size_t * replysize)</h3>
<p>Pack a GRAM status update message. The <b>globus_gram_protocol_pack_status_update_message()</b> function combines its parameters into a GRAM status update message body. The caller may frame and send the resulting message by calling <b>globus_gram_protocol_post()</b> or just frame it by calling <b>globus_gram_protocol_frame_request()</b> and send it by some other mechanism. The <b>globus_gram_protocol_pack_status_update_message()</b> function returns the packed message by modifying the <i>reply</i> parameter to point to a new string containing the message. The caller is responsible for freeing that string.</p>

<p><b>Parameters</b></p>
<p><i>job_contact</i> The job contact string associated with the job.
<br/>
<i>status</i> The job's current <b>job state</b>.
<br/>
<i>failure_code</i> The error associated with this job request if the <i>status</i> value is GLOBUS_GRAM_PROTOCOL_JOB_STATE_FAILED.
<br/>
<i>reply</i> An output parameter which will be set to a new string containing the packed status message. The caller must free this memory by calling free()
<br/>
<i>replysize</i> An output parameter which will be set to the length of the status message returned in <i>reply</i>.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_pack_status_update_message()</b> returns <i>GLOBUS_SUCCESS</i> and modifies the <i>reply</i> and <i>replysize</i> parameters as described above. If an error occurs, an integer error code is returned and the values pointed to by <i>reply</i> and <i>replysize</i> are undefined.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_MALLOC_FAILED</i> Out of memory</p> <h3>int globus_gram_protocol_pack_status_update_message_with_extensions (char * job_contact, int status, int failure_code, globus_hashtable_t * extensions, globus_byte_t ** reply, globus_size_t * replysize)</h3>
<p>Pack a GRAM status update message with extensions. The <b>globus_gram_protocol_pack_status_update_message_with_extensions()</b> function combines its parameters into a GRAM status update message body. The caller may frame and send the resulting message by calling <b>globus_gram_protocol_post()</b> or just frame it by calling <b>globus_gram_protocol_frame_request()</b> and send it by some other mechanism. The <b>globus_gram_protocol_pack_status_update_message_with_extensions()</b> function returns the packed message by modifying the <i>reply</i> parameter to point to a new string containing the message. The caller is responsible for freeing that string.</p>

<p><b>Parameters</b></p>
<p><i>job_contact</i> The job contact string associated with the job.
<br/>
<i>status</i> The job's current <b>job state</b>.
<br/>
<i>failure_code</i> The error associated with this job request if the <i>status</i> value is GLOBUS_GRAM_PROTOCOL_JOB_STATE_FAILED.
<br/>
<i>extensions</i> A pointer to a hash table keyed by extension attribute names with the values being pointers to <b>globus_gram_protocol_extension_t</b> structures.
<br/>
<i>reply</i> An output parameter which will be set to a new string containing the packed status message. The caller must free this memory by calling free()
<br/>
<i>replysize</i> An output parameter which will be set to the length of the status message returned in <i>reply</i>.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_pack_status_update_message_with_extensions()</b> returns <i>GLOBUS_SUCCESS</i> and modifies the <i>reply</i> and <i>replysize</i> parameters as described above. If an error occurs, an integer error code is returned and the values pointed to by <i>reply</i> and <i>replysize</i> are undefined.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_MALLOC_FAILED</i> Out of memory</p> <h3>int globus_gram_protocol_pack_version_request (char ** request, size_t * requestsize)</h3>
<p>Pack a GRAM version request message. The <b>globus_gram_protocol_pack_job_request()</b> function creates a copy of the GRAM version request. The caller may frame and send the resulting message by calling <b>globus_gram_protocol_post()</b> or just frame it by calling <b>globus_gram_protocol_frame_request()</b> and send it by some other mechanism. The <b>globus_gram_protocol_pack_version_request()</b> function returns the packed message by modifying the <i>request</i> parameter to point to a new string containing the message. The caller is responsible for freeing that string.</p>

<p><b>Parameters</b></p>
<p><i>request</i> An output parameter which will be set to a new string containing the packed version request message. The caller must free this memory by calling free().
<br/>
<i>requestsize</i> An output parameter which will be populated with the length of the version request message returned in <i>query</i>.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_pack_job_request()</b> returns GLOBUS_SUCCESS and modifies the <i>request</i> and <i>requestsize</i> parameters to point to the values described above. If an error occurs, <b>globus_gram_protocol_pack_version_request()</b> returns an integer error code and the values pointed to by <i>request</i> and <i>requestsize</i> are undefined.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NULL_PARAMETER</i> Null parameter
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_MALLOC_FAILED</i> Out of memory</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gram_protocol from the source code.</p>
