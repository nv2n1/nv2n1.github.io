---

title: "globus_ftp_client_throughput_plugin_get_user_specific(3)"
name: "globus_ftp_client_throughput_plugin_get_user_specific"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_throughput_plugin_get_user_specific/"
description: "globus_ftp_client_throughput_plugin – Throughput Performance Plugin"
---

<p>globus_ftp_client_throughput_plugin – Throughput Performance Plugin</p>
<p> <br/> - Throughput Performance Plugin.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_FTP_CLIENT_THROUGHPUT_PLUGIN_MODULE (&amp;globus_i_ftp_client_throughput_plugin_module)</code></pre><h3>Typedefs</h3><pre><code>typedef void(* globus_ftp_client_throughput_plugin_begin_cb_t) (void *user_specific, globus_ftp_client_handle_t *handle, const char *source_url, const char *dest_url)
typedef void(* globus_ftp_client_throughput_plugin_stripe_cb_t) (void *user_specific, globus_ftp_client_handle_t *handle, int stripe_ndx, globus_off_t bytes, float instantaneous_throughput, float avg_throughput)
typedef void(* globus_ftp_client_throughput_plugin_total_cb_t) (void *user_specific, globus_ftp_client_handle_t *handle, globus_off_t bytes, float instantaneous_throughput, float avg_throughput)
typedef void(* globus_ftp_client_throughput_plugin_complete_cb_t) (void *user_specific, globus_ftp_client_handle_t *handle, globus_bool_t success)
typedef void *(* globus_ftp_client_throughput_plugin_user_copy_cb_t) (void *user_specific)
typedef void(* globus_ftp_client_throughput_plugin_user_destroy_cb_t) (void *user_specific)</code></pre><h3>Functions</h3><pre><code>globus_result_t globus_ftp_client_throughput_plugin_init (globus_ftp_client_plugin_t *plugin, globus_ftp_client_throughput_plugin_begin_cb_t begin_cb, globus_ftp_client_throughput_plugin_stripe_cb_t per_stripe_cb, globus_ftp_client_throughput_plugin_total_cb_t total_cb, globus_ftp_client_throughput_plugin_complete_cb_t complete_cb, void *user_specific)
globus_result_t globus_ftp_client_throughput_plugin_set_copy_destroy (globus_ftp_client_plugin_t *plugin, globus_ftp_client_throughput_plugin_user_copy_cb_t copy_cb, globus_ftp_client_throughput_plugin_user_destroy_cb_t destroy_cb)
globus_result_t globus_ftp_client_throughput_plugin_destroy (globus_ftp_client_plugin_t *plugin)
globus_result_t globus_ftp_client_throughput_plugin_get_user_specific (globus_ftp_client_plugin_t *plugin, void **user_specific)</code></pre><h2>Detailed Description</h2>
<p>Throughput Performance Plugin.</p>
<p>The FTP Throughput Performance plugin allows the user to obtain calculated performance information for all types of transfers except a third party transfer in which Extended Block mode is not enabled.</p>

<p>Note: Since this plugin is built on top of the Performance Marker Plugin, it is not possible to associate both plugins with a handle</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_FTP_CLIENT_THROUGHPUT_PLUGIN_MODULE (&amp;globus_i_ftp_client_throughput_plugin_module)</h3>
<p>Module descriptor</p> <h2>Typedef Documentation</h2> <h3>typedef void(* globus_ftp_client_throughput_plugin_begin_cb_t) (void *user_specific, <b>globus_ftp_client_handle_t</b> *handle, const char *source_url, const char *dest_url)</h3>
<p>Transfer begin callback</p>

<p>This callback will be called when a transfer begins</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The client handle associated with this transfer
<br/>
<i>user_specific</i> User argument passed to globus_ftp_client_throughput_plugin_init
<br/>
<i>source_url</i> source of the transfer (GLOBUS_NULL if 'put')
<br/>
<i>dest_url</i> dest of the transfer (GLOBUS_NULL if 'get')</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n/a</dd>
</dl> <h3>typedef void(* globus_ftp_client_throughput_plugin_complete_cb_t) (void *user_specific, <b>globus_ftp_client_handle_t</b> *handle, globus_bool_t success)</h3>
<p>Transfer complete callback</p>

<p>This callback will be called upon transfer completion (successful or otherwise)</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The client handle associated with this transfer
<br/>
<i>user_specific</i> User argument passed to globus_ftp_client_throughput_plugin_init
<br/>
<i>success</i> indicates whether this transfer completed successfully or was interrupted (by error or abort)</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n/a</dd>
</dl> <h3>typedef void(* globus_ftp_client_throughput_plugin_stripe_cb_t) (void *user_specific, <b>globus_ftp_client_handle_t</b> *handle, int stripe_ndx, globus_off_t bytes, float instantaneous_throughput, float avg_throughput)</h3>
<p>Stripe performance throughput callback</p>

