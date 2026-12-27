---

title: "globus_gass_copy_get_no_third_party_transfers(3)"
name: "globus_gass_copy_get_no_third_party_transfers"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gass_copy_get_no_third_party_transfers/"
description: "globus_gass_copy – GASS Copy"
---

<p>globus_gass_copy – GASS Copy</p>
<p> <br/> - Protocol-Independent File Transfer.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_gass_copy_handle_s Copy Handle. struct globus_gass_copy_attr_s Attributes. struct globus_gass_copy_handleattr_s Handle Attributes. struct globus_gass_copy_glob_stat_t Glob expanded entry information.</p><h3>Macros</h3><pre><code>#define GLOBUS_GASS_COPY_MODULE (&amp;globus_i_gass_copy_module)
Module Descriptor.</code></pre><h3>Typedefs</h3><pre><code>typedef void(* globus_gass_copy_performance_cb_t) (void *user_arg, globus_gass_copy_handle_t *handle, globus_off_t total_bytes, float instantaneous_throughput, float avg_throughput)
Performance Callback. typedef void(* globus_gass_copy_callback_t) (void *callback_arg, globus_gass_copy_handle_t *handle, globus_object_t *error)
Copy Callback. typedef struct globus_gass_copy_attr_s globus_gass_copy_attr_t
Attributes. typedef struct globus_gass_copy_handleattr_s globus_gass_copy_handleattr_t
Handle Attributes. typedef void(* globus_gass_copy_glob_entry_cb_t) (const char *url, const globus_gass_copy_glob_stat_t *info_stat, void *user_arg)
Gass copy glob entry callback.</code></pre><h3>Enumerations</h3><p>enum globus_gass_copy_status_t Status States. enum globus_gass_copy_url_mode_t URL Modes. enum globus_gass_copy_glob_entry_t</p><h3>Functions</h3><p>globus_result_t globus_gass_copy_handle_init (globus_gass_copy_handle_t *handle, globus_gass_copy_handleattr_t *attr) Initialize a GASS Copy handle. globus_result_t globus_gass_copy_handle_destroy (globus_gass_copy_handle_t *handle) Destroy a GASS Copy handle. globus_result_t globus_gass_copy_set_buffer_length (globus_gass_copy_handle_t *handle, int length) Set the size of the buffer to be used for doing transfers. globus_result_t globus_gass_copy_get_buffer_length (globus_gass_copy_handle_t *handle, int *length) Get the size of the transfer buffer. globus_result_t globus_gass_copy_set_no_third_party_transfers (globus_gass_copy_handle_t *handle, globus_bool_t no_third_party_transfers) Enable/Disable third-party transfers. globus_result_t globus_gass_copy_get_no_third_party_transfers (globus_gass_copy_handle_t *handle, globus_bool_t *no_third_party_transfers) Query third-party transfer status. globus_result_t globus_gass_copy_set_allocate (globus_gass_copy_handle_t *handle, globus_bool_t send_allo) Set allo on or off. globus_result_t globus_gass_copy_set_stat_on_expand (globus_gass_copy_handle_t *handle, globus_bool_t always_stat) Make globus_gass_copy_expand_url() always send stat info. globus_result_t globus_gass_copy_set_checksum_algo (globus_gass_copy_handle_t *handle, char *algo, globus_gass_copy_handle_t *cksm_handle) Stores the checksum algorithm to use with all checksum operations. globus_result_t globus_gass_copy_set_checksum (globus_gass_copy_handle_t *handle, char *cksm) Copies the checksum to the handle's checksum parameter. globus_result_t globus_gass_copy_set_partial_offsets (globus_gass_copy_handle_t *handle, globus_off_t offset, globus_off_t end_offset) Set partial file offsets. globus_result_t globus_gass_copy_get_partial_offsets (globus_gass_copy_handle_t *handle, globus_off_t *offset, globus_off_t *end_offset) Get partial transfer offsets. globus_result_t globus_gass_copy_attr_init (globus_gass_copy_attr_t *attr) Initialize an attribute structure. globus_result_t globus_gass_copy_attr_set_ftp (globus_gass_copy_attr_t *attr, globus_ftp_client_operationattr_t *ftp_attr) Set the attributes for ftp/gsiftp transfers. globus_result_t globus_gass_copy_attr_set_io (globus_gass_copy_attr_t *attr, globus_io_attr_t *io_attr) Set file transfers attributes. globus_result_t globus_gass_copy_attr_set_gass (globus_gass_copy_attr_t *attr, globus_gass_transfer_requestattr_t *gass_attr) Set the http/https attributes. globus_result_t globus_gass_copy_get_url_mode (char *url, globus_gass_copy_url_mode_t *mode) Get URL scheme. globus_result_t globus_gass_copy_register_performance_cb (globus_gass_copy_handle_t *handle, globus_gass_copy_performance_cb_t callback, void *user_arg) Register a performance information callback. globus_result_t globus_gass_copy_get_status (globus_gass_copy_handle_t *handle, globus_gass_copy_status_t *status) Get the status code of a transfer. const char * globus_gass_copy_get_status_string (globus_gass_copy_handle_t *handle) Get the status string of a transfer. globus_result_t globus_gass_copy_url_to_url (globus_gass_copy_handle_t *handle, char *source_url, globus_gass_copy_attr_t *source_attr, char *dest_url, globus_gass_copy_attr_t *dest_attr) Blocking Transfer between URLs. globus_result_t globus_gass_copy_url_to_handle (globus_gass_copy_handle_t *handle, char *source_url, globus_gass_copy_attr_t *source_attr, globus_io_handle_t *dest_handle) Blocking Transfer from an URL to an IO handle. globus_result_t globus_gass_copy_handle_to_url (globus_gass_copy_handle_t *handle, globus_io_handle_t *source_handle, char *dest_url, globus_gass_copy_attr_t *dest_attr) Blocking transfer from an IO handle to an URL. globus_result_t globus_gass_copy_register_url_to_url (globus_gass_copy_handle_t *handle, char *source_url, globus_gass_copy_attr_t *source_attr, char *dest_url, globus_gass_copy_attr_t *dest_attr, globus_gass_copy_callback_t callback_func, void *callback_arg) globus_result_t globus_gass_copy_register_url_to_handle (globus_gass_copy_handle_t *handle, char *source_url, globus_gass_copy_attr_t *source_attr, globus_io_handle_t *dest_handle, globus_gass_copy_callback_t callback_func, void *callback_arg) Nonblocking transfer from an URL to an IO handle. globus_result_t globus_gass_copy_register_handle_to_url (globus_gass_copy_handle_t *handle, globus_io_handle_t *source_handle, char *dest_url, globus_gass_copy_attr_t *dest_attr, globus_gass_copy_callback_t callback_func, void *callback_arg) globus_result_t globus_gass_copy_cache_url_state (globus_gass_copy_handle_t *handle, char *url) Cache connections to an FTP or GridFTP server. globus_result_t globus_gass_copy_flush_url_state (globus_gass_copy_handle_t *handle, char *url) Remove an FTP or GridFTP cached connection. globus_result_t globus_gass_copy_set_user_pointer (globus_gass_copy_handle_t *handle, void *user_pointer) Set the user pointer in a handle. globus_result_t globus_gass_copy_get_user_pointer (globus_gass_copy_handle_t *handle, void **user_data) Get the user pointer in a handle. globus_result_t globus_gass_copy_cancel (globus_gass_copy_handle_t *handle, globus_gass_copy_callback_t cancel_callback, void *cancel_callback_arg) Cancel a transfer. globus_result_t globus_gass_copy_glob_expand_url (globus_gass_copy_handle_t *handle, const char *url, globus_gass_copy_attr_t *attr, globus_gass_copy_glob_entry_cb_t entry_cb, void *user_arg) Expand globbed url. globus_result_t globus_gass_copy_mkdir (globus_gass_copy_handle_t *handle, char *url, globus_gass_copy_attr_t *attr) Make directory.</p><h2>Detailed Description</h2>
<p>Protocol-Independent File Transfer.</p>
<p>The Globus GASS Copy library is motivated by the desire to provide a uniform interface to transfer files specified by different protocols.</p>

