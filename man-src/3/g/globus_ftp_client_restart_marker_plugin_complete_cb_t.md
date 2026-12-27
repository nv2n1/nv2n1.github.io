---

title: "globus_ftp_client_restart_marker_plugin_complete_cb_t(3)"
name: "globus_ftp_client_restart_marker_plugin_complete_cb_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_restart_marker_plugin_complete_cb_t/"
description: "globus_ftp_client_restart_marker_plugin – Restart Marker Plugin"
---

<p>globus_ftp_client_restart_marker_plugin – Restart Marker Plugin</p>
<p> <br/> - Restart Marker Plugin.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_FTP_CLIENT_RESTART_MARKER_PLUGIN_MODULE (&amp;globus_i_ftp_client_restart_marker_plugin_module)</code></pre><h3>Typedefs</h3><pre><code>typedef globus_bool_t(* globus_ftp_client_restart_marker_plugin_begin_cb_t) (void *user_arg, globus_ftp_client_handle_t *handle, const char *source_url, const char *dest_url, globus_ftp_client_restart_marker_t *user_saved_marker)
Transfer begin callback. typedef void(* globus_ftp_client_restart_marker_plugin_marker_cb_t) (void *user_arg, globus_ftp_client_handle_t *handle, globus_ftp_client_restart_marker_t *marker)
typedef void(* globus_ftp_client_restart_marker_plugin_complete_cb_t) (void *user_arg, globus_ftp_client_handle_t *handle, globus_object_t *error, const char *error_url)</code></pre><h3>Functions</h3><pre><code>globus_result_t globus_ftp_client_restart_marker_plugin_init (globus_ftp_client_plugin_t *plugin, globus_ftp_client_restart_marker_plugin_begin_cb_t begin_cb, globus_ftp_client_restart_marker_plugin_marker_cb_t marker_cb, globus_ftp_client_restart_marker_plugin_complete_cb_t complete_cb, void *user_arg)
globus_result_t globus_ftp_client_restart_marker_plugin_destroy (globus_ftp_client_plugin_t *plugin)</code></pre><h2>Detailed Description</h2>
<p>Restart Marker Plugin.</p>
<p>This plugin is intended to allow users to make restart markers persistent. During a transfer, every marker received will result in the user's 'marker' callback being called with the new restart marker that can be stored. If the application were to prematurely terminate (while transferring), the user (after restarting the application) could pass this stored marker back to the plugin via the 'begin' callback to force the transfer to be restarted from the last marked point.</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_FTP_CLIENT_RESTART_MARKER_PLUGIN_MODULE (&amp;globus_i_ftp_client_restart_marker_plugin_module)</h3>
<p>Module descriptor</p> <h2>Typedef Documentation</h2> <h3>typedef globus_bool_t(* globus_ftp_client_restart_marker_plugin_begin_cb_t) (void *user_arg, <b>globus_ftp_client_handle_t</b> *handle, const char *source_url, const char *dest_url, <b>globus_ftp_client_restart_marker_t</b> *user_saved_marker)</h3>
<p>Transfer begin callback. This callback is called when a get, put, or third party transfer is started.</p>

<p>The intended use for this callback is for the user to use the transfer urls to locate a restart marker in some persistent storage. If one is found, it should be copied into 'user_saved_marker' and the callback should return GLOBUS_TRUE. This will cause the transfer to be restarted using that restart marker. If one is not found, return GLOBUS_FALSE to indicate that the transfer should proceed from the beginning.</p>

<p>In any case, this is also an opportunity for the user to set up any storage in anticipation of restart markers for this transfer.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> this the client handle that this transfer will be occurring on
<br/>
<i>user_arg</i> this is the user_arg passed to the init func
<br/>
<i>source_url</i> source of the transfer (GLOBUS_NULL if 'put')
<br/>
<i>dest_url</i> dest of the transfer (GLOBUS_NULL if 'get')
<br/>
<i>user_saved_marker</i> pointer to an initialized restart marker</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_TRUE to indicate that the plugin should use 'user_saved_marker' to restart the transfer (and subsequently, destroy the marker)</li> <li>GLOBUS_FALSE to indicate that 'user_saved_marker' has not been modified, and that the transfer should proceed normally</li>
</ul> <h3>typedef void(* globus_ftp_client_restart_marker_plugin_complete_cb_t) (void *user_arg, <b>globus_ftp_client_handle_t</b> *handle, globus_object_t *error, const char *error_url)</h3>
<p>Transfer complete callback</p>

<p>This callback will be called upon transfer completion (successful or otherwise)</p>

<p><b>Parameters</b></p>
<p><i>handle</i> this the client handle that this transfer was occurring on
<br/>
<i>user_arg</i> this is the user_arg passed to the init func
<br/>
<i>error</i> the error object indicating what went wrong (GLOBUS_NULL on success)
<br/>
<i>error_url</i> the url which is the source of the above error (GLOBUS_NULL on success)</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n/a</dd>
</dl> <h3>typedef void(* globus_ftp_client_restart_marker_plugin_marker_cb_t) (void *user_arg, <b>globus_ftp_client_handle_t</b> *handle, <b>globus_ftp_client_restart_marker_t</b> *marker)</h3>
<p>Restart marker received callback</p>

<p>This callback will be called every time a restart marker is available.</p>

<p>To receive restart markers in a 'put' or 'third_party_transfer', the transfer must be in Extended Block mode. 'get' transfers will have their markers generated internally. Markers generated internally will be 'sent' at most, once per second.</p>

<p>The intended use for this callback is to allow the user to store this marker (most likely in place of any previous marker) in a format that the 'begin_cb' can parse and pass back.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> this the client handle that this transfer is occurring on
<br/>
<i>user_arg</i> this is the user_arg passed to the init func
<br/>
<i>marker</i> the restart marker that has been received. This marker is owned by the caller. The user must use the copy method to keep it. Note: this restart marker currently contains all ranges received as of yet. Should I instead only pass a marker with the ranges just made available? If so, the user may need a way to combine restart markers (globus_ftp_client_restart_marker_combine)</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n/a</dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_restart_marker_plugin_destroy (<b>globus_ftp_client_plugin_t</b> * plugin)</h3>
<p>Destroy restart marker plugin</p>

<p>Frees up memory associated with plugin</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> plugin previously initialized with init (above)</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>Error on NULL plugin</li>
</ul> <h3>globus_result_t globus_ftp_client_restart_marker_plugin_init (<b>globus_ftp_client_plugin_t</b> * plugin, <b>globus_ftp_client_restart_marker_plugin_begin_cb_t</b> begin_cb, <b>globus_ftp_client_restart_marker_plugin_marker_cb_t</b> marker_cb, <b>globus_ftp_client_restart_marker_plugin_complete_cb_t</b> complete_cb, void * user_arg)</h3>
<p>Initialize a restart marker plugin</p>

<p>This function initializes a restart marker plugin. Any params except for the plugin may be GLOBUS_NULL</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> a pointer to a plugin type to be initialized
<br/>
<i>user_arg</i> a pointer to some user specific data that will be provided to all callbacks
<br/>
<i>begin_cb</i> the callback to be called upon the start of a transfer
<br/>
<i>marker_cb</i> the callback to be called with every restart marker received
<br/>
<i>complete_cb</i> the callback to be called to indicate transfer completion</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>Error on NULL plugin</li> <li>Error on init internal plugin</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
