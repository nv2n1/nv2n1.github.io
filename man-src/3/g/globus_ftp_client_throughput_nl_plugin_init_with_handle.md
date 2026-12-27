---

title: "globus_ftp_client_throughput_nl_plugin_init_with_handle(3)"
name: "globus_ftp_client_throughput_nl_plugin_init_with_handle"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_throughput_nl_plugin_init_with_handle/"
description: "globus_ftp_client_throughput_nl_plugin – Netlogger Throughput Plugin"
---

<p>globus_ftp_client_throughput_nl_plugin – Netlogger Throughput Plugin</p>
<p> <br/> - Netlogger Throughput Plugin.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_FTP_CLIENT_THROUGHPUT_NL_PLUGIN_MODULE (&amp;globus_i_ftp_client_throughput_nl_plugin_module)</code></pre><h3>Functions</h3><pre><code>globus_result_t globus_ftp_client_throughput_nl_plugin_init (globus_ftp_client_plugin_t *plugin, const char *nl_url, const char *prog_name, const char *opaque_string)
globus_result_t globus_ftp_client_throughput_nl_plugin_init_with_handle (globus_ftp_client_plugin_t *plugin, NLhandle *nl_handle, const char *opaque_string)
globus_result_t globus_ftp_client_throughput_nl_plugin_destroy (globus_ftp_client_plugin_t *plugin)
globus_result_t globus_ftp_client_throughput_nl_plugin_set_callbacks (globus_ftp_client_plugin_t *plugin, globus_ftp_client_throughput_plugin_begin_cb_t begin_cb, globus_ftp_client_throughput_plugin_stripe_cb_t per_stripe_cb, globus_ftp_client_throughput_plugin_total_cb_t total_cb, globus_ftp_client_throughput_plugin_complete_cb_t complete_cb, void *user_specific)</code></pre><h2>Detailed Description</h2>
<p>Netlogger Throughput Plugin.</p>
<p>This plugin allows a user to easily use the throughput plugin to log performance data vi Netlogger.</p>

<p>The plugin will log the following Event Types with its coressponding info</p>

<p>TransferPerfTotal : This event type will be sent every time a throughput plugin total callback is received.</p>

<ul> <li>URL.SOURCE &lt;string&gt; Source url of transfer</li> <li>URL.DEST &lt;string&gt; Dest url of transfer</li> <li>BYTES &lt;int&gt; Total bytes transferred thus far</li> <li>BW.CURRENT &lt;float&gt; Current (instantaneous) bandwidth</li> <li>BW.AVG &lt;float&gt; Average (instantaneous) bandwidth</li>
</ul>
<p>TransferPerfStripe : This event type will be sent every time a throughput plugin stripe callback is received.</p>

<ul> <li>URL.SOURCE &lt;string&gt; Source url of transfer</li> <li>URL.DEST &lt;string&gt; Dest url of transfer</li> <li>INDEX &lt;int&gt; The stripe index the event applies to</li> <li>BYTES &lt;int&gt; Total bytes transferred thus far on this stripe</li> <li>BW.CURRENT &lt;float&gt; Current (instantaneous) bandwidth on this stripe</li> <li>BW.AVG &lt;float&gt; Average (instantaneous) bandwidth on this stripe</li>
</ul>
<p>TransferBegin : This event type will be sent every time a throughput plugin begin callback is received.</p>

<ul> <li>URL.SOURCE &lt;string&gt; Source url of transfer</li> <li>URL.DEST &lt;string&gt; Dest url of transfer</li>
</ul>
<p>TransferEnd : This event type will be sent every time a throughput plugin complete callback is received.</p>

<dl> 
<dt>•</dt> 
<dd>SUCCESS &lt;bool&gt; Completion status</dd>
</dl> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_FTP_CLIENT_THROUGHPUT_NL_PLUGIN_MODULE (&amp;globus_i_ftp_client_throughput_nl_plugin_module)</h3>
<p>Module descriptor</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_throughput_nl_plugin_destroy (<b>globus_ftp_client_plugin_t</b> * plugin)</h3>
<p>Destroy netlogger wrapped throughput plugin</p>

<p>Frees up memory associated with plugin</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> plugin previously initialized with init (above)</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>Error on NULL plugin</li>
</ul> <h3>globus_result_t globus_ftp_client_throughput_nl_plugin_init (<b>globus_ftp_client_plugin_t</b> * plugin, const char * nl_url, const char * prog_name, const char * opaque_string)</h3>
<p>Initialize netlogger wrapped throughput plugin</p>

<p>This will initialize a netlogger wrapped throughput plugin. Note that the nl_url may be NULL. Regardless of what nl_host is set to, if the env variable NL_DEST_ENV is set, logging will always occur to that location.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> a plugin to be initialized
<br/>
<i>nl_url</i> the url to log to (May be NULL) Valid urls are: file://tmp/netlog.log x-netlog://host[:port] x-syslog://localhost
<br/>
<i>prog_name</i> This is used as the prog name in the NetLoggerOpen call
<br/>
<i>opaque_string</i> this is an opaque string that will be inserted into all logged statements. (may be NULL)</p>
<p><b>Returns</b></p> <ul> <li>Error on NULL plugin or failure to init throughput plugin</li> <li>Error on NetLogger open</li> <li>GLOBUS_SUCCESS</li>
</ul> <h3>globus_result_t globus_ftp_client_throughput_nl_plugin_init_with_handle (<b>globus_ftp_client_plugin_t</b> * plugin, NLhandle * nl_handle, const char * opaque_string)</h3>
<p>Initialize netlogger wrapped throughput plugin</p>

<p>This will initialize a netlogger wrapped throughput plugin. Instead of passing a NetLogger url as in the plain init func, you can pass in a previously 'Open'ed NLhandle. This handle will not be destroyed by this plugin.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> a plugin to be initialized
<br/>
<i>nl_handle</i> a previously opened NetLogger handle
<br/>
<i>opaque_string</i> this is an opaque string that will be inserted into all logged statements. (may be NULL)</p>
<p><b>Returns</b></p> <ul> <li>Error on NULL plugin or failure to init throughput plugin</li> <li>Error on NetLogger open</li> <li>GLOBUS_SUCCESS</li>
</ul> <h3>globus_result_t globus_ftp_client_throughput_nl_plugin_set_callbacks (<b>globus_ftp_client_plugin_t</b> * plugin, <b>globus_ftp_client_throughput_plugin_begin_cb_t</b> begin_cb, <b>globus_ftp_client_throughput_plugin_stripe_cb_t</b> per_stripe_cb, <b>globus_ftp_client_throughput_plugin_total_cb_t</b> total_cb, <b>globus_ftp_client_throughput_plugin_complete_cb_t</b> complete_cb, void * user_specific)</h3>
<p>Receive throughput callbacks</p>

<p>You can still get the automatic netlogging of throughput along with receiving the same throughput callbacks that the throughput plugin provides by using this function to set these callbacks. Note that the callbacks are defined the same as in the throughput plugin</p>

<p><b>Parameters</b></p>
<p><i>plugin</i>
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
<p><b>Returns</b></p> <ul> <li>Error on NULL or invalid plugin</li> <li>GLOBUS_SUCCESS</li>
</ul> <p><b>See also</b></p>
<p><b>Throughput Performance Plugin</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
