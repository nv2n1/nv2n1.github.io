---

title: "globus_callout_read_config(3)"
name: "globus_callout_read_config"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_callout_read_config/"
description: "globus_callout_config – Callout Configuration"
---

<p>globus_callout_config – Callout Configuration</p>
<p> <br/> - Register callouts.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>globus_result_t globus_callout_read_config (globus_callout_handle_t handle, char *filename)
globus_result_t globus_callout_register (globus_callout_handle_t handle, char *type, char *library, char *symbol)</code></pre><h2>Detailed Description</h2>
<p>Register callouts.</p>
<p>This section defines operations for registering callouts. Callouts may be registered either through a configuration file or through calls to globus_callout_register.</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_callout_read_config (<b>globus_callout_handle_t</b> handle, char * filename)</h3>
<p>Read callout configuration from file.</p>

<p>This function read a configuration file with the following format:</p>
<ul> <li>Anything after a <i>#</i> is assumed to be a comment</li> <li>Blanks lines are ignored</li> <li>Lines specifying callouts have the format</li>
</ul>

<pre>       abstract type           library         symbol
</pre>
<dl> 
<dt>•</dt> 
<dd>where <i>abstract type</i> denotes the type of callout, e.g. globus_gram_jobmanager_authz, <i>library</i> denotes the library the callout can be found in and <i>symbol</i> denotes the function name of the callout. The library argument can be specified in two forms, libfoo or libfoo_<i>flavor</i>. When using the former version the current flavor will automatically be added to the library name if needed.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>handle</i> The handle that is to be configured
<br/>
<i>filename</i> The file to read configuration from</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS or a globus_result_t referring to an error object of one of the following types</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_CALLOUT_ERROR_OPENING_CONF_FILE</i> Error opening filename
<br/>
<i>GLOBUS_CALLOUT_ERROR_PARSING_CONF_FILE</i> Error parsing file
<br/>
<i>GLOBUS_CALLOUT_ERROR_OUT_OF_MEMORY</i> Out of memory</p> <h3>globus_result_t globus_callout_register (<b>globus_callout_handle_t</b> handle, char * type, char * library, char * symbol)</h3>
<p>Register callout configuration</p>

<p>This function registers a callout type in the given handle.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle that is to be configured
<br/>
<i>type</i> The abstract type of the callout
<br/>
<i>library</i> The location of the library containing the callout
<br/>
<i>symbol</i> The symbol (ie function name) for the callout</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS or a globus_result_t referring to an error object of one of the following types</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_CALLOUT_ERROR_OUT_OF_MEMORY</i> Out of memory</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_callout from the source code.</p>
