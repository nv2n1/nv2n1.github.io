---

title: "globus_ftp_client_handle_set_user_pointer(3)"
name: "globus_ftp_client_handle_set_user_pointer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_handle_set_user_pointer/"
description: "globus_ftp_client_handle – Handle Management"
---

<p>globus_ftp_client_handle – Handle Management</p>
<p> <br/> - Handle Management.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_i_ftp_client_data_target_t Data connection caching information. struct globus_i_ftp_client_handle_t FTP Client handle implementation.</p><h3>Typedefs</h3><pre><code>typedef struct globus_i_ftp_client_handle_t * globus_ftp_client_handle_t
FTP Client Handle. typedef struct globus_i_ftp_client_handle_t globus_i_ftp_client_handle_t
FTP Client handle implementation.</code></pre><h3>Initialize</h3><pre><code>globus_result_t globus_ftp_client_handle_init (globus_ftp_client_handle_t *handle, globus_ftp_client_handleattr_t *attr)</code></pre><h3>Destroy</h3><pre><code>globus_result_t globus_ftp_client_handle_destroy (globus_ftp_client_handle_t *handle)</code></pre><h3>URL Caching</h3><pre><code>globus_result_t globus_ftp_client_handle_cache_url_state (globus_ftp_client_handle_t *handle, const char *url)
globus_result_t globus_ftp_client_handle_flush_url_state (globus_ftp_client_handle_t *handle, const char *url)</code></pre><h3>User Pointer</h3><pre><code>globus_result_t globus_ftp_client_handle_set_user_pointer (globus_ftp_client_handle_t *handle, void *user_pointer)</code></pre><h3>Plugins</h3><pre><code>globus_result_t globus_ftp_client_handle_add_plugin (globus_ftp_client_handle_t *handle, globus_ftp_client_plugin_t *plugin)
globus_result_t globus_ftp_client_handle_remove_plugin (globus_ftp_client_handle_t *handle, globus_ftp_client_plugin_t *plugin)</code></pre><h2>Detailed Description</h2>
<p>Handle Management.</p>
<p>Create/Destroy/Modify an FTP Client Handle.</p>

<p>Within the Globus FTP Client Library, all FTP operations require a handle parameter. Currently, only one FTP operation may be in progress at once per FTP handle. FTP connections may be cached between FTP operations, for improved performance.</p>

<p>This section defines operations to create and destroy FTP Client handles, as well as to modify handles' connection caches.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>globus_i_ftp_client_handle_t</b>* <b>globus_ftp_client_handle_t</b></h3>
<p>FTP Client Handle. An FTP client handle is used to associate state with a group of operations. Handles can have <b>attributes</b> associated with them. All FTP <b>operations </b> take a handle pointer as a parameter.</p>

<p><b>See also</b></p>
<p><b>globus_ftp_client_handle_init()</b>, <b>globus_ftp_client_handle_destroy()</b>, <b>globus_ftp_client_handleattr_t</b></p> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_handle_add_plugin (<b>globus_ftp_client_handle_t</b> * handle, <b>globus_ftp_client_plugin_t</b> * plugin)</h3>
<p>Add a plugin to an FTP client handle.</p>

<p>This function adds a plugin to an FTP client handle after it has been created. Plugins may be added to an ftp client handle whenever an operation is not in progress. The plugin will be appended to the list of plugins present in the handle, and will be invoked during any subsequent operations processed with this handle.</p>

<p>Only one instance of a particular plugin may be added to a particular handle.</p>

<p>Plugins may be removed from a handle by calling globus_ftp_client_remove_plugin().</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The FTP client handle to set or query.
<br/>
<i>plugin</i> A pointer to the plugin structure to add to this handle.</p>
<p><b>See also</b></p>
<p>globus_ftp_client_remove_plugin(), globus_ftp_clent_handleattr_add_plugin(), globus_ftp_clent_handleattr_remove_plugin()</p> <h3>globus_result_t globus_ftp_client_handle_cache_url_state (<b>globus_ftp_client_handle_t</b> * handle, const char * url)</h3>
<p>Cache connections to an FTP server.</p>

<p>Explicitly cache connections to URL server in an FTP handle. When an URL is cached, the client library will not close the connection to the URL server after a file transfer completes.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Handle which will contain a cached connection to the URL server.
<br/>
<i>url</i> The URL of the FTP or GSIFTP server to cache.</p>
<p><b>See also</b></p>
<p>globus_ftp_client_flush_url_state()</p> <h3>globus_result_t globus_ftp_client_handle_destroy (<b>globus_ftp_client_handle_t</b> * handle)</h3>
<p>Destroy a client FTP handle.</p>

<p>A FTP client handle may not be destroyed if a get, put, or third-party transfer is in progress.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to be destroyed.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_handle_init()</b></p> <h3>globus_result_t globus_ftp_client_handle_flush_url_state (<b>globus_ftp_client_handle_t</b> * handle, const char * url)</h3>
<p>Remove a cached connection from the FTP client handle.</p>

<p>Explicitly remove a cached connection to an FTP server from the FTP handle. If an idle connection to an FTP server exists, it will be closed.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Handle which will contain a cached connection to the URL server.
<br/>
<i>url</i> The URL of the FTP or GSIFTP server to cache.</p> <h3>globus_result_t globus_ftp_client_handle_init (<b>globus_ftp_client_handle_t</b> * handle, <b>globus_ftp_client_handleattr_t</b> * attr)</h3>
<p>Initialize a client FTP handle.</p>

<p>Initialize an FTP handle which can be used in subsequent get, put, or transfer requests. A handle may have at most one get, put, or third-party transfer in progress.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to be initialized.
<br/>
<i>attr</i> Initial attributes to be used to create this handle.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_handle_destroy()</b></p> <h3>globus_result_t globus_ftp_client_handle_remove_plugin (<b>globus_ftp_client_handle_t</b> * handle, <b>globus_ftp_client_plugin_t</b> * plugin)</h3>
<p>Remove a plugin to an FTP client handle.</p>

<p>This function removes a plugin from an FTP client handle after it has been created. Plugins may be removed from an ftp client handle whenever an operation is not in progress. The plugin will be removed from the list of plugins, and will not be used during any subsequent operations processed with this handle.</p>

<p>This function can remove plugins which were added at <b>handle initialization time</b> or by calling <b>globus_ftp_client_handle_add_plugin()</b>.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The FTP client handle to set or query.
<br/>
<i>plugin</i> A pointer to the plugin structure to remove from this handle.</p>
<p><b>See also</b></p>
<p>globus_ftp_client_add_plugin(), globus_ftp_clent_handleattr_add_plugin(), globus_ftp_clent_handleattr_remove_plugin()</p> <h3>globus_result_t globus_ftp_client_handle_set_user_pointer (<b>globus_ftp_client_handle_t</b> * handle, void * user_pointer)</h3>
<p>Set/Get the user pointer field from an ftp client handle.</p>

<p>The user pointer is provided to all the user of the FTP client library to associate a pointer to any application-specific data to an FTP client handle. This pointer is never internally used by the client library.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The FTP client handle to set or query.
<br/>
<i>user_pointer</i> The value of the user pointer field.</p>
<p><b>Note</b></p>
<p>Access to the user_pointer are not synchronized, the user must take care to make sure that multiple threads are not modifying it's value.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
