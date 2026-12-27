---

title: "globus_ftp_client_extended_third_party_transfer(3)"
name: "globus_ftp_client_extended_third_party_transfer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_extended_third_party_transfer/"
description: "globus_ftp_client_operations – FTP Operations"
---

<p>globus_ftp_client_operations – FTP Operations</p>
<p> <br/> - FTP Operations.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef void(* globus_ftp_client_complete_callback_t) (void *user_arg, globus_ftp_client_handle_t *handle, globus_object_t *error)
typedef struct globus_i_ftp_client_features_s * globus_ftp_client_features_t
Feature Handle.</code></pre><h3>Enumerations</h3><p>enum globus_ftp_client_tristate_t enum globus_ftp_client_probed_feature_t</p><h3>File or Directory Existence</h3><pre><code>globus_result_t globus_ftp_client_exists (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Features</h3><pre><code>globus_result_t globus_ftp_client_features_init (globus_ftp_client_features_t *u_features)
globus_result_t globus_ftp_client_features_destroy (globus_ftp_client_features_t *u_features)
globus_result_t globus_ftp_client_feat (globus_ftp_client_handle_t *u_handle, char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_features_t *u_features, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)
globus_result_t globus_ftp_client_is_feature_supported (const globus_ftp_client_features_t *u_features, globus_ftp_client_tristate_t *answer, globus_ftp_client_probed_feature_t feature)</code></pre><h3>Make Directory</h3><pre><code>globus_result_t globus_ftp_client_mkdir (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Remove Directory</h3><pre><code>globus_result_t globus_ftp_client_rmdir (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Change Working Directory</h3><pre><code>globus_result_t globus_ftp_client_cwd (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_byte_t **cwd_buffer, globus_size_t *cwd_buffer_length, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Delete</h3><pre><code>globus_result_t globus_ftp_client_delete (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>List</h3><pre><code>globus_result_t globus_ftp_client_list (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)
globus_result_t globus_ftp_client_verbose_list (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>STAT</h3><pre><code>globus_result_t globus_ftp_client_stat (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_byte_t **stat_buffer, globus_size_t *stat_buffer_length, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)
globus_result_t globus_ftp_client_machine_list (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)
globus_result_t globus_ftp_client_recursive_list (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>MLST</h3><pre><code>globus_result_t globus_ftp_client_mlst (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_byte_t **mlst_buffer, globus_size_t *mlst_buffer_length, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Move</h3><pre><code>globus_result_t globus_ftp_client_move (globus_ftp_client_handle_t *u_handle, const char *source_url, const char *dest_url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>chmod</h3><pre><code>globus_result_t globus_ftp_client_chmod (globus_ftp_client_handle_t *u_handle, const char *url, int mode, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>chgrp</h3><pre><code>globus_result_t globus_ftp_client_chgrp (globus_ftp_client_handle_t *u_handle, const char *url, const char *group, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>utime</h3><pre><code>globus_result_t globus_ftp_client_utime (globus_ftp_client_handle_t *u_handle, const char *url, const struct tm *utime_time, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>symlink</h3><pre><code>globus_result_t globus_ftp_client_symlink (globus_ftp_client_handle_t *u_handle, const char *source_url, const char *link_url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Get</h3><pre><code>globus_result_t globus_ftp_client_get (globus_ftp_client_handle_t *handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_restart_marker_t *restart, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)
globus_result_t globus_ftp_client_partial_get (globus_ftp_client_handle_t *handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_restart_marker_t *restart, globus_off_t partial_offset, globus_off_t partial_end_offset, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)
globus_result_t globus_ftp_client_extended_get (globus_ftp_client_handle_t *handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_restart_marker_t *restart, const char *eret_alg_str, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Put</h3><pre><code>globus_result_t globus_ftp_client_put (globus_ftp_client_handle_t *handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_restart_marker_t *restart, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)
globus_result_t globus_ftp_client_partial_put (globus_ftp_client_handle_t *handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_restart_marker_t *restart, globus_off_t partial_offset, globus_off_t partial_end_offset, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)
globus_result_t globus_ftp_client_extended_put (globus_ftp_client_handle_t *handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_ftp_client_restart_marker_t *restart, const char *esto_alg_str, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>3rd Party Transfer</h3><pre><code>globus_result_t globus_ftp_client_third_party_transfer (globus_ftp_client_handle_t *handle, const char *source_url, globus_ftp_client_operationattr_t *source_attr, const char *dest_url, globus_ftp_client_operationattr_t *dest_attr, globus_ftp_client_restart_marker_t *restart, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)
globus_result_t globus_ftp_client_partial_third_party_transfer (globus_ftp_client_handle_t *handle, const char *source_url, globus_ftp_client_operationattr_t *source_attr, const char *dest_url, globus_ftp_client_operationattr_t *dest_attr, globus_ftp_client_restart_marker_t *restart, globus_off_t partial_offset, globus_off_t partial_end_offset, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)
globus_result_t globus_ftp_client_extended_third_party_transfer (globus_ftp_client_handle_t *handle, const char *source_url, globus_ftp_client_operationattr_t *source_attr, const char *eret_alg_str, const char *dest_url, globus_ftp_client_operationattr_t *dest_attr, const char *esto_alg_str, globus_ftp_client_restart_marker_t *restart, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Modification Time</h3><pre><code>globus_result_t globus_ftp_client_modification_time (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_abstime_t *modification_time, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Size</h3><pre><code>globus_result_t globus_ftp_client_size (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, globus_off_t *size, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Cksm</h3><pre><code>globus_result_t globus_ftp_client_cksm (globus_ftp_client_handle_t *u_handle, const char *url, globus_ftp_client_operationattr_t *attr, char *cksm, globus_off_t offset, globus_off_t length, const char *algorithm, globus_ftp_client_complete_callback_t complete_callback, void *callback_arg)</code></pre><h3>Abort</h3><pre><code>globus_result_t globus_ftp_client_abort (globus_ftp_client_handle_t *u_handle)</code></pre><h2>Detailed Description</h2>
<p>FTP Operations.</p>
<p>Initiate an FTP operation.</p>

<p>This module contains the API functions for a user to request a get, put, third-party transfer, or other FTP file operation.</p> <h2>Typedef Documentation</h2> <h3>typedef void(* globus_ftp_client_complete_callback_t) (void *user_arg, <b>globus_ftp_client_handle_t</b> *handle, globus_object_t *error)</h3>
<p>Operation complete callback.</p>

<p>Every FTP Client operation (get, put, transfer, mkdir, etc) is asynchronous. A callback of this type is passed to each of the operation function calls to let the user know when the operation is complete. The completion callback is called only once per operation, after all other callbacks for the operation have returned.</p>

<p><b>Parameters</b></p>
<p><i>user_arg</i> The user_arg parameter passed to the operation.
<br/>
<i>handle</i> The handle on which the operation was done.
<br/>
<i>error</i> A Globus error object indicating any problem which occurred, or GLOBUS_SUCCESS, if the operation completed successfully.</p> <h3>typedef struct <b>globus_i_ftp_client_features_s</b>* <b>globus_ftp_client_features_t</b></h3>
<p>Feature Handle. Handle used to associate state with feature operations.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_feat</b>, <b>globus_ftp_client_features_init</b>, <b>globus_ftp_client_features_destroy</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_ftp_client_probed_feature_t</b></h3>
<p>Types of features</p> <h3>enum <b>globus_ftp_client_tristate_t</b></h3>
<p>Types for feature existence</p>

<p>FALSE and TRUE are known to be fact that a feature does or does not exist MAYBE means that the feature may exist</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_abort (<b>globus_ftp_client_handle_t</b> * u_handle)</h3>
<p>Abort the operation currently in progress.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> Handle which to abort.</p> <h3>globus_result_t globus_ftp_client_chgrp (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, const char * group, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Change group membership on a file.</p>

<p>This function changes file group membership</p>

<p>When the response to the group change request has been received the complete_callback will be invoked with the result of the operation.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the change operation.
<br/>
<i>url</i> The URL of the file to modify group membership.
<br/>
<i>group</i> The group name or numeric identifier for the group that the file should become a member of.</p><p><i>attr</i> Attributes for this operation. <br/> <i>complete_callback</i> Callback to be invoked once the change is completed. <br/> <i>callback_arg</i> Argument to be passed to the complete_callback.</p> <p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_chmod (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, int mode, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Change permissions on a file.</p>

<p>This function changes file permissions</p>

<p>When the response to the move request has been received the complete_callback will be invoked with the result of the operation.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the move operation.
<br/>
<i>url</i> The URL of the file to modify permissions.
<br/>
<i>mode</i> The integer file mode to change to. Be sure that the integer is in the proper base, i.e. 0777 (octal) vs 777 (decimal).</p><p><i>attr</i> Attributes for this operation. <br/> <i>complete_callback</i> Callback to be invoked once the move is completed. <br/> <i>callback_arg</i> Argument to be passed to the complete_callback.</p> <p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_cksm (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, char * cksm, globus_off_t offset, globus_off_t length, const char * algorithm, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get a file's checksum from an FTP server.</p>

<p>This function requests the checksum of a file from an FTP server.</p>

<p>When the request is completed or aborted, the complete_callback will be invoked with the final status of the operation. If the callback is returns without an error, the checksum will be stored in the char * buffer provided in the 'checksum' parameter to this function. The buffer must be large enough to hold the expected checksum result.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the list operation.
<br/>
<i>url</i> The URL to list. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>cksm</i> A pointer to a buffer to be filled with the checksum of the file. On error the buffer contents are undefined.</p><p><i>offset</i> File offset to start calculating checksum.</p>
<p><i>length</i> Length of data to read from the starting offset. Use -1 to read the entire file. <br/> <i>algorithm</i> A pointer to a string to specifying the desired algorithm Currently, GridFTP servers only support the MD5 algorithm.</p>
<p><i>complete_callback</i> Callback to be invoked once the checksum is completed. <br/> <i>callback_arg</i> Argument to be passed to the complete_callback.</p> <p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>size is GLOBUS_NULL</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_cwd (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, globus_byte_t ** cwd_buffer, globus_size_t * cwd_buffer_length, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Make a directory on an FTP server.</p>

<p>This function starts a cwd operation on a FTP server.</p>

<p>When the response to the cwd request has been received the complete_callback will be invoked with the result of the cwd operation.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the cwd operation.
<br/>
<i>url</i> The URL for the directory to cd into. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this operation.
<br/>
<i>cwd_buffer</i> A pointer to a globus_byte_t * to be allocated and filled with the directory name returned by the CWD, if it succeeds. Otherwise, the value pointed to by it is undefined. It is up the user to free this memory.
<br/>
<i>cwd_buffer_length</i> A pointer to a globus_size_t to be filled with the length of the data in cwd_buffer.
<br/>
<i>complete_callback</i> Callback to be invoked once the cwd is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>u_handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>cwd_buffer is GLOBUS_NULL</li> <li>cwd_buffer_length is GLOBUS_NULL</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_delete (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Delete a file on an FTP server.</p>

<p>This function starts a delete operation on a FTP server. Note that this functions will only delete files, not directories.</p>

<p>When the response to the delete request has been received the complete_callback will be invoked with the result of the delete operation.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the delete operation.
<br/>
<i>url</i> The URL for the file to delete. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>complete_callback</i> Callback to be invoked once the delete is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>u_handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_exists (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Check for the existence of a file or directory on an FTP server.</p>

<p>This function attempts to determine whether the specified URL points to a valid file or directory. The <i>complete_callback</i> will be invoked with the result of the existence check passed as a globus error object, or GLOBUS_SUCCESS.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the existence check operation.
<br/>
<i>url</i> The URL of the directory or file to check. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes to use for this operation.
<br/>
<i>complete_callback</i> Callback to be invoked once the existence operation is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>u_handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_extended_get (<b>globus_ftp_client_handle_t</b> * handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_restart_marker_t</b> * restart, const char * eret_alg_str, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get a file from an FTP server with server-side processing.</p>

<p>This function starts a &quot;get&quot; file transfer from an FTP server. If this function returns GLOBUS_SUCCESS, then the user may immediately begin calling <b>globus_ftp_client_register_read()</b> to retrieve the data associated with this URL.</p>

<p>When all of the data associated with this URL is retrieved, and all of the data callbacks have been called, or if the get request is aborted, the complete_callback will be invoked with the final status of the get.</p>

<p>This function differs from the <b>globus_ftp_client_get()</b> function by allowing the user to invoke server-side data processing algorithms. GridFTP servers may support support algorithms for data reduction or other customized data storage requirements. There is no client-side verification done on the algorithm string provided by the user. If the server does not understand the requested algorithm, the transfer will fail.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> An FTP Client handle to use for the get operation.
<br/>
<i>url</i> The URL to download. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>restart</i> Pointer to a restart marker.
<br/>
<i>eret_alg_str</i> The ERET algorithm string. This string contains information needed to invoke a server-specific data reduction algorithm on the file being retrieved.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;get&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <p><b>See also</b></p>
<p><b>globus_ftp_client_register_read()</b></p> <h3>globus_result_t globus_ftp_client_extended_put (<b>globus_ftp_client_handle_t</b> * handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_restart_marker_t</b> * restart, const char * esto_alg_str, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Store a file on an FTP server with server-side processing.</p>

<p>This function starts a &quot;put&quot; file transfer to an FTP server. If this function returns GLOBUS_SUCCESS, then the user may immediately begin calling <b>globus_ftp_client_register_write()</b> to send the data associated with this URL.</p>

<p>When all of the data associated with this URL is sent, and all of the data callbacks have been called, or if the put request is aborted, the complete_callback will be invoked with the final status of the put.</p>

<p>This function differs from the <b>globus_ftp_client_put()</b> function by allowing the user to invoke server-side data processing algorithms. GridFTP servers may support algorithms for data reduction or other customized data storage requirements. There is no client-side verification done on the algorithm string provided by the user. if the server does not understand the requested algorithm, the transfer will fail.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> An FTP Client handle to use for the put operation.
<br/>
<i>url</i> The URL to store the data to. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>restart</i> Pointer to a restart marker.
<br/>
<i>esto_alg_str</i>
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;put&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_register_write()</b></p> <h3>globus_result_t globus_ftp_client_extended_third_party_transfer (<b>globus_ftp_client_handle_t</b> * handle, const char * source_url, <b>globus_ftp_client_operationattr_t</b> * source_attr, const char * eret_alg_str, const char * dest_url, <b>globus_ftp_client_operationattr_t</b> * dest_attr, const char * esto_alg_str, <b>globus_ftp_client_restart_marker_t</b> * restart, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Transfer a file between two FTP servers with server-side processing.</p>

<p>This function starts up a third-party file transfer between FTP server. This function returns immediately.</p>

<p>When the transfer is completed or if the transfer is aborted, the complete_callback will be invoked with the final status of the transfer.</p>

<p>This function differes from the <b>globus_ftp_client_third_party_transfer()</b> function by allowing the user to invoke server-side data processing algorithms. GridFTP servers may support algorithms for data reduction or other customized data storage requirements. There is no client-side verification done on the algorithm string provided by the user. if the server does not understand * the requested algorithm, the transfer will fail.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> An FTP Client handle to use for the get operation.
<br/>
<i>source_url</i> The URL to transfer. The URL may be an ftp or gsiftp URL.
<br/>
<i>source_attr</i> Attributes for the source URL.
<br/>
<i>eret_alg_str</i>
<br/>
<i>dest_url</i> The destination URL for the transfer. The URL may be an ftp or gsiftp URL.
<br/>
<i>dest_attr</i> Attributes for the destination URL.
<br/>
<i>esto_alg_str</i>
<br/>
<i>restart</i> Pointer to a restart marker.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;put&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Note</b></p>
<p>The source_attr and dest_attr MUST be compatible. For example, the MODE and TYPE should match for both the source and destination.</p> <h3>globus_result_t globus_ftp_client_feat (<b>globus_ftp_client_handle_t</b> * u_handle, char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_features_t</b> * u_features, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Check the features supported by the server (FTP FEAT command). After this procedure completes, the features set (parameter u_features) represents the features supported by the server. Prior to calling this procedure, the structure should have been initialized by <b>globus_ftp_client_features_init()</b>; afterwards, it should be destroyed by <b>globus_ftp_client_features_destroy()</b>. After <b>globus_ftp_client_feat()</b> returns, each feature in the list has one of the values: GLOBUS_FTP_CLIENT_TRUE, GLOBUS_FTP_CLIENT_FALSE, or GLOBUS_FTP_CLIENT_MAYBE. The first two denote the server supporting, or not supporting, the given feature. The last one means that the test has not been performed. This is not necessarily caused by error; there might have been no reason to check for this particular feature.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the list operation.
<br/>
<i>url</i> The URL to list. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>u_features</i> A pointer to a <b>globus_ftp_client_features_t</b> to be filled with the feature set supported by the server.
<br/>
<i>complete_callback</i> Callback to be invoked once the size check is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>u_handle is GLOBUS_NULL</li> <li>source_url is GLOBUS_NULL</li> <li>source_url cannot be parsed</li> <li>source_url is not a ftp or gsiftp url</li> <li>u_features is GLOBUS_NULL or badly initialized</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_features_destroy (<b>globus_ftp_client_features_t</b> * u_features)</h3>
<p>Destroy the feature set.</p>
<p><b>Note</b></p>
<p>Structure passed to this function must have been previously initialized by <b>globus_ftp_client_features_init()</b>.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS on success, otherwise error.</p> <h3>globus_result_t globus_ftp_client_features_init (<b>globus_ftp_client_features_t</b> * u_features)</h3>
<p>Initialize the feature set, to be later used by <b>globus_ftp_client_feat()</b>. Each feature gets initial value GLOBUS_FTP_CLIENT_MAYBE.</p>
<p><b>Note</b></p>
<p>Structure initialized by this function must be destroyed using <b>globus_ftp_client_features_destroy()</b></p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS on success, otherwise error.</p> <h3>globus_result_t globus_ftp_client_get (<b>globus_ftp_client_handle_t</b> * handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_restart_marker_t</b> * restart, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get a file from an FTP server.</p>

<p>This function starts a &quot;get&quot; file transfer from an FTP server. If this function returns GLOBUS_SUCCESS, then the user may immediately begin calling <b>globus_ftp_client_register_read()</b> to retrieve the data associated with this URL.</p>

<p>When all of the data associated with this URL is retrieved, and all of the data callbacks have been called, or if the get request is aborted, the complete_callback will be invoked with the final status of the get.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> An FTP Client handle to use for the get operation.
<br/>
<i>url</i> The URL to download. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>restart</i> Pointer to a restart marker.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;get&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <p><b>See also</b></p>
<p><b>globus_ftp_client_register_read()</b></p> <h3>globus_result_t globus_ftp_client_is_feature_supported (const <b>globus_ftp_client_features_t</b> * u_features, <b>globus_ftp_client_tristate_t</b> * answer, <b>globus_ftp_client_probed_feature_t</b> feature)</h3>
<p>Check if the feature is supported by the server. After the function completes, parameter answer contains the state of the server support of the given function. It can have one of the values: GLOBUS_FTP_CLIENT_TRUE, <br/> GLOBUS_FTP_CLIENT_FALSE, or GLOBUS_FTP_CLIENT_MAYBE.</p>

<p><b>Parameters</b></p>
<p><i>u_features</i> list of features, as returned by <b>globus_ftp_client_feat()</b>
<br/>
<i>answer</i> this variable will contain the answer
<br/>
<i>feature</i> feature number, 0 &lt;= feature &lt; GLOBUS_FTP_CLIENT_FEATURE_MAX</p>
<p><b>Returns</b></p>
<p>error when any of the parameters is null or badly initialized</p> <h3>globus_result_t globus_ftp_client_list (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get a file listing from an FTP server.</p>

<p>This function starts a &quot;NLST&quot; transfer from an FTP server. If this function returns GLOBUS_SUCCESS, then the user may immediately begin calling <b>globus_ftp_client_register_read()</b> to retrieve the data associated with this listing.</p>

<p>When all of the data associated with the listing is retrieved, and all of the data callbacks have been called, or if the list request is aborted, the complete_callback will be invoked with the final status of the list.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the list operation.
<br/>
<i>url</i> The URL to list. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;list&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <p><b>See also</b></p>
<p><b>globus_ftp_client_register_read()</b></p> <h3>globus_result_t globus_ftp_client_machine_list (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get a machine parseable file listing from an FTP server.</p>

<p>This function starts a &quot;MLSD&quot; transfer from an FTP server. If this function returns GLOBUS_SUCCESS, then the user may immediately begin calling <b>globus_ftp_client_register_read()</b> to retrieve the data associated with this listing.</p>

<p>When all of the data associated with the listing is retrieved, and all of the data callbacks have been called, or if the list request is aborted, the complete_callback will be invoked with the final status of the list.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the list operation.
<br/>
<i>url</i> The URL to list. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;list&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <p><b>See also</b></p>
<p><b>globus_ftp_client_register_read()</b></p> <h3>globus_result_t globus_ftp_client_mkdir (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Make a directory on an FTP server.</p>

<p>This function starts a mkdir operation on a FTP server.</p>

<p>When the response to the mkdir request has been received the complete_callback will be invoked with the result of the mkdir operation.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the mkdir operation.
<br/>
<i>url</i> The URL for the directory to create. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this operation.
<br/>
<i>complete_callback</i> Callback to be invoked once the mkdir is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>u_handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_mlst (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, globus_byte_t ** mlst_buffer, globus_size_t * mlst_buffer_length, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get information about a file or directory from a FTP server.</p>

<p>This function requests the MLST fact string of a file or directory from an FTP server.</p>

<p>When the MLST request is completed or aborted, the complete_callback will be invoked with the final status of the operation. If the callback is returns without an error, the MLST fact string will be stored in the globus_byte_t * pointed to by the mlst_buffer parameter to this function.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the list operation.
<br/>
<i>url</i> The URL of a file or directory to list. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>mlst_buffer</i> A pointer to a globus_byte_t * to be allocated and filled with the MLST fact string of the file, if it exists. Otherwise, the value pointed to by it is undefined. It is up to the user to free this memory.
<br/>
<i>mlst_buffer_length</i> A pointer to a globus_size_t to be filled with the length of the data in mlst_buffer.
<br/>
<i>complete_callback</i> Callback to be invoked once the MLST command is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>mlst_buffer is GLOBUS_NULL</li> <li>mlst_buffer_length is GLOBUS_NULL</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_modification_time (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, globus_abstime_t * modification_time, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get a file's modification time from an FTP server.</p>

<p>This function requests the modification time of a file from an FTP server.</p>

<p>When the modification time request is completed or aborted, the complete_callback will be invoked with the final status of the operation. If the callback is returns without an error, the modification time will be stored in the globus_abstime_t value pointed to by the modification_time parameter to this function.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the list operation.
<br/>
<i>url</i> The URL to list. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>modification_time</i> A pointer to a globus_abstime_t to be filled with the modification time of the file, if it exists. Otherwise, the value pointed to by it is undefined.
<br/>
<i>complete_callback</i> Callback to be invoked once the modification time check is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>modification time is GLOBUS_NULL</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_move (<b>globus_ftp_client_handle_t</b> * u_handle, const char * source_url, const char * dest_url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Move a file on an FTP server.</p>

<p>This function starts a move (rename) operation on an FTP server. Note that this function does not move files between FTP servers and that the host:port part of the destination url is ignored.</p>

<p>When the response to the move request has been received the complete_callback will be invoked with the result of the move operation.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the move operation.
<br/>
<i>source_url</i> The URL for the file to move.
<br/>
<i>dest_url</i> The URL for the target of the move. The host:port part of this URL is ignored.
<br/>
<i>attr</i> Attributes for this operation.
<br/>
<i>complete_callback</i> Callback to be invoked once the move is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>source_url is GLOBUS_NULL</li> <li>source_url cannot be parsed</li> <li>source_url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_partial_get (<b>globus_ftp_client_handle_t</b> * handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_restart_marker_t</b> * restart, globus_off_t partial_offset, globus_off_t partial_end_offset, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get a file from an FTP server.</p>

<p>This function starts a &quot;get&quot; file transfer from an FTP server. If this function returns GLOBUS_SUCCESS, then the user may immediately begin calling <b>globus_ftp_client_register_read()</b> to retrieve the data associated with this URL.</p>

<p>When all of the data associated with this URL is retrieved, and all of the data callbacks have been called, or if the get request is aborted, the complete_callback will be invoked with the final status of the get.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> An FTP Client handle to use for the get operation.
<br/>
<i>url</i> The URL to download. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>restart</i> Pointer to a restart marker.
<br/>
<i>partial_offset</i> Starting offset for a partial file get.
<br/>
<i>partial_end_offset</i> Ending offset for a partial file get. Use -1 for EOF.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;get&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_partial_put (<b>globus_ftp_client_handle_t</b> * handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_restart_marker_t</b> * restart, globus_off_t partial_offset, globus_off_t partial_end_offset, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Store a file on an FTP server.</p>

<p>This function starts a &quot;put&quot; file transfer to an FTP server. If this function returns GLOBUS_SUCCESS, then the user may immediately begin calling <b>globus_ftp_client_register_write()</b> to send the data associated with this URL.</p>

<p>When all of the data associated with this URL is sent, and all of the data callbacks have been called, or if the put request is aborted, the complete_callback will be invoked with the final status of the put.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> An FTP Client handle to use for the put operation.
<br/>
<i>url</i> The URL to store the data to. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>restart</i> Pointer to a restart marker.
<br/>
<i>partial_offset</i> Starting offset for a partial file put.
<br/>
<i>partial_end_offset</i> Ending offset for a partial file put.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;put&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_register_write()</b></p> <h3>globus_result_t globus_ftp_client_partial_third_party_transfer (<b>globus_ftp_client_handle_t</b> * handle, const char * source_url, <b>globus_ftp_client_operationattr_t</b> * source_attr, const char * dest_url, <b>globus_ftp_client_operationattr_t</b> * dest_attr, <b>globus_ftp_client_restart_marker_t</b> * restart, globus_off_t partial_offset, globus_off_t partial_end_offset, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Transfer a file between two FTP servers.</p>

<p>This function starts up a third-party file transfer between FTP server. This function returns immediately.</p>

<p>When the transfer is completed or if the transfer is aborted, the complete_callback will be invoked with the final status of the transfer.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> An FTP Client handle to use for the get operation.
<br/>
<i>source_url</i> The URL to transfer. The URL may be an ftp or gsiftp URL.
<br/>
<i>source_attr</i> Attributes for the source URL.
<br/>
<i>dest_url</i> The destination URL for the transfer. The URL may be an ftp or gsiftp URL.
<br/>
<i>dest_attr</i> Attributes for the destination URL.
<br/>
<i>restart</i> Pointer to a restart marker.
<br/>
<i>partial_offset</i> Starting offset for a partial file get.
<br/>
<i>partial_end_offset</i> Ending offset for a partial file get. Use -1 for EOF.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;put&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Note</b></p>
<p>The source_attr and dest_attr MUST be compatible. For example, the MODE and TYPE should match for both the source and destination.</p> <h3>globus_result_t globus_ftp_client_put (<b>globus_ftp_client_handle_t</b> * handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_restart_marker_t</b> * restart, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Store a file on an FTP server.</p>

<p>This function starts a &quot;put&quot; file transfer to an FTP server. If this function returns GLOBUS_SUCCESS, then the user may immediately begin calling <b>globus_ftp_client_register_write()</b> to send the data associated with this URL.</p>

<p>When all of the data associated with this URL is sent, and all of the data callbacks have been called, or if the put request is aborted, the complete_callback will be invoked with the final status of the put.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> An FTP Client handle to use for the put operation.
<br/>
<i>url</i> The URL to store the data to. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>restart</i> Pointer to a restart marker.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;put&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_register_write()</b></p> <h3>globus_result_t globus_ftp_client_recursive_list (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get a machine parseable recursive file listing from an FTP server.</p>

<p>This function starts a &quot;MLSR&quot; transfer from an FTP server. If this function returns GLOBUS_SUCCESS, then the user may immediately begin calling <b>globus_ftp_client_register_read()</b> to retrieve the data associated with this listing.</p>

<p>When all of the data associated with the listing is retrieved, and all of the data callbacks have been called, or if the list request is aborted, the complete_callback will be invoked with the final status of the list.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the list operation.
<br/>
<i>url</i> The URL to list. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;list&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <p><b>See also</b></p>
<p><b>globus_ftp_client_register_read()</b></p> <h3>globus_result_t globus_ftp_client_rmdir (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Make a directory on an FTP server.</p>

<p>This function starts a rmdir operation on a FTP server.</p>

<p>When the response to the rmdir request has been received the complete_callback will be invoked with the result of the rmdir operation.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the rmdir operation.
<br/>
<i>url</i> The URL for the directory to create. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this operation.
<br/>
<i>complete_callback</i> Callback to be invoked once the rmdir is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>u_handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_size (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, globus_off_t * size, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get a file's size from an FTP server.</p>

<p>This function requests the size of a file from an FTP server.</p>

<p>When the size request is completed or aborted, the complete_callback will be invoked with the final status of the operation. If the callback is returns without an error, the size will be stored in the globus_off_t value pointed to by the size parameter to this function.</p>

<p><b>Note</b></p>
<p>In ASCII mode, the size will be the size of the file after conversion to ASCII mode. The actual amount of data which is returned in the data callbacks may be less than this amount.</p>
<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the list operation.
<br/>
<i>url</i> The URL to list. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>size</i> A pointer to a globus_off_t to be filled with the total size of the file, if it exists. Otherwise, the value pointed to by it is undefined.
<br/>
<i>complete_callback</i> Callback to be invoked once the size check is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>size is GLOBUS_NULL</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_stat (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, globus_byte_t ** stat_buffer, globus_size_t * stat_buffer_length, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get information about a file or directory from a FTP server.</p>

<p>This function requests the STAT listing of a file or directory from an FTP server.</p>

<p>When the STAT request is completed or aborted, the complete_callback will be invoked with the final status of the operation. If the callback is returns without an error, the STAT fact string will be stored in the globus_byte_t * pointed to by the stat_buffer parameter to this function.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the list operation.
<br/>
<i>url</i> The URL of a file or directory to list. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>stat_buffer</i> A pointer to a globus_byte_t * to be allocated and filled with the STAT listing of the file, if it exists. Otherwise, the value pointed to by it is undefined. It is up to the user to free this memory.
<br/>
<i>stat_buffer_length</i> A pointer to a globus_size_t to be filled with the length of the data in stat_buffer.
<br/>
<i>complete_callback</i> Callback to be invoked once the STAT command is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>stat_buffer is GLOBUS_NULL</li> <li>stat_buffer_length is GLOBUS_NULL</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_symlink (<b>globus_ftp_client_handle_t</b> * u_handle, const char * source_url, const char * link_url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Create a symbolic link on the FTP server.</p>

<p>This function creates a symbolic link on the FTP server pointing to a given path. Note that this function does not link files between FTP servers and that the host:port part of the link url is ignored.</p>

<p>When the response to the symlink request has been received the complete_callback will be invoked with the result of the move operation.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the move operation.
<br/>
<i>source_url</i> The URL for the symbolic link to create.
<br/>
<i>link_url</i> The URL for the target of the link. The host:port part of this URL is ignored.
<br/>
<i>attr</i> Attributes for this operation.
<br/>
<i>complete_callback</i> Callback to be invoked once the symlink is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>source_url is GLOBUS_NULL</li> <li>source_url cannot be parsed</li> <li>source_url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_third_party_transfer (<b>globus_ftp_client_handle_t</b> * handle, const char * source_url, <b>globus_ftp_client_operationattr_t</b> * source_attr, const char * dest_url, <b>globus_ftp_client_operationattr_t</b> * dest_attr, <b>globus_ftp_client_restart_marker_t</b> * restart, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Transfer a file between two FTP servers.</p>

<p>This function starts up a third-party file transfer between FTP server. This function returns immediately.</p>

<p>When the transfer is completed or if the transfer is aborted, the complete_callback will be invoked with the final status of the transfer.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> An FTP Client handle to use for the get operation.
<br/>
<i>source_url</i> The URL to transfer. The URL may be an ftp or gsiftp URL.
<br/>
<i>source_attr</i> Attributes for the source URL.
<br/>
<i>dest_url</i> The destination URL for the transfer. The URL may be an ftp or gsiftp URL.
<br/>
<i>dest_attr</i> Attributes for the destination URL.
<br/>
<i>restart</i> Pointer to a restart marker.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;put&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Note</b></p>
<p>The source_attr and dest_attr MUST be compatible. For example, the MODE and TYPE should match for both the source and destination.</p> <h3>globus_result_t globus_ftp_client_utime (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, const struct tm * utime_time, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Set the modification time on a file.</p>

<p>This function changes file modification time</p>

<p>When the response to the modification time request has been received the complete_callback will be invoked with the result of the operation.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the change operation.
<br/>
<i>url</i> The URL of the file to modify group membership.
<br/>
<i>utime_time</i> The absolute time to which the file's modification time should be set.</p><p><i>attr</i> Attributes for this operation. <br/> <i>complete_callback</i> Callback to be invoked once the change is completed. <br/> <i>callback_arg</i> Argument to be passed to the complete_callback.</p> <p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <h3>globus_result_t globus_ftp_client_verbose_list (<b>globus_ftp_client_handle_t</b> * u_handle, const char * url, <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_complete_callback_t</b> complete_callback, void * callback_arg)</h3>
<p>Get a file listing from an FTP server.</p>

<p>This function starts a &quot;LIST&quot; transfer from an FTP server. If this function returns GLOBUS_SUCCESS, then the user may immediately begin calling <b>globus_ftp_client_register_read()</b> to retrieve the data associated with this listing.</p>

<p>When all of the data associated with the listing is retrieved, and all of the data callbacks have been called, or if the list request is aborted, the complete_callback will be invoked with the final status of the list.</p>

<p><b>Parameters</b></p>
<p><i>u_handle</i> An FTP Client handle to use for the list operation.
<br/>
<i>url</i> The URL to list. The URL may be an ftp or gsiftp URL.
<br/>
<i>attr</i> Attributes for this file transfer.
<br/>
<i>complete_callback</i> Callback to be invoked once the &quot;list&quot; is completed.
<br/>
<i>callback_arg</i> Argument to be passed to the complete_callback.</p>
<p><b>Returns</b></p>
<p>This function returns an error when any of these conditions are true:</p><ul> <li>handle is GLOBUS_NULL</li> <li>url is GLOBUS_NULL</li> <li>url cannot be parsed</li> <li>url is not a ftp or gsiftp url</li> <li>complete_callback is GLOBUS_NULL</li> <li>handle already has an operation in progress</li>
</ul> <p><b>See also</b></p>
<p><b>globus_ftp_client_register_read()</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
