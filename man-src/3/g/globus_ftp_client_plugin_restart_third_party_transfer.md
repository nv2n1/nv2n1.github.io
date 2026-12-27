---

title: "globus_ftp_client_plugin_restart_third_party_transfer(3)"
name: "globus_ftp_client_plugin_restart_third_party_transfer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_plugin_restart_third_party_transfer/"
description: "globus_ftp_client_plugins – Plugins"
---

<p>globus_ftp_client_plugins – Plugins</p>
<p> <br/> - Plugin API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Debugging Plugin Debugging Plugin. Performance Marker Plugin Performance Marker Plugin. Restart Marker Plugin Restart Marker Plugin. Restart Plugin Restart Plugin. Netlogger Throughput Plugin Netlogger Throughput Plugin. Throughput Performance Plugin Throughput Performance Plugin.</p><h3>Data Structures</h3><p>struct globus_i_ftp_client_plugin_t FTP Client Plugin.</p><h3>Typedefs</h3><pre><code>typedef struct globus_i_ftp_client_plugin_t * globus_ftp_client_plugin_t
FTP Client plugin. typedef globus_ftp_client_plugin_t *(* globus_ftp_client_plugin_copy_t) (globus_ftp_client_plugin_t *plugin_template, void *plugin_specific)
typedef void(* globus_ftp_client_plugin_destroy_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific)
typedef void(* globus_ftp_client_plugin_connect_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url)
typedef void(* globus_ftp_client_plugin_authenticate_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_control_auth_info_t *auth_info)
typedef void(* globus_ftp_client_plugin_chmod_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, int mode, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_chgrp_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const char *group, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_utime_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const struct tm *utime_time, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_symlink_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const char *link_url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_cksm_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, globus_off_t offset, globus_off_t length, const char *algorithm, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_delete_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_feat_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_mkdir_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_rmdir_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_list_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_verbose_list_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_machine_list_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_recursive_list_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_mlst_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_stat_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_move_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *source_url, const char *dest_url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_get_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_put_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_third_party_transfer_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *source_url, const globus_ftp_client_operationattr_t *source_attr, const char *dest_url, const globus_ftp_client_operationattr_t *dest_attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_modification_time_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_size_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_bool_t restart)
typedef void(* globus_ftp_client_plugin_abort_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle)
typedef void(* globus_ftp_client_plugin_read_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const globus_byte_t *buffer, globus_size_t buffer_length)
typedef void(* globus_ftp_client_plugin_write_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const globus_byte_t *buffer, globus_size_t buffer_length, globus_off_t offset, globus_bool_t eof)
typedef void(* globus_ftp_client_plugin_data_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, globus_object_t *error, const globus_byte_t *buffer, globus_size_t length, globus_off_t offset, globus_bool_t eof)
typedef void(* globus_ftp_client_plugin_command_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, const char *command)
typedef void(* globus_ftp_client_plugin_response_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, globus_object_t *error, const globus_ftp_control_response_t *ftp_response)
typedef void(* globus_ftp_client_plugin_fault_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle, const char *url, globus_object_t *error)
typedef void(* globus_ftp_client_plugin_complete_t) (globus_ftp_client_plugin_t *plugin, void *plugin_specific, globus_ftp_client_handle_t *handle)
typedef struct globus_i_ftp_client_plugin_t globus_i_ftp_client_plugin_t
FTP Client Plugin.</code></pre><h3>Enumerations</h3><p>enum globus_ftp_client_plugin_command_mask_t { }</p><h3>Functions</h3><pre><code>globus_result_t globus_ftp_client_plugin_restart_list (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_verbose_list (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_machine_list (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_recursive_list (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_mlst (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_stat (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_chmod (globus_ftp_client_handle_t *handle, const char *url, int mode, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_chgrp (globus_ftp_client_handle_t *handle, const char *url, const char *group, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_utime (globus_ftp_client_handle_t *handle, const char *url, const struct tm *utime_time, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_symlink (globus_ftp_client_handle_t *handle, const char *url, const char *link_url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_cksm (globus_ftp_client_handle_t *handle, const char *url, globus_off_t offset, globus_off_t length, const char *algorithm, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_delete (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_feat (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_mkdir (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_rmdir (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_move (globus_ftp_client_handle_t *handle, const char *source_url, const char *dest_url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_get (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_ftp_client_restart_marker_t *restart_marker, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_put (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, globus_ftp_client_restart_marker_t *restart_marker, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_third_party_transfer (globus_ftp_client_handle_t *handle, const char *source_url, const globus_ftp_client_operationattr_t *source_attr, const char *dest_url, const globus_ftp_client_operationattr_t *dest_attr, globus_ftp_client_restart_marker_t *restart_marker, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_size (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_modification_time (globus_ftp_client_handle_t *handle, const char *url, const globus_ftp_client_operationattr_t *attr, const globus_abstime_t *when)
globus_result_t globus_ftp_client_plugin_restart_get_marker (globus_ftp_client_handle_t *handle, globus_ftp_client_restart_marker_t *marker)
globus_result_t globus_ftp_client_plugin_abort (globus_ftp_client_handle_t *handle)
globus_result_t globus_ftp_client_plugin_add_data_channels (globus_ftp_client_handle_t *handle, unsigned int num_channels, unsigned int stripe)
globus_result_t globus_ftp_client_plugin_remove_data_channels (globus_ftp_client_handle_t *handle, unsigned int num_channels, unsigned int stripe)</code></pre><h2>Detailed Description</h2>
<p>Plugin API.</p>
<p>A plugin is a way to implement application-independent reliability and performance tuning behavior. Plugins are written using the API described in this document.</p>

<p>A plugin is created by defining a <b>globus_ftp_client_plugin_t</b> which contains the function pointers and plugin-specific data needed for the plugin's operation. It is recommended that a plugin define a a globus_module_descriptor_t and plugin initialization functions, to ensure that the plugin is properly initialized.</p>

<p>The functions pointed to in a plugin are called when significant events in the life of an FTP Client operation occur. Note that plugins will only be called when the plugin has the function pointer for both the operation (get, put, list, etc), and the event (connect, authenticate, command, etc), are defined. The command and response functions are filtered based on the command_mask defined in the plugin structure.</p>

<p>Every plugin must define <b>copy </b> and <b>destroy </b> functions. The copy function is called when the plugin is added to an attribute set or a handle is initialized with an attribute set containing the plugin. The destroy function is called when the handle or attribute set is destroyed.</p> <h2>Typedef Documentation</h2> <h3>typedef void(* globus_ftp_client_plugin_abort_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle)</h3>
<p>Plugin abort notification callback.</p>

<p>This callback is used to notify a plugin that an abort is being requested on a client handle. This notification happens both when the user aborts a request and when a plugin aborts the currently active request.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the request.</p> <h3>typedef void(* globus_ftp_client_plugin_authenticate_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const globus_ftp_control_auth_info_t *auth_info)</h3>
<p>Plugin authentication notification callback.</p>

<p>This callback is used to notify a plugin that an authentication handshake is being done for this client handle. This notification can occur when a new request is made or when a hard restart is done by a plugin.</p>

<p>If a response_callback is defined by a plugin, then that will be once the authentication has completed (successfully or unsuccessfully).</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the connection.
<br/>
<i>url</i> The URL of the server to connect to.
<br/>
<i>auth_info</i> Authentication and authorization info being used to authenticate with the FTP or GridFTP server.</p> <h3>typedef void(* globus_ftp_client_plugin_chgrp_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const char *group, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin chgrp notification callback.</p>

<p>This callback is used to notify a plugin that a chgrp is being requested on a client handle. This notification happens both when the user requests a chgrp, and when a plugin restarts the currently active chgrp request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the chgrp will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the delete operation.
<br/>
<i>url</i> The url to chgrp.
<br/>
<i>group</i> The group name or ID to change to.
<br/>
<i>attr</i> The attributes to be used during this operation.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current delete operation; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_chmod_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, int mode, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin chmod notification callback.</p>

<p>This callback is used to notify a plugin that a chmod is being requested on a client handle. This notification happens both when the user requests a chmod, and when a plugin restarts the currently active chmod request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the chmod will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the delete operation.
<br/>
<i>url</i> The url to chmod.
<br/>
<i>mode</i> The file mode to be applied.
<br/>
<i>attr</i> The attributes to be used during this operation.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current delete operation; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_cksm_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, globus_off_t offset, globus_off_t length, const char *algorithm, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin cksm notification callback.</p>

<p>This callback is used to notify a plugin that a cksm is being requested on a client handle. This notification happens both when the user requests a cksm, and when a plugin restarts the currently active cksm request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the cksm will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the delete operation.
<br/>
<i>url</i> The url to cksm.
<br/>
<i>offset</i> File offset to start calculating checksum.</p><p><i>length</i> Length of data to read from the starting offset. Use -1 to read the entire file. <br/> <i>algorithm</i> A pointer to a string to be filled with the checksum of the file. On error the value pointed to by it is undefined.</p>
<p><i>attr</i> The attributes to be used during this operation. <br/> <i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current delete operation; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_command_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const char *command)</h3>
<p>Command callback.</p>

<p>This callback is used to notify a plugin that a FTP control command is being sent. The client library will only call this function for response callbacks associated with a command which is in the plugin's command mask, and associated with one of the other ftp operations with a defined callback in the plugin.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the request.
<br/>
<i>url</i> The URL which this command is being sent to.
<br/>
<i>command</i> A string containing the command which is being sent to the server (TYPE I, for example).</p> <h3>typedef void(* globus_ftp_client_plugin_complete_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle)</h3>
<p>Completion notification callback.</p>

<p>This callback is used to notify a plugin that an operation previously begun has completed. The plugin may not call any other plugin operation on this handle after this has occurred. This is the final callback for the plugin while processing the operation. The plugin may free any internal state associated with the operation at this point.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the operation.</p> <h3>typedef void(* globus_ftp_client_plugin_connect_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url)</h3>
<p>Plugin connection begin function.</p>

<p>This callback is used to notify a plugin that connection establishment is being done for this client handle. This notification can occur when a new request is made or when a restart is done by a plugin.</p>

<p>If a response_callback is defined by a plugin, then that will be once the connection establishment has completed (successfully or unsuccessfully).</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the connection.
<br/>
<i>url</i> The URL of the server to connect to.</p>
<p><b>Note</b></p>
<p>This function will not be called for a get, put, or third-party transfer operation when a cached connection is used.</p> <h3>typedef <b>globus_ftp_client_plugin_t</b> *(* globus_ftp_client_plugin_copy_t) (<b>globus_ftp_client_plugin_t</b> *plugin_template, void *plugin_specific)</h3>
<p>Plugin copy function.</p>

<p>This function is used to create a new copy or reference count a plugin. This function is called by the FTP Client library when a plugin is added to a handle attribute set, or when a handle is initialized with an attribute which contains the plugin.</p>

<p>A plugin may not call any of the plugin API functions from it's instantiate method.</p>

<p><b>Parameters</b></p>
<p><i>plugin_template</i> A plugin previously initialized by a call to the plugin-specific initialization function. by the user.
<br/>
<i>plugin_specific</i> Plugin-specific data.</p>
<p><b>Returns</b></p>
<p>A pointer to a plugin. This plugin copy must remain valid until the copy's <b>destroy</b> function is called on the copy.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_plugin_destroy_t</b></p> <h3>typedef void(* globus_ftp_client_plugin_data_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, globus_object_t *error, const globus_byte_t *buffer, globus_size_t length, globus_off_t offset, globus_bool_t eof)</h3>
<p>Plugin data callback handler.</p>

<p>This callback is used to notify a plugin that a read or write operation previously registered has completed. The buffer pointer will match that of a previous plugin read or write registration callback.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the request.
<br/>
<i>error</i> An error which occurred while processing this command/response pair.
<br/>
<i>buffer</i> The buffer which was successfully transferred over the network.
<br/>
<i>length</i> The amount of data to read or written.
<br/>
<i>offset</i> The offset into the file where this data buffer belongs.
<br/>
<i>eof</i> This value is set to GLOBUS_TRUE if end-of-file is being processed for this transfer.</p> <h3>typedef void(* globus_ftp_client_plugin_delete_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin delete notification callback.</p>

<p>This callback is used to notify a plugin that a delete is being requested on a client handle. This notification happens both when the user requests a delete, and when a plugin restarts the currently active delete request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the delete will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the delete operation.
<br/>
<i>url</i> The url to be deleted.
<br/>
<i>attr</i> The attributes to be used during this operation.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current delete operation; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_destroy_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific)</h3>
<p>Plugin destroy function.</p>

<p>This function is used to free or unreference a copy of a plugin which was allocated by calling the instantiate function from the plugin.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin, created by the create function, which is to be destroyed.
<br/>
<i>plugin_specific</i> Plugin-specific data.</p> <h3>typedef void(* globus_ftp_client_plugin_fault_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, globus_object_t *error)</h3>
<p>Fault notification callback.</p>

<p>This callback is used to notify a plugin that a fault occurred while processing the request. The fault may be internally generated, or come from a call to another library.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the request.
<br/>
<i>url</i> The url being processed when the fault ocurred.
<br/>
<i>error</i> An error object describing the fault.</p> <h3>typedef void(* globus_ftp_client_plugin_feat_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin feat notification callback.</p>

<p>This callback is used to notify a plugin that a feat is being requested on a client handle. This notification happens both when the user requests a feat, and when a plugin restarts the currently active feat request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the feat will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the feat operation.
<br/>
<i>url</i> The url to be feat'd.
<br/>
<i>attr</i> The attributes to be used during this operation.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current feat operation; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_get_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin get notification callback.</p>

<p>This callback is used to notify a plugin that a get is being requested on a client handle. This notification happens both when the user requests a get, and when a plugin restarts the currently active get request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the get will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the get operation.
<br/>
<i>url</i> The url of the get operation.
<br/>
<i>attr</i> The attributes to be used during this transfer.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current get transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_list_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin list notification callback.</p>

<p>This callback is used to notify a plugin that a list is being requested on a client handle. This notification happens both when the user requests a list, and when a plugin restarts the currently active list request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the list will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the list operation.
<br/>
<i>url</i> The url of the list operation.
<br/>
<i>attr</i> The attributes to be used during this transfer.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current list transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_machine_list_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin machine list notification callback.</p>

<p>This callback is used to notify a plugin that a list is being requested on a client handle. This notification happens both when the user requests a list, and when a plugin restarts the currently active list request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the list will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the list operation.
<br/>
<i>url</i> The url of the list operation.
<br/>
<i>attr</i> The attributes to be used during this transfer.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current list transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_mkdir_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin mkdir notification callback.</p>

<p>This callback is used to notify a plugin that a mkdir is being requested on a client handle. This notification happens both when the user requests a mkdir, and when a plugin restarts the currently active mkdir request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the mkdir will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the mkdir operation.
<br/>
<i>url</i> The url of the directory to create.
<br/>
<i>attr</i> The attributes to be used during this operation.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current mkdir operation; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_mlst_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin mlst notification callback.</p>

<p>This callback is used to notify a plugin that a mlst is being requested on a client handle. This notification happens both when the user requests a list, and when a plugin restarts the currently active list request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the list will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the list operation.
<br/>
<i>url</i> The url of the list operation.
<br/>
<i>attr</i> The attributes to be used during this transfer.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current list transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_modification_time_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin modification time notification callback.</p>

<p>This callback is used to notify a plugin that a modification time check is being requested on a client handle. This notification happens both when the user requests the modification time of a file, and when a plugin restarts the currently active request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the modification time request will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the list operation.
<br/>
<i>url</i> The url of the list operation.
<br/>
<i>attr</i> The attributes to be used during this transfer.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current list transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_move_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *source_url, const char *dest_url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin move notification callback.</p>

<p>This callback is used to notify a plugin that a move is being requested on a client handle. This notification happens both when the user requests a move, and when a plugin restarts the currently active move request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the move will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the move operation.
<br/>
<i>source_url</i> The source url of the move operation.
<br/>
<i>dest_url</i> The destination url of the move operation.
<br/>
<i>attr</i> The attributes to be used during this move.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current move transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_put_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin put notification callback.</p>

<p>This callback is used to notify a plugin that a put is being requested on a client handle. This notification happens both when the user requests a put, and when a plugin restarts the currently active put request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the put will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the put operation.
<br/>
<i>url</i> The url of the put operation.
<br/>
<i>attr</i> The attributes to be used during this transfer.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current put transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_read_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const globus_byte_t *buffer, globus_size_t buffer_length)</h3>
<p>Plugin read registration callback.</p>

<p>This callback is used to notify a plugin that the client API has registered a buffer with the FTP control API for reading when processing a get.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the request.
<br/>
<i>buffer</i> The data buffer to read into.
<br/>
<i>buffer_length</i> The maximum amount of data to read into the buffer.</p> <h3>typedef void(* globus_ftp_client_plugin_recursive_list_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin recursive list notification callback.</p>

<p>This callback is used to notify a plugin that a list is being requested on a client handle. This notification happens both when the user requests a list, and when a plugin restarts the currently active list request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the list will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the list operation.
<br/>
<i>url</i> The url of the list operation.
<br/>
<i>attr</i> The attributes to be used during this transfer.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current list transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_response_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, globus_object_t *error, const globus_ftp_control_response_t *ftp_response)</h3>
<p>Response callback.</p>

<p>This callback is used to notify a plugin that a FTP control response has occurred on a control connection. FTP response callbacks will come back to the user in the order which the commands were executed. The client library will only call this function for response callbacks associated with a command which is in the plugin's command mask, or associated with one of the other ftp operations with a defined callback in the plugin.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the request.
<br/>
<i>url</i> The URL which this response came from.
<br/>
<i>error</i> An error which occurred while processing this command/response pair.
<br/>
<i>ftp_response</i> The response structure from the ftp control library.</p> <h3>typedef void(* globus_ftp_client_plugin_rmdir_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin rmdir notification callback.</p>

<p>This callback is used to notify a plugin that a rmdir is being requested on a client handle. This notification happens both when the user requests a rmdir, and when a plugin restarts the currently active rmdir request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the rmdir will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the rmdir operation.
<br/>
<i>url</i> The url of the rmdir operation.
<br/>
<i>attr</i> The attributes to be used during this operation.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current rmdir operation; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_size_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin size notification callback.</p>

<p>This callback is used to notify a plugin that a size check is being requested on a client handle. This notification happens both when the user requests the size of a file, and when a plugin restarts the currently active request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the size request will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the list operation.
<br/>
<i>url</i> The url of the list operation.
<br/>
<i>attr</i> The attributes to be used during this transfer.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current list transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_stat_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin stat notification callback.</p>

<p>This callback is used to notify a plugin that a stat is being requested on a client handle. This notification happens both when the user requests a list, and when a plugin restarts the currently active list request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the list will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the list operation.
<br/>
<i>url</i> The url of the list operation.
<br/>
<i>attr</i> The attributes to be used during this transfer.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current list transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_symlink_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const char *link_url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin symlink notification callback.</p>

<p>This callback is used to notify a plugin that a symlink is being requested on a client handle. This notification happens both when the user requests a symlink, and when a plugin restarts the currently active symlink request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the symlink will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the symlink operation.
<br/>
<i>url</i> The url of the new link.
<br/>
<i>link_url</i> The url to which the new link should point.
<br/>
<i>attr</i> The attributes to be used during this operation.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current utime operation; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef struct <b>globus_i_ftp_client_plugin_t</b>* <b>globus_ftp_client_plugin_t</b></h3>
<p>FTP Client plugin. An FTP Client plugin is used to add restart, monitoring, and performance tuning operations to the FTP Client library, without modifying the base API. Multiple plugins may be associated with a <b>globus_ftp_client_handle_t</b>.</p>

<p><b>See also</b></p>
<p><b>globus_ftp_client_handle_init()</b>, <b>globus_ftp_client_handle_destroy()</b>, <b>globus_ftp_client_handleattr_t</b>, <b>Debugging Plugin </b></p> <h3>typedef void(* globus_ftp_client_plugin_third_party_transfer_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *source_url, const <b>globus_ftp_client_operationattr_t</b> *source_attr, const char *dest_url, const <b>globus_ftp_client_operationattr_t</b> *dest_attr, globus_bool_t restart)</h3>
<p>Plugin third-party transfer notification callback.</p>

<p>This callback is used to notify a plugin that a transfer is being requested on a client handle. This notification happens both when the user requests a transfer, and when a plugin restarts the currently active transfer request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the third-party transfer will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the transfer operation.
<br/>
<i>source_url</i> The source url of the transfer operation.
<br/>
<i>source_attr</i> The attributes to be used during this transfer on the source.
<br/>
<i>dest_url</i> The destination url of the third-party transfer operation.
<br/>
<i>dest_attr</i> The attributes to be used during this transfer on the destination.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current transfer transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_utime_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const struct tm *utime_time, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin utime notification callback.</p>

<p>This callback is used to notify a plugin that a utime is being requested on a client handle. This notification happens both when the user requests a utime, and when a plugin restarts the currently active utime request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the utime will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the utime operation.
<br/>
<i>url</i> The url to utime.
<br/>
<i>utime_time</i> The modification time to change the file to.
<br/>
<i>attr</i> The attributes to be used during this operation.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current utime operation; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_verbose_list_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *url, const <b>globus_ftp_client_operationattr_t</b> *attr, globus_bool_t restart)</h3>
<p>Plugin verbose list notification callback.</p>

<p>This callback is used to notify a plugin that a list is being requested on a client handle. This notification happens both when the user requests a list, and when a plugin restarts the currently active list request.</p>

<p>If this function is not defined by the plugin, then no plugin callbacks associated with the list will be called.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the list operation.
<br/>
<i>url</i> The url of the list operation.
<br/>
<i>attr</i> The attributes to be used during this transfer.
<br/>
<i>restart</i> This value is set to GLOBUS_TRUE when this callback is caused by a plugin restarting the current list transfer; otherwise, this is set to GLOBUS_FALSE.</p> <h3>typedef void(* globus_ftp_client_plugin_write_t) (<b>globus_ftp_client_plugin_t</b> *plugin, void *plugin_specific, <b>globus_ftp_client_handle_t</b> *handle, const globus_byte_t *buffer, globus_size_t buffer_length, globus_off_t offset, globus_bool_t eof)</h3>
<p>Plugin write registration callback.</p>

<p>This callback is used to notify a plugin that the client API has registered a buffer with the FTP control API for writing when processing a put.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> The plugin which is being notified.
<br/>
<i>plugin_specific</i> Plugin-specific data.
<br/>
<i>handle</i> The handle associated with the request.
<br/>
<i>buffer</i> The buffer which is being written.
<br/>
<i>buffer_length</i> The amount of data in the buffer.
<br/>
<i>offset</i> The offset within the file where the buffer is to be written.
<br/>
<i>eof</i> This value is set to GLOBUS_TRUE if this is the last data buffer to be sent for this put request.</p> <h3>typedef struct globus_i_ftp_client_plugin_t globus_i_ftp_client_plugin_t</h3>
<p>FTP Client Plugin. Each plugin implementation should define a method for initializing one of these structures. Plugins may be implemented as either a static function table, or a specialized plugin with plugin-specific attributes.</p>

<p>Each plugin function may be either GLOBUS_NULL, or a valid function pointer. If the function is GLOBUS_NULL, then the plugin will not be notified when the corresponding event happens.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_ftp_client_plugin_command_mask_t</b></h3>
<p>Command Mask.</p>

<p>This enumeration includes the types of commands which the plugin is interested in.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_FTP_CLIENT_CMD_MASK_CONTROL_ESTABLISHMENT </i></b></dt> 
<dd>connect, authenticate</dd> 
<dt><b><i>GLOBUS_FTP_CLIENT_CMD_MASK_DATA_ESTABLISHMENT </i></b></dt> 
<dd>PASV, PORT, SPOR, SPAS</dd> 
<dt><b><i>GLOBUS_FTP_CLIENT_CMD_MASK_TRANSFER_PARAMETERS </i></b></dt> 
<dd>MODE, TYPE, STRU, OPTS RETR, DCAU</dd> 
<dt><b><i>GLOBUS_FTP_CLIENT_CMD_MASK_TRANSFER_MODIFIERS </i></b></dt> 
<dd>ALLO, REST</dd> 
<dt><b><i>GLOBUS_FTP_CLIENT_CMD_MASK_FILE_ACTIONS </i></b></dt> 
<dd>STOR, RETR, ESTO, ERET, APPE, LIST, NLST, MLSD, MLSR, GET, PUT</dd> 
<dt><b><i>GLOBUS_FTP_CLIENT_CMD_MASK_INFORMATION </i></b></dt> 
<dd>HELP, SITE HELP, FEAT, STAT, SYST, SIZE</dd> 
<dt><b><i>GLOBUS_FTP_CLIENT_CMD_MASK_MISC </i></b></dt> 
<dd>SITE, NOOP</dd> 
<dt><b><i>GLOBUS_FTP_CLIENT_CMD_MASK_BUFFER </i></b></dt> 
<dd>SBUF, ABUF</dd> 
<dt><b><i>GLOBUS_FTP_CLIENT_CMD_MASK_ALL </i></b></dt> 
<dd>All possible commands</dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_plugin_abort (<b>globus_ftp_client_handle_t</b> * handle)</h3>
<p>Abort a transfer operation.</p>

<p>This function will cause the currently executing transfer operation to be aborted. When this happens, all plugins will be notified by their abort callbacks. Once those are processed, the complete callback will be called for all plugins, and then for the user's callback.</p>

<p>The complete callback will indicate that the transfer did not complete successfully.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the transfer.</p> <h3>globus_result_t globus_ftp_client_plugin_add_data_channels (<b>globus_ftp_client_handle_t</b> * handle, unsigned int num_channels, unsigned int stripe)</h3>
<p>Add data channels to an existing put transfer.</p>

<p>This function will cause the currently executing transfer operation to have additional data channels acquired if the attribute set allows it.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the transfer.
<br/>
<i>num_channels</i> The number of channels to add to the transfer.
<br/>
<i>stripe</i> The stripe number to have the channels added to.</p>
<p><b>Note</b></p>
<p>Do the plugins need to be notified when this happens?</p> <h3>globus_result_t globus_ftp_client_plugin_remove_data_channels (<b>globus_ftp_client_handle_t</b> * handle, unsigned int num_channels, unsigned int stripe)</h3>
<p>Remove data channels from an existing put transfer.</p>

<p>This function will cause the currently executing transfer operation to have data channels removed, if the attribute set allows it.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the transfer.
<br/>
<i>num_channels</i> The number of channels to remove from the transfer.
<br/>
<i>stripe</i> The stripe number to have the channels removed from.</p>
<p><b>Note</b></p>
<p>Do the plugins need to be notified when this happens?</p> <h3>globus_result_t globus_ftp_client_plugin_restart_chgrp (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const char * group, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing chgrp.</p>

<p>This function will cause the currently executing chgrp operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in chgrp events will receive a chgrp callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the chgrp.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original chgrp's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>group</i> The group name or ID to change the file to.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original chgrp's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the chgrp. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_chmod (<b>globus_ftp_client_handle_t</b> * handle, const char * url, int mode, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing chmod.</p>

<p>This function will cause the currently executing chmod operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in chmod events will receive a chmod callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the chmod.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original chmod's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>mode</i> The file mode that will be applied. Must be an octal number repre- senting the bit pattern for the new permissions.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original chmod's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the chmod. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_cksm (<b>globus_ftp_client_handle_t</b> * handle, const char * url, globus_off_t offset, globus_off_t length, const char * algorithm, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing cksm.</p>

<p>This function will cause the currently executing cksm operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in cksm events will receive a cksm callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the cksm.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original cksm's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>offset</i> File offset to start calculating checksum.</p><p><i>length</i> Length of data to read from the starting offset. Use -1 to read the entire file. <br/> <i>algorithm</i> A pointer to a string to be filled with the checksum of the file. On error the value pointed to by it is undefined.</p>
<p><i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original cksm's attribute set. <br/> <i>when</i> Absolute time for when to restart the cksm. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_delete (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing delete.</p>

<p>This function will cause the currently executing delete operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in delete events will receive a delete callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the delete.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original delete's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original delete's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the delete. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_feat (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing feat.</p>

<p>This function will cause the currently executing feat operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in feat events will receive a feat callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the feat.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original feat's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original feat's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the feat. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_get (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_restart_marker_t</b> * restart_marker, const globus_abstime_t * when)</h3>
<p>Restart an existing get.</p>

<p>This function will cause the currently executing transfer operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in get events will receive a get callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the get.
<br/>
<i>url</i> The source URL of the transfer. This may be different than the original get's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original get's attribute set. This may be useful when the plugin wishes to send restart markers to the FTP server to prevent re-sending the data which has already been sent.
<br/>
<i>restart_marker</i> Plugin-provided restart marker for resuming at a non-default restart point. This may be used to implement a persistent restart across process invocations. The default behavior if this is NULL is to use any restart information which has been received by the ftp client library while processing this operation when restarted.
<br/>
<i>when</i> Absolute time for when to restart the get. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_get_marker (<b>globus_ftp_client_handle_t</b> * handle, <b>globus_ftp_client_restart_marker_t</b> * marker)</h3>
<p>Get restart marker</p>

<p>This function will allow this user to get the restart marker associated with a restarted file transfer. This function may only be called within the get, put, or third party transfer callback in which the 'restart' argument is GLOBUS_TRUE</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the transfer.
<br/>
<i>marker</i> Pointer to an uninitialized restart marker type</p>
<p><b>Returns</b></p> <ul> <li>Error on NULL handle or marker</li> <li>Error on invalid use of function</li> <li>GLOBUS_SUCCESS (marker will be populated)</li>
</ul> <h3>globus_result_t globus_ftp_client_plugin_restart_list (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing list.</p>

<p>This function will cause the currently executing transfer operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in list events will receive a list callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the list.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original list's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original list's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the list. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_machine_list (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing machine list.</p>

<p>This function will cause the currently executing transfer operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in list events will receive a list callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the list.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original list's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original list's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the list. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_mkdir (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing mkdir.</p>

<p>This function will cause the currently executing operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in mkdir events will receive a mkdir callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the mkdir.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original mkdir's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original mkdir's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the mkdir. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_mlst (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing MLST.</p>

<p>This function will cause the currently executing transfer operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in list events will receive a list callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the list.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original list's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original list's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the list. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_modification_time (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart a modification time check operation.</p>

<p>This function will cause the currently executing modification time check operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in modification time operations will receive a modification time callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the operation.
<br/>
<i>url</i> The source URL of the modification time check. This may be different than the original operations URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new operation. This may be a modified version of the original operations's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the modification time check. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_move (<b>globus_ftp_client_handle_t</b> * handle, const char * source_url, const char * dest_url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing move.</p>

<p>This function will cause the currently executing move operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially new URLs and attributes.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in get events will receive a move callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the move.
<br/>
<i>source_url</i> The source URL of the move. This may be different than the original get's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>dest_url</i> The destination URL of the move. This may be different than the original get's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL. Note that only the path component of this URL is used.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original move's attribute set. This may be useful when the plugin wishes to send restart markers to the FTP server to prevent re-sending the data which has already been sent.
<br/>
<i>when</i> Absolute time for when to restart the move. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_put (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, <b>globus_ftp_client_restart_marker_t</b> * restart_marker, const globus_abstime_t * when)</h3>
<p>Restart an existing put.</p>

<p>This function will cause the currently executing transfer operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued but not called back will be resent once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in get events will receive a put callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the put.
<br/>
<i>url</i> The URL of the transfer. This may be different than the original put's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL. If the put is restarted with a different URL, the plugin must re-send any data which has already been acknowledged by it's callback.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original put's attribute set. This may be useful when the plugin wishes to send restart markers to the FTP server to prevent re-sending the data which has already been sent.
<br/>
<i>restart_marker</i> Plugin-provided restart marker for resuming at a non-default restart point. This may be used to implement a persistent restart across process invocations. The default behavior if this is NULL is to use any restart information which has been received by the ftp client library while processing this operation when restarted.
<br/>
<i>when</i> Absolute time for when to restart the put. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_recursive_list (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing recursive list.</p>

<p>This function will cause the currently executing transfer operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in list events will receive a list callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the list.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original list's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original list's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the list. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_rmdir (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing rmdir.</p>

<p>This function will cause the currently executing operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in rmdir events will receive a rmdir callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the rmdir.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original rmdir's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original rmdir's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the rmdir. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_size (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart a size check operation.</p>

<p>This function will cause the currently executing size check operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in size operations will receive a size callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the operation.
<br/>
<i>url</i> The source URL of the size check. This may be different than the original operations URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new operation. This may be a modified version of the original operations's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the size check. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_stat (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing STAT.</p>

<p>This function will cause the currently executing transfer operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in list events will receive a list callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the list.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original list's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original list's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the list. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_symlink (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const char * link_url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing symlink.</p>

<p>This function will cause the currently executing symlink operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in chgrp events will receive a chgrp callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the chgrp.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original symlink's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>link_url</i> The URL to symbolically link the file to.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original symlink's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the symlink. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_third_party_transfer (<b>globus_ftp_client_handle_t</b> * handle, const char * source_url, const <b>globus_ftp_client_operationattr_t</b> * source_attr, const char * dest_url, const <b>globus_ftp_client_operationattr_t</b> * dest_attr, <b>globus_ftp_client_restart_marker_t</b> * restart_marker, const globus_abstime_t * when)</h3>
<p>Restart an existing third-party transfer.</p>

<p>This function will cause the currently executing transfer operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URLs and attributes.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in third-party transfer events will receive a transfer callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the transfer.
<br/>
<i>source_url</i> The source URL of the transfer. This may be different than the original URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL
<br/>
<i>source_attr</i> The attributes to use for the new transfer. This may be a modified version of the original transfer's attribute set. This may be useful when the plugin wishes to send restart markers to the FTP server to prevent re-sending the data which has already been sent.
<br/>
<i>dest_url</i> The destination URL of the transfer. This may be different than the original destination URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>dest_attr</i> The attributes to use for the new transfer. This may be a modified version of the original transfer's attribute set. This may be useful when the plugin wishes to send restart markers to the FTP server to prevent re-sending the data which has already been sent.
<br/>
<i>restart_marker</i> Plugin-provided restart marker for resuming at a non-default restart point. This may be used to implement a persistent restart across process invocations. The default behavior if this is NULL is to use any restart information which has been received by the ftp client library while processing this operation when restarted.
<br/>
<i>when</i> Absolute time for when to restart the transfer. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_utime (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const struct tm * utime_time, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing utime.</p>

<p>This function will cause the currently executing utime operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in utime events will receive a utime callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the chgrp.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original utime's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>utime_time</i> The time value to change the file to.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original utime's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the utime. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h3>globus_result_t globus_ftp_client_plugin_restart_verbose_list (<b>globus_ftp_client_handle_t</b> * handle, const char * url, const <b>globus_ftp_client_operationattr_t</b> * attr, const globus_abstime_t * when)</h3>
<p>Restart an existing verbose list.</p>

<p>This function will cause the currently executing transfer operation to be restarted. When a restart happens, the operation will be silently aborted, and then restarted with potentially a new URL and attributes. Any data buffers which are currently queued will be cleared and reused once the connection is re-established.</p>

<p>The user will not receive any notification that a restart has happened. Each plugin which is interested in list events will receive a list callback with the restart boolean set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle which is associated with the list.
<br/>
<i>url</i> The destination URL of the transfer. This may be different than the original list's URL, if the plugin decides to redirect to another FTP server due to performance or reliability problems with the original URL.
<br/>
<i>attr</i> The attributes to use for the new transfer. This may be a modified version of the original list's attribute set.
<br/>
<i>when</i> Absolute time for when to restart the list. The current control and data connections will be stopped immediately. If this completes before <b>when</b>, then the restart will be delayed until that time. Otherwise, it will be immediately restarted.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