<p>The goals in doing this are to:</p>

<ul> <li>Provide a robust way to describe and apply file transfer properties for a variety of protocols. These include the standard HTTP, FTP and GSIFTP options. Some of the new file transfer capabilities in GSIFTP are parallel, striping, authentication and TCP buffer sizing.</li> <li>Provide a service to support nonblocking file transfer and handle asynchronous file and network events.</li> <li>Provide a simple and portable way to implement file transfers.</li>
</ul>
<p>Any program that uses Globus GASS Copy functions must include &quot;globus_gass_copy.h&quot;.</p>

<p>Globus GASS Copy uses standard Globus module activation and deactivation. Before any Globus GASS Copy functions are called, the following function must be called:</p>

<pre>globus_module_activate(GLOBUS_GASS_COPY_MODULE)</pre>
<p>This function returns GLOBUS_SUCCESS if Globus GASS Copy was successfully initialized, and you are therefore allowed to subsequently call Globus GASS Copy functions. Otherwise, an error code is returned, and Globus GASS Copy functions should not be subsequently called. This function may be called multiple times.</p>

<p>To deactivate Globus GASS Copy, the following function must be called:</p>

<pre>globus_module_deactivate(GLOBUS_GASS_COPY_MODULE)</pre>
<p>This function should be called once for each time Globus GASS Copy was activated.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>globus_gass_copy_attr_s</b> <b>globus_gass_copy_attr_t</b></h3>
<p>Attributes. Contains any/all attributes that are required to perform the supported transfer methods (ftp, gass, io).</p> <h3>typedef void(* globus_gass_copy_callback_t) (void *callback_arg, globus_gass_copy_handle_t *handle, globus_object_t *error)</h3>
<p>Copy Callback. Signature of a callback from globus_gass_copy_register_*() functions. (nonblocking transfer functions)</p> <h3>typedef void(* globus_gass_copy_glob_entry_cb_t) (const char *url, const <b>globus_gass_copy_glob_stat_t</b> *info_stat, void *user_arg)</h3>
<p>Gass copy glob entry callback. This callback is passed as a parameter to <b>globus_gass_copy_glob_expand_url()</b>. It is called once for each entry that the original expands to.</p>

