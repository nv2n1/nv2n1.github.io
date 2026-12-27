---

title: "globus_ftp_client_restart_plugin_destroy(3)"
name: "globus_ftp_client_restart_plugin_destroy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_restart_plugin_destroy/"
description: "globus_ftp_client_restart_plugin – Restart Plugin"
---

<p>globus_ftp_client_restart_plugin – Restart Plugin</p>
<p> <br/> - Restart Plugin.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_FTP_CLIENT_RESTART_PLUGIN_MODULE (&amp;globus_i_ftp_client_restart_plugin_module)</code></pre><h3>Functions</h3><pre><code>globus_result_t globus_ftp_client_restart_plugin_init (globus_ftp_client_plugin_t *plugin, int max_retries, globus_reltime_t *interval, globus_abstime_t *deadline)
globus_result_t globus_ftp_client_restart_plugin_destroy (globus_ftp_client_plugin_t *plugin)</code></pre><h2>Detailed Description</h2>
<p>Restart Plugin.</p>
<p>The restart plugin implements one scheme for providing reliability functionality for the FTP Client library. Other plugins may be developed to provide other methods of reliability.</p>

<p>The specific functionality of this plugin is to restart any FTP operation when a fault occurs. The plugin's operation is parameterized to control how often and when to attempt to restart the operation.</p>

<p>This restart plugin will restart an FTP operation if a noticeable fault has occurred---a connection timing out, a failure by the server to process a command, a protocol error, an authentication error.</p>

<p>This plugin has three user-configurable parameters; these are the maximum number of retries to attempt, the interval to wait between retries, and the deadline after which no further retries will be attempted. These are set by initializing a restart plugin instance with the function <b>globus_ftp_client_restart_plugin_init()</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_FTP_CLIENT_RESTART_PLUGIN_MODULE (&amp;globus_i_ftp_client_restart_plugin_module)</h3>
<p>Module descriptor</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_restart_plugin_destroy (<b>globus_ftp_client_plugin_t</b> * plugin)</h3>
<p>Destroy an instance of the GridFTP restart plugin</p>

<p>This function will free all restart plugin-specific instance data from this plugin, and will make the plugin unusable for further ftp handle creation.</p>

<p>Existing FTP client handles and handle attributes will not be affected by destroying a plugin associated with them, as a local copy of the plugin is made upon handle initialization.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> A pointer to a GridFTP restart plugin, previously initialized by calling <b>globus_ftp_client_restart_plugin_init()</b></p>
<p><b>Returns</b></p>
<p>This function returns an error if</p><ul> <li>plugin is null</li> <li>plugin is not a restart plugin</li>
</ul> <p><b>See also</b></p>
<p><b>globus_ftp_client_restart_plugin_init()</b>, <b>globus_ftp_client_handleattr_add_plugin()</b>, globus_ftp_client_handleattr_remove_plugin(), <b>globus_ftp_client_handle_init()</b></p> <h3>globus_result_t globus_ftp_client_restart_plugin_init (<b>globus_ftp_client_plugin_t</b> * plugin, int max_retries, globus_reltime_t * interval, globus_abstime_t * deadline)</h3>
<p>Initialize an instance of the GridFTP restart plugin</p>

<p>This function will initialize the plugin-specific instance data for this plugin, and will make the plugin usable for ftp client handle attribute and handle creation.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> A pointer to an uninitialized plugin. The plugin will be configured as a restart plugin.
<br/>
<i>max_retries</i> The maximum number of times to retry the operation before giving up on the transfer. If this value is less than or equal to 0, then the restart plugin will keep trying to restart the operation until it completes or the deadline is reached with an unsuccessful operation.
<br/>
<i>interval</i> The interval to wait after a failures before retrying the transfer. If the interval is 0 seconds or GLOBUS_NULL, then an exponential backoff will be used.
<br/>
<i>deadline</i> An absolute timeout. If the deadline is GLOBUS_NULL then the retry will never timeout.</p>
<p><b>Returns</b></p>
<p>This function returns an error if</p><dl> 
<dt>•</dt> 
<dd>plugin is null</dd>
</dl> <p><b>See also</b></p>
<p><b>globus_ftp_client_restart_plugin_destroy()</b>, <b>globus_ftp_client_handleattr_add_plugin()</b>, globus_ftp_client_handleattr_remove_plugin(), <b>globus_ftp_client_handle_init()</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
