---

title: "globus_ftp_client_debug_plugin_destroy(3)"
name: "globus_ftp_client_debug_plugin_destroy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_debug_plugin_destroy/"
description: "globus_ftp_client_debug_plugin – Debugging Plugin"
---

<p>globus_ftp_client_debug_plugin – Debugging Plugin</p>
<p> <br/> - Debugging Plugin.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_FTP_CLIENT_DEBUG_PLUGIN_MODULE (&amp;globus_i_ftp_client_debug_plugin_module)</code></pre><h3>Functions</h3><pre><code>globus_result_t globus_ftp_client_debug_plugin_init (globus_ftp_client_plugin_t *plugin, FILE *stream, const char *text)
globus_result_t globus_ftp_client_debug_plugin_destroy (globus_ftp_client_plugin_t *plugin)</code></pre><h2>Detailed Description</h2>
<p>Debugging Plugin.</p>
<p>The FTP Debugging plugin provides a way for the user to trace FTP protocol messages which occur while the GridFTP client library processes an FTP operation. This may be useful for debugging FTP configuration problems.</p>

<p>When this plugin is used for a GridFTP Client operation, information will be printed to the file stream associated with the plugin when a user begins an operation, for all data buffers which pass through while handling a data transfer, and for all protocol messages which are sent and received.</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_FTP_CLIENT_DEBUG_PLUGIN_MODULE (&amp;globus_i_ftp_client_debug_plugin_module)</h3>
<p>Module descriptor</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_debug_plugin_destroy (<b>globus_ftp_client_plugin_t</b> * plugin)</h3>
<p>Destroy an instance of the GridFTP debugging plugin</p>

<p>This function will free all debugging plugin-specific instance data from this plugin, and will make the plugin unusable for further ftp handle creation.</p>

<p>Existing FTP client handles and handle attributes will not be affected by destroying a plugin associated with them, as a local copy of the plugin is made upon handle initialization.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> A pointer to a GridFTP debugging plugin, previously initialized by calling <b>globus_ftp_client_debug_plugin_init()</b></p>
<p><b>Returns</b></p>
<p>This function returns an error if</p><ul> <li>plugin is null</li> <li>plugin is not a debugging plugin</li>
</ul> <p><b>See also</b></p>
<p><b>globus_ftp_client_debug_plugin_init()</b>, <b>globus_ftp_client_handleattr_add_plugin()</b>, globus_ftp_client_handleattr_remove_plugin(), <b>globus_ftp_client_handle_init()</b></p> <h3>globus_result_t globus_ftp_client_debug_plugin_init (<b>globus_ftp_client_plugin_t</b> * plugin, FILE * stream, const char * text)</h3>
<p>Initialize an instance of the GridFTP debugging plugin</p>

<p>This function will initialize the debugging plugin-specific instance data for this plugin, and will make the plugin usable for ftp client handle attribute and handle creation.</p>

<p><b>Parameters</b></p>
<p><i>plugin</i> A pointer to an uninitialized plugin. The plugin will be configured as a debugging plugin, with the default of sending debugging messages to stderr.
<br/>
<i>stream</i>
<br/>
<i>text</i></p>
<p><b>Returns</b></p>
<p>This function returns an error if</p><dl> 
<dt>•</dt> 
<dd>plugin is null</dd>
</dl> <p><b>See also</b></p>
<p><b>globus_ftp_client_debug_plugin_destroy()</b>, <b>globus_ftp_client_handleattr_add_plugin()</b>, globus_ftp_client_handleattr_remove_plugin(), <b>globus_ftp_client_handle_init()</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