<p><b>Parameters</b></p>
<p><i>url</i> The full url to the expanded entry. A directory entry will end in a forward slash '/'.
<br/>
<i>info_stat</i> A pointer to a <b>globus_gass_copy_glob_stat_t</b> containing information about the entry.
<br/>
<i>user_arg</i> The user_arg passed to globus_gass_copy_glob_expand()</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_glob_stat_t</b>, <b>globus_gass_copy_glob_expand_url</b></p> <h3>typedef struct <b>globus_gass_copy_handleattr_s</b> <b>globus_gass_copy_handleattr_t</b></h3>
<p>Handle Attributes. Contains any/all attributes that are required to create lower-level handles (ftp, gass, io).</p> <h3>typedef void(* globus_gass_copy_performance_cb_t) (void *user_arg, globus_gass_copy_handle_t *handle, globus_off_t total_bytes, float instantaneous_throughput, float avg_throughput)</h3>
<p>Performance Callback. This callback is registered with 'globus_gass_copy_register_performance_cb' It will be called during a transfer to supply performance information on current transfer. Its frequency will be at most one per second, but it is possible to receive no callbacks. This is possible in very short transfers and in ftp transfers in which the server does not provide performance information.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> the gass copy handle this transfer is occurring on
<br/>
<i>user_arg</i> a user pointer registered with 'globus_gass_copy_register_performance_cb'
<br/>
<i>total_bytes</i> the total number of bytes transfer so far
<br/>
<i>instantaneous_throughput</i> instantaneous rate of transfer (since last callback or start) (bytes / sec)
<br/>
<i>avg_throughput</i> the avg thoughput calculated since the start of the transfer (bytes / sec)</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n/a</dd>
</dl> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_gass_copy_glob_entry_t</b></h3>
<p>globbed entry types</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_gass_copy_attr_init (<b>globus_gass_copy_attr_t</b> * attr)</h3>
<p>Initialize an attribute structure. The <b>globus_gass_copy_attr_t</b> can be used to pass the globus_gass_copy library information about how a transfer should be performed. It must first be initialized by calling this function. Then any or all of the following functions may be called to set attributes associated with a particular protocol: <b>globus_gass_copy_attr_set_ftp()</b>, <b>globus_gass_copy_attr_set_gass()</b>, <b>globus_gass_copy_attr_set_io()</b>. Any function which takes a <b>globus_gass_copy_attr_t</b> as an argument will also accept GLOBUS_NULL, in which case the appropriate set of default attributes will be used.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute structure to be initialized</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_attr_set_ftp()</b>, <b>globus_gass_copy_attr_set_gass()</b>, <b>globus_gass_copy_attr_set_io()</b>, <b>globus_gass_copy_get_url_mode()</b>.</p> <h3>globus_result_t globus_gass_copy_attr_set_ftp (<b>globus_gass_copy_attr_t</b> * attr, globus_ftp_client_operationattr_t * ftp_attr)</h3>
<p>Set the attributes for ftp/gsiftp transfers. In order to specify attributes for ftp/gsiftp transfers, a globus_ftp_client_operationattr_t should be initialized and its values set using the appropriate globus_ftp_client_operationattr_* functions. The globus_ftp_client_operationattr_t * can then be passed to the <b>globus_gass_copy_attr_t</b> via this function.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> A globus_gass_copy attribute structure
<br/>
<i>ftp_attr</i> The ftp/gsiftp attributes to be used</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_attr_init()</b>, <b>globus_gass_copy_attr_set_gass()</b>, <b>globus_gass_copy_attr_set_io()</b>, <b>globus_gass_copy_get_url_mode()</b>, globus_ftp_client_operationattr_*</p> <h3>globus_result_t globus_gass_copy_attr_set_gass (<b>globus_gass_copy_attr_t</b> * attr, globus_gass_transfer_requestattr_t * gass_attr)</h3>
<p>Set the http/https attributes. In order to specify attributes for http/https transfers, a globus_gass_transfer_requestattr_t should be initialized and its values set using the appropriate globus_gass_transfer_requestattr_* functions. The globus_gass_transfer_requestattr_t can then be passed to the <b>globus_gass_copy_attr_t</b> via this function.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> A globus_gass_copy attribute structure
<br/>
<i>gass_attr</i> The http/https attributes to be used</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_attr_init()</b>, <b>globus_gass_copy_attr_set_io()</b>, <b>globus_gass_copy_attr_set_ftp()</b>, <b>globus_gass_copy_get_url_mode()</b>, globus_gass_transfer_requestattr_*</p> <h3>globus_result_t globus_gass_copy_attr_set_io (<b>globus_gass_copy_attr_t</b> * attr, globus_io_attr_t * io_attr)</h3>
<p>Set file transfers attributes. In order to specify attributes for file transfers, a globus_io_attr_t should be initialized and its values set using the appropriate globus_io_attr_* functions. The globus_io_attr_t can then be passed to the <b>globus_gass_copy_attr_t</b> via this function.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> A globus_gass_copy attribute structure
<br/>
<i>io_attr</i> The file attributes to be used</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_attr_init()</b>, <b>globus_gass_copy_attr_set_gass()</b>, <b>globus_gass_copy_attr_set_ftp()</b>, <b>globus_gass_copy_get_url_mode()</b>, globus_io_attr_*</p> <h3>globus_result_t globus_gass_copy_cache_url_state (globus_gass_copy_handle_t * handle, char * url)</h3>
<p>Cache connections to an FTP or GridFTP server. Explicitly cache connections to URL server. When an URL is cached, the connection to the URL server will not be closed after a file transfer completes.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Handle which will contain a cached connection to the URL server.
<br/>
<i>url</i> The URL of the FTP or GSIFTP server to cache.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p> <h3>globus_result_t globus_gass_copy_flush_url_state (globus_gass_copy_handle_t * handle, char * url)</h3>
<p>Remove an FTP or GridFTP cached connection. Explicitly remove a cached connection to an FTP or GSIFTP server. If an idle connection to an FTP server exists, it will be closed.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Handle which contains a cached connection to the URL server.
<br/>
<i>url</i> The URL of the FTP or GSIFTP server to remove.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p> <h3>globus_result_t globus_gass_copy_get_buffer_length (globus_gass_copy_handle_t * handle, int * length)</h3>
<p>Get the size of the transfer buffer. This function allows the user to get the size of the buffer that is being used for doing transfers.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Get the buffer length for transfers associated with this handle.
<br/>
<i>length</i> The length, in bytes, of the buffer.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p> <h3>globus_result_t globus_gass_copy_get_no_third_party_transfers (globus_gass_copy_handle_t * handle, globus_bool_t * no_third_party_transfers)</h3>
<p>Query third-party transfer status. This function allows the user to see if third-party transfers are turned on or off for ftp to ftp transfers associated with a particular handle. This is often desired if one of the servers involved in the transfer does not allow third-party transfers.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> See if third-party transfers are turned on or off for transfers associated with this handle. They are on by default.
<br/>
<i>no_third_party_transfers</i> GLOBUS_FALSE if third-party transfers should be used. GLOBUS_TRUE if third-party transfers should not be used.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p> <h3>globus_result_t globus_gass_copy_get_partial_offsets (globus_gass_copy_handle_t * handle, globus_off_t * offset, globus_off_t * end_offset)</h3>
<p>Get partial transfer offsets. This function allows the user to get the offsets that are being used for doing partial transfers. An offset of -1 means partial transfers are disabled.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Get the offsets for partial transfers associated with this handle.
<br/>
<i>offset</i> The starting offset for the partial transfer.
<br/>
<i>end_offset</i> The ending offset for the partial transfer.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p> <h3>globus_result_t globus_gass_copy_get_status (globus_gass_copy_handle_t * handle, <b>globus_gass_copy_status_t</b> * status)</h3>
<p>Get the status code of a transfer. Get the status of the last transfer to be initiated using the given handle. Only one transfer can be active on a handle at a given time, therefore new transfers may only be initiated when the current status is one of the following: GLOBUS_GASS_COPY_STATUS_NONE, GLOBUS_GASS_COPY_STATUS_DONE_SUCCESS, GLOBUS_GASS_COPY_STATUS_DONE_FAILURE, GLOBUS_GASS_COPY_STATUS_DONE_CANCELLED</p>

