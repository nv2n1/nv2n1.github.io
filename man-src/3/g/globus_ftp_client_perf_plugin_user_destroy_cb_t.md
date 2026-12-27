---

title: "globus_ftp_client_perf_plugin_user_destroy_cb_t(3)"
name: "globus_ftp_client_perf_plugin_user_destroy_cb_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_perf_plugin_user_destroy_cb_t/"
description: "globus_ftp_client_perf_plugin – Performance Marker Plugin"
---

<p>globus_ftp_client_perf_plugin – Performance Marker Plugin</p>
<p> <br/> - Performance Marker Plugin.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_FTP_CLIENT_PERF_PLUGIN_MODULE (&amp;globus_i_ftp_client_perf_plugin_module)</code></pre><h3>Typedefs</h3><pre><code>typedef void(* globus_ftp_client_perf_plugin_begin_cb_t) (void *user_specific, globus_ftp_client_handle_t *handle, const char *source_url, const char *dest_url, globus_bool_t restart)
typedef void(* globus_ftp_client_perf_plugin_marker_cb_t) (void *user_specific, globus_ftp_client_handle_t *handle, time_t time_stamp_int, char time_stamp_tenth, int stripe_ndx, int num_stripes, globus_off_t nbytes)
typedef void(* globus_ftp_client_perf_plugin_complete_cb_t) (void *user_specific, globus_ftp_client_handle_t *handle, globus_bool_t success)
typedef void *(* globus_ftp_client_perf_plugin_user_copy_cb_t) (void *user_specific)
typedef void(* globus_ftp_client_perf_plugin_user_destroy_cb_t) (void *user_specific)</code></pre><h3>Functions</h3><pre><code>globus_result_t globus_ftp_client_perf_plugin_init (globus_ftp_client_plugin_t *plugin, globus_ftp_client_perf_plugin_begin_cb_t begin_cb, globus_ftp_client_perf_plugin_marker_cb_t marker_cb, globus_ftp_client_perf_plugin_complete_cb_t complete_cb, void *user_specific)
globus_result_t globus_ftp_client_perf_plugin_set_copy_destroy (globus_ftp_client_plugin_t *plugin, globus_ftp_client_perf_plugin_user_copy_cb_t copy_cb, globus_ftp_client_perf_plugin_user_destroy_cb_t destroy_cb)
globus_result_t globus_ftp_client_perf_plugin_destroy (globus_ftp_client_plugin_t *plugin)
globus_result_t globus_ftp_client_perf_plugin_get_user_specific (globus_ftp_client_plugin_t *plugin, void **user_specific)</code></pre><h2>Detailed Description</h2>
<p>Performance Marker Plugin.</p>
<p>The FTP Performance Marker plugin allows the user to obtain performance markers for all types of transfers except a third party transfer in which Extended Block mode is not enabled.</p>