<p>This callback will be called with every performance callback that is received by the perf plugin. The first callback for each stripe_ndx will have an instantaneous_throughput based from the time the command was sent.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The client handle associated with this transfer
<br/>
<i>user_specific</i> User argument passed to globus_ftp_client_throughput_plugin_init
<br/>
<i>bytes</i> The total number of bytes received on this stripe
<br/>
<i>instantaneous_throughput</i> Instanteous throughput on this stripe (bytes / sec)
<br/>
<i>avg_throughput</i> Average throughput on this stripe (bytes / sec)
<br/>
<i>stripe_ndx</i> This stripe's index</p> <h3>typedef void(* globus_ftp_client_throughput_plugin_total_cb_t) (void *user_specific, <b>globus_ftp_client_handle_t</b> *handle, globus_off_t bytes, float instantaneous_throughput, float avg_throughput)</h3>
<p>Total performance throughput callback</p>

<p>This callback will be called with every performance callback that is received by the perf plugin. The first callback for will have an instantaneous_throughput based from the time the command was sent. This callback will be called after the per_stripe_cb</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The client handle associated with this transfer
<br/>
<i>user_specific</i> User argument passed to globus_ftp_client_throughput_plugin_init
<br/>
<i>bytes</i> The total number of bytes received on all stripes
<br/>
<i>instantaneous_throughput</i> Total instanteous throughput on all stripes (bytes / sec)
<br/>
<i>avg_throughput</i> Average total throughput on all stripes (bytes / sec)</p> <h3>typedef void *(* globus_ftp_client_throughput_plugin_user_copy_cb_t) (void *user_specific)</h3>
<p>Copy constructor</p>

<p>This callback will be called when a copy of this plugin is made, it is intended to allow initialization of a new user_specific data</p>

<p><b>Parameters</b></p>
<p><i>user_specific</i> this is user specific data either created by this copy method, or the value passed to init</p>
<p><b>Returns</b></p> <ul> <li>a pointer to a user specific piece of data</li> <li>GLOBUS_NULL (does not indicate error)</li>
</ul> <h3>typedef void(* globus_ftp_client_throughput_plugin_user_destroy_cb_t) (void *user_specific)</h3>
<p>Destructor</p>

<p>This callback will be called when a copy of this plugin is destroyed, it is intended to allow the user to free up any memory associated with the user specific data</p>

<p><b>Parameters</b></p>
<p><i>user_specific</i> this is user specific data created by the copy method</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>n/a</dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_throughput_plugin_destroy (<b>globus_ftp_client_plugin_t</b> * plugin)</h3>
<p>Destroy throughput plugin</p>

<p>Frees up memory associated with plugin</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> plugin previously initialized with init (above)</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>Error on NULL plugin</li>
</ul> <h3>globus_result_t globus_ftp_client_throughput_plugin_get_user_specific (<b>globus_ftp_client_plugin_t</b> * plugin, void ** user_specific)</h3>
<p>Retrieve user specific pointer</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> plugin previously initialized with init (above)
<br/>
<i>user_specific</i> pointer to storage for user_specific pointer</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>Error on NULL plugin</li> <li>Error on NULL user_specific</li>
</ul> <h3>globus_result_t globus_ftp_client_throughput_plugin_init (<b>globus_ftp_client_plugin_t</b> * plugin, <b>globus_ftp_client_throughput_plugin_begin_cb_t</b> begin_cb, <b>globus_ftp_client_throughput_plugin_stripe_cb_t</b> per_stripe_cb, <b>globus_ftp_client_throughput_plugin_total_cb_t</b> total_cb, <b>globus_ftp_client_throughput_plugin_complete_cb_t</b> complete_cb, void * user_specific)</h3>
<p>Throughput plugin init</p>

<p>Use this function to initialize a throughput plugin. The throughput plugin sits on top of the perf_plugin. The only required param is 'plugin', all others may be GLOBUS_NULL</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> a pointer to a plugin type to be initialized
<br/>
<i>begin_cb</i> the callback to be called upon the start of a transfer
<br/>
<i>per_stripe_cb</i> the callback to be called every time updated throughput info is available for a given stripe
<br/>
<i>total_cb</i> the callback to be called every time updated throughput info is available for any stripe
<br/>
<i>complete_cb</i> the callback to be called to indicate transfer completion
<br/>
<i>user_specific</i> a pointer to some user specific data that will be provided to all callbacks</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>Error on NULL plugin</li> <li>Error on init perf plugin</li>
</ul> <h3>globus_result_t globus_ftp_client_throughput_plugin_set_copy_destroy (<b>globus_ftp_client_plugin_t</b> * plugin, <b>globus_ftp_client_throughput_plugin_user_copy_cb_t</b> copy_cb, <b>globus_ftp_client_throughput_plugin_user_destroy_cb_t</b> destroy_cb)</h3>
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