<p><b>Parameters</b></p>
<p><i>handle</i> A globus_gass_copy_handle
<br/>
<i>status</i> Will be one of the following: GLOBUS_GASS_COPY_STATUS_NONE (No transfers have been initiated using this handle.) GLOBUS_GASS_COPY_STATUS_PENDING (A transfer is currently being set up.) GLOBUS_GASS_COPY_STATUS_TRANSFER_IN_PROGRESS (There is currently a transfer in progress.) GLOBUS_GASS_COPY_STATUS_CANCEL (The last transfer initiated using this handle has been cancelled by the user before completing, and is in the process of being cleaned up.) GLOBUS_GASS_COPY_STATUS_FAILURE (The last transfer initiated using this handle failed, and is in the process of being cleaned up.) GLOBUS_GASS_COPY_STATUS_DONE_SUCCESS (The last transfer initiated using this handle has completed successfully.) GLOBUS_GASS_COPY_STATUS_DONE_FAILURE (The last transfer initiated using this handle failed and has finished cleaning up.) GLOBUS_GASS_COPY_STATUS_DONE_CANCELLED (The last transfer initiated using this handle was cancelled and has finished cleaning up.)</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p> <h3>const char * globus_gass_copy_get_status_string (globus_gass_copy_handle_t * handle)</h3>
<p>Get the status string of a transfer. Get the status of the last transfer to be initiated using the given handle. Only one transfer can be active on a handle at a given time, therefore new transfers may only be initiated when the current status is one of the following: GLOBUS_GASS_COPY_STATUS_NONE, GLOBUS_GASS_COPY_STATUS_DONE_SUCCESS, GLOBUS_GASS_COPY_STATUS_DONE_FAILURE, GLOBUS_GASS_COPY_STATUS_DONE_CANCELLED</p>