<p>These markers may be generated internally, or they may be received from a server ('put' or third_party_transfer' only).</p>

<p>Copy constructor and destructor callbacks are also provided to allow one to more easily layer other plugins on top of this one.</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_FTP_CLIENT_PERF_PLUGIN_MODULE (&amp;globus_i_ftp_client_perf_plugin_module)</h3>
<p>Module descriptor</p> <h2>Typedef Documentation</h2> <h3>typedef void(* globus_ftp_client_perf_plugin_begin_cb_t) (void *user_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *source_url, const char *dest_url, globus_bool_t restart)</h3>
<p>Transfer begin callback</p>

<p>This callback is called when a get, put, or third party transfer is started. Note that it is possible for this callback to be made multiple times before ever receiving the complete callback... this would be the case if a transfer was restarted. The 'restart' will indicate whether or not we have been restarted.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> this the client handle that this transfer will be occurring on
<br/>
<i>user_specific</i> this is user specific data either created by the copy method, or, if a copy method was not specified, the value passed to init
<br/>
<i>source_url</i> source of the transfer (GLOBUS_NULL if 'put')
<br/>
<i>dest_url</i> dest of the transfer (GLOBUS_NULL if 'get')
<br/>
<i>restart</i> boolean indicating whether this callback is result of a restart</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n/a</dd>
</dl> <h3>typedef void(* globus_ftp_client_perf_plugin_complete_cb_t) (void *user_specific, <b>globus_ftp_client_handle_t</b> *handle, globus_bool_t success)</h3>
<p>Transfer complete callback</p>

<p>This callback will be called upon transfer completion (successful or otherwise)</p>

<p><b>Parameters</b></p>
<p><i>handle</i> this the client handle that this transfer was occurring on
<br/>
<i>user_specific</i> this is user specific data either created by the copy method, or, if a copy method was not specified, the value passed to init
<br/>
<i>success</i> indicates whether this transfer completed successfully or was interrupted (by error or abort)</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n/a</dd>
</dl> <h3>typedef void(* globus_ftp_client_perf_plugin_marker_cb_t) (void *user_specific, <b>globus_ftp_client_handle_t</b> *handle, time_t time_stamp_int, char time_stamp_tenth, int stripe_ndx, int num_stripes, globus_off_t nbytes)</h3>
<p>Performance marker received callback</p>

<p>This callback is called for all types of transfers except a third party in which extended block mode is not used (because 112 perf markers won't be sent in that case). For extended mode 'put' and '3pt', actual 112 perf markers will be used and the frequency of this callback is dependent upon the frequency those messages are received. For 'put' in which extended block mode is not enabled and 'get' transfers, the information in this callback will be determined locally and the frequency of this callback will be at a maximum of one per second.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> this the client handle that this transfer is occurring on
<br/>
<i>user_specific</i> this is user specific data either created by the copy method, or, if a copy method was not specified, the value passed to init
<br/>
<i>time_stamp_int</i> the timestamp at which the number of bytes is valid (integer part)
<br/>
<i>time_stamp_tenth</i> the timestamp at which the number of bytes is valid (tenth part)
<br/>
<i>stripe_ndx</i> the stripe index this data refers to
<br/>
<i>num_stripes</i> total number of stripes involved in this transfer
<br/>
<i>nbytes</i> the total bytes transferred on this stripe</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n/a</dd>
</dl> <h3>typedef void *(* globus_ftp_client_perf_plugin_user_copy_cb_t) (void *user_specific)</h3>
<p>Copy constructor</p>

<p>This callback will be called when a copy of this plugin is made, it is intended to allow initialization of a new user_specific data</p>

<p><b>Parameters</b></p>
<p><i>user_specific</i> this is user specific data either created by this copy method, or the value passed to init</p>
<p><b>Returns</b></p> <ul> <li>a pointer to a user specific piece of data</li> <li>GLOBUS_NULL (does not indicate error)</li>
</ul> <h3>typedef void(* globus_ftp_client_perf_plugin_user_destroy_cb_t) (void *user_specific)</h3>
<p>Destructor</p>

<p>This callback will be called when a copy of this plugin is destroyed, it is intended to allow the user to free up any memory associated with the user specific data</p>

<p><b>Parameters</b></p>
<p><i>user_specific</i> this is user specific data created by the copy method</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n/a</dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_perf_plugin_destroy (<b>globus_ftp_client_plugin_t</b> * plugin)</h3>
<p>Destroy performance marker plugin</p>

<p>Frees up memory associated with plugin</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> plugin previously initialized with init (above)</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>Error on NULL plugin</li>
</ul> <h3>globus_result_t globus_ftp_client_perf_plugin_get_user_specific (<b>globus_ftp_client_plugin_t</b> * plugin, void ** user_specific)</h3>
<p>Retrieve user specific pointer</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> plugin previously initialized with init (above)
<br/>
<i>user_specific</i> pointer to storage for user_specific pointer</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>Error on NULL plugin</li> <li>Error on NULL user_specific</li>
</ul> <h3>globus_result_t globus_ftp_client_perf_plugin_init (<b>globus_ftp_client_plugin_t</b> * plugin, <b>globus_ftp_client_perf_plugin_begin_cb_t</b> begin_cb, <b>globus_ftp_client_perf_plugin_marker_cb_t</b> marker_cb, <b>globus_ftp_client_perf_plugin_complete_cb_t</b> complete_cb, void * user_specific)</h3>
<p>Initialize a perf plugin</p>

<p>This function initializes a performance marker plugin. Any params except for the plugin may be GLOBUS_NULL</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> a pointer to a plugin type to be initialized
<br/>
<i>user_specific</i> a pointer to some user specific data that will be provided to all callbacks
<br/>
<i>begin_cb</i> the callback to be called upon the start of a transfer
<br/>
<i>marker_cb</i> the callback to be called with every performance marker received
<br/>
<i>complete_cb</i> the callback to be called to indicate transfer completion</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>Error on NULL plugin</li> <li>Error on init internal plugin</li>
</ul> <h3>globus_result_t globus_ftp_client_perf_plugin_set_copy_destroy (<b>globus_ftp_client_plugin_t</b> * plugin, <b>globus_ftp_client_perf_plugin_user_copy_cb_t</b> copy_cb, <b>globus_ftp_client_perf_plugin_user_destroy_cb_t</b> destroy_cb)</h3>
<p>Set user copy and destroy callbacks</p>

<p>Use this to have the plugin make callbacks any time a copy of this plugin is being made. This will allow the user to keep state for different handles.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> plugin previously initialized with init (above)
<br/>
<i>copy_cb</i> func to be called when a copy is needed
<br/>
<i>destroy_cb</i> func to be called when a copy is to be destroyed</p>
<p><b>Returns</b></p> <ul> <li>Error on NULL arguments</li> <li>GLOBUS_SUCCESS</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