<p><b>Parameters</b></p>
<p><i>handle</i> A globus_gass_copy_handle</p>
<p><b>Returns</b></p>
<p>Returns a pointer to a character string describing the current status</p> <h3>globus_result_t globus_gass_copy_get_url_mode (char * url, <b>globus_gass_copy_url_mode_t</b> * mode)</h3>
<p>Get URL scheme. This function enables the user to determine what protocol will be used to transfer data to/from a particular url. This information can then be used to specify the appropriate attributes when initiating a transfer.</p>

<p><b>Parameters</b></p>
<p><i>url</i> The URL for schema checking
<br/>
<i>mode</i> the filled in schema type of the URL param</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_attr_init()</b>, <b>globus_gass_copy_attr_set_io()</b>, <b>globus_gass_copy_attr_set_ftp()</b>, globus_gass_copy_set_gass()</p> <h3>globus_result_t globus_gass_copy_glob_expand_url (globus_gass_copy_handle_t * handle, const char * url, <b>globus_gass_copy_attr_t</b> * attr, <b>globus_gass_copy_glob_entry_cb_t</b> entry_cb, void * user_arg)</h3>
<p>Expand globbed url. This function expands wildcards in a globbed url, and calls entry_cb() on each one.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> A gass copy handle to use for the operation.
<br/>
<i>url</i> The URL to expand. The URL may be an ftp, gsiftp or file URL. Wildcard characters supported are '?' '*' '[ ]' in the filename portion of the url.
<br/>
<i>attr</i> Gass copy attributes for this operation.
<br/>
<i>entry_cb</i> Function to call with information about each entry
<br/>
<i>user_arg</i> An argument to pass to entry_cb()</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp, gsiftp or file url</li>
</ul> <h3>globus_result_t globus_gass_copy_handle_destroy (globus_gass_copy_handle_t * handle)</h3>
<p>Destroy a GASS Copy handle. Destroy a gass_copy_handle, which was initialized using <b>globus_gass_copy_handle_init()</b>, that will no longer be used for doing transfers. Once the handle is destroyed, no further transfers should be associated with it.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to be destroyed</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_handle_init()</b>, globus_ftp_client_handle_destroy()</p> <h3>globus_result_t globus_gass_copy_handle_init (globus_gass_copy_handle_t * handle, <b>globus_gass_copy_handleattr_t</b> * attr)</h3>
<p>Initialize a GASS Copy handle. A globus_gass_copy_handle must be initialized before any transfers may be associated with it. This function initializes a globus_gass_copy_handle to be used for doing transfers, this includes initializing a globus_ftp_client_handle which will be used for doing any ftp/gsiftp transfers. The same handle may be used to perform multiple, consecutive transfers. However, there can only be one transfer associated with a particular handle at any given time. After all transfers to be associated with this handle have completed, the handle should be destroyed by calling <b>globus_gass_copy_handle_destroy()</b>.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to be initialized
<br/>
<i>attr</i> The handle attributes used to use with this handle</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_handle_destroy()</b> , globus_gass_copy_handleattr_init(), globus_ftp_client_hande_init()</p> <h3>globus_result_t globus_gass_copy_handle_to_url (globus_gass_copy_handle_t * handle, globus_io_handle_t * source_handle, char * dest_url, <b>globus_gass_copy_attr_t</b> * dest_attr)</h3>
<p>Blocking transfer from an IO handle to an URL.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> The handle to perform the copy operation
<br/>
<i>source_handle</i> transfer data from this IO handle
<br/>
<i>dest_url</i> transfer data to this URL
<br/>
<i>dest_attr</i> Attributes describing how the transfer to the destination should be done</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if the transfer was completed successfully, or a result pointing to an object of one of the the following error types:</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_GASS_COPY_ERROR_TYPE_NULL_PARAMETER</i> The handle was equal to GLOBUS_NULL, so the transfer could not processed.
<br/>
<i>GLOBUS_GASS_COPY_ERROR_TYPE_next_error</i> next error description</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_url_to_url()</b> <b>globus_gass_copy_url_to_handle()</b></p> <h3>globus_result_t globus_gass_copy_mkdir (globus_gass_copy_handle_t * handle, char * url, <b>globus_gass_copy_attr_t</b> * attr)</h3>
<p>Make directory. This function creates a directory given a ftp or file url.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> A gass copy handle to use for the mkdir operation.
<br/>
<i>url</i> The URL for the directory to create. The URL may be an ftp, gsiftp or file URL.
<br/>
<i>attr</i> Gass copy attributes for this operation.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp, gsiftp or file url</li> <li>the directory could not be created</li>
</ul> <h3>globus_result_t globus_gass_copy_register_handle_to_url (globus_gass_copy_handle_t * handle, globus_io_handle_t * source_handle, char * dest_url, <b>globus_gass_copy_attr_t</b> * dest_attr, <b>globus_gass_copy_callback_t</b> callback_func, void * callback_arg)</h3>
<p>Nonblocking Transfer From an IO handle to an URL</p>

<p>This functions initiates a transfer from an IO handle to destination URL, then returns immediately.</p>

<p>When the transfer is completed or if the transfer is aborted, the callback_func will be invoked with the final status of the transfer.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to perform the copy operation
<br/>
<i>source_handle</i> transfer data from this IO handle
<br/>
<i>dest_url</i> transfer data to this URL
<br/>
<i>dest_attr</i> Attributes describing how the transfer to the destination should be done
<br/>
<i>callback_func</i> Callback to be invoked once the transfer is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the callback_func.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if the transfer was initiated successfully, or a result pointing to an object of one of the the following error types:</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_GASS_COPY_ERROR_TYPE_NULL_PARAMETER</i> The handle was equal to GLOBUS_NULL, so the transfer could not processed.
<br/>
<i>GLOBUS_GASS_COPY_ERROR_TYPE_next_error</i> next error description</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_register_url_to_url()</b>, <b>globus_gass_copy_register_url_to_handle()</b></p> <h3>globus_result_t globus_gass_copy_register_performance_cb (globus_gass_copy_handle_t * handle, <b>globus_gass_copy_performance_cb_t</b> callback, void * user_arg)</h3>
<p>Register a performance information callback. Use this to register a performance information callback. You change or set to GLOBUS_NULL the callback any time a transfer is not occurring.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> an initialized gass copy handle for which you would like to see performance info
<br/>
<i>callback</i> the performance callback
<br/>
<i>user_arg</i> a user pointer that will be passed to all callbacks for a given handle</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>error on a NULL or busy handle</li>
</ul> <p><b>See also</b></p>
<p><b>globus_gass_copy_performance_cb_t</b></p> <h3>globus_result_t globus_gass_copy_register_url_to_handle (globus_gass_copy_handle_t * handle, char * source_url, <b>globus_gass_copy_attr_t</b> * source_attr, globus_io_handle_t * dest_handle, <b>globus_gass_copy_callback_t</b> callback_func, void * callback_arg)</h3>
<p>Nonblocking transfer from an URL to an IO handle. This functions initiates a transfer from source URL to an IO handle, then returns immediately.</p>

<p>When the transfer is completed or if the transfer is aborted, the callback_func will be invoked with the final status of the transfer.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to perform the copy operation
<br/>
<i>source_url</i> transfer data from this URL
<br/>
<i>source_attr</i> Attributes describing how the transfer form the source should be done
<br/>
<i>dest_handle</i> transfer data to this IO handle
<br/>
<i>callback_func</i> Callback to be invoked once the transfer is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the callback_func.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if the transfer was initiated successfully, or a result pointing to an object of one of the the following error types:</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_GASS_COPY_ERROR_TYPE_NULL_PARAMETER</i> The handle was equal to GLOBUS_NULL, so the transfer could not processed.
<br/>
<i>GLOBUS_GASS_COPY_ERROR_TYPE_next_error</i> next error description</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_register_url_to_url()</b>, <b>globus_gass_copy_register_handle_to_url()</b></p> <h3>globus_result_t globus_gass_copy_register_url_to_url (globus_gass_copy_handle_t * handle, char * source_url, <b>globus_gass_copy_attr_t</b> * source_attr, char * dest_url, <b>globus_gass_copy_attr_t</b> * dest_attr, <b>globus_gass_copy_callback_t</b> callback_func, void * callback_arg)</h3>
<p>Nonblocking Transfer between URLs</p>

<p>This functions initiates a transfer from source URL to destination URL, then returns immediately.</p>

<p>When the transfer is completed or if the transfer is aborted, the callback_func will be invoked with the final status of the transfer.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to perform the copy operation
<br/>
<i>source_url</i> transfer data from this URL
<br/>
<i>source_attr</i> Attributes describing how the transfer form the source should be done
<br/>
<i>dest_url</i> transfer data to this URL
<br/>
<i>dest_attr</i> Attributes describing how the transfer to the destination should be done
<br/>
<i>callback_func</i> Callback to be invoked once the transfer is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the callback_func.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if the transfer was initiated successfully, or a result pointing to an object of one of the the following error types:</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_GASS_COPY_ERROR_TYPE_NULL_PARAMETER</i> The handle was equal to GLOBUS_NULL, so the transfer could not processed.
<br/>
<i>GLOBUS_GASS_COPY_ERROR_TYPE_next_error</i> next error description</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_register_url_to_handle()</b>, <b>globus_gass_copy_register_handle_to_url()</b></p> <h3>globus_result_t globus_gass_copy_set_buffer_length (globus_gass_copy_handle_t * handle, int length)</h3>
<p>Set the size of the buffer to be used for doing transfers. This function allows the user to set the size of the buffer that will be used for doing transfers, if this function is not called the buffer size will default to 1M.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Set the buffer length for transfers associated with this handle.
<br/>
<i>length</i> The length, in bytes, to make the buffer.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p> <h3>globus_result_t globus_gass_copy_set_checksum (globus_gass_copy_handle_t * handle, char * cksm)</h3>
<p>Copies the checksum to the handle's checksum parameter. This function frees any existing checksum value stored in the handle, then copies the passed in checksum to the handle.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to the object to which the checksum shall be set.
<br/>
<i>cksm</i> The checksum string to be set to the handle.</p>
<p><b>Returns</b></p>
<p>This function always returns GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gass_copy_set_checksum_algo (globus_gass_copy_handle_t * handle, char * algo, globus_gass_copy_handle_t * cksm_handle)</h3>
<p>Stores the checksum algorithm to use with all checksum operations. This function sets the checksum algorithm and the handle to be used for checksum calculations to the passed in handle.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> This is the handle to which the checksum algorithm and handle are set.
<br/>
<i>algo</i> This is the algorithm to set in the handle.
<br/>
<i>cksm_handle</i> This is the handle that is used for performing checksum operations that will be set in the handle.</p>
<p><b>Returns</b></p>
<p>This function always returns GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gass_copy_set_no_third_party_transfers (globus_gass_copy_handle_t * handle, globus_bool_t no_third_party_transfers)</h3>
<p>Enable/Disable third-party transfers. This function allows the user to turn third-party transfers on or off for ftp to ftp transfers associated with a particular handle. This is often desired if one of the servers involved in the transfer does not allow third-party transfers.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Turn third-party transfers on or off for transfers associated with this handle. They are on by default.
<br/>
<i>no_third_party_transfers</i> GLOBUS_FALSE if third-party transfers should be used. GLOBUS_TRUE if third-party transfers should not be used.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p> <h3>globus_result_t globus_gass_copy_set_partial_offsets (globus_gass_copy_handle_t * handle, globus_off_t offset, globus_off_t end_offset)</h3>
<p>Set partial file offsets. This function allows the user to set the offsets that will be used for doing partial transfers. An offset of -1 will disable partial transfers. An end_offset of -1 means EOF.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Set the offsets for partial transfers associated with this handle.
<br/>
<i>offset</i> The starting offset for the partial transfer.
<br/>
<i>end_offset</i> The ending offset for the partial transfer.</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if successful, or a globus_result_t indicating the error that occurred.</p> <h3>globus_result_t globus_gass_copy_url_to_handle (globus_gass_copy_handle_t * handle, char * source_url, <b>globus_gass_copy_attr_t</b> * source_attr, globus_io_handle_t * dest_handle)</h3>
<p>Blocking Transfer from an URL to an IO handle.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> The handle to perform the copy operation
<br/>
<i>source_url</i> transfer data from this URL
<br/>
<i>source_attr</i> Attributes describing how the transfer form the source should be done
<br/>
<i>dest_handle</i> transfer data to this IO handle</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if the transfer was completed successfully, or a result pointing to an object of one of the the following error types:</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_GASS_COPY_ERROR_TYPE_NULL_PARAMETER</i> The handle was equal to GLOBUS_NULL, so the transfer could not processed.
<br/>
<i>GLOBUS_GASS_COPY_ERROR_TYPE_next_error</i> next error description</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_url_to_url()</b> <b>globus_gass_copy_handle_to_url()</b></p> <h3>globus_result_t globus_gass_copy_url_to_url (globus_gass_copy_handle_t * handle, char * source_url, <b>globus_gass_copy_attr_t</b> * source_attr, char * dest_url, <b>globus_gass_copy_attr_t</b> * dest_attr)</h3>
<p>Blocking Transfer between URLs.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> The handle to perform the copy operation
<br/>
<i>source_url</i> transfer data from this URL
<br/>
<i>source_attr</i> Attributes describing how the transfer form the source should be done
<br/>
<i>dest_url</i> transfer data to this URL
<br/>
<i>dest_attr</i> Attributes describing how the transfer to the destination should be done</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS if the transfer was completed successfully, or a result pointing to an object of one of the the following error types:</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_GASS_COPY_ERROR_TYPE_NULL_PARAMETER</i> The handle was equal to GLOBUS_NULL, so the transfer could not processed.
<br/>
<i>GLOBUS_GASS_COPY_ERROR_TYPE_next_error</i> next error description</p>
<p><b>See also</b></p>
<p><b>globus_gass_copy_url_to_handle()</b> <b>globus_gass_copy_handle_to_url()</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gass_copy from the source code.</p>
