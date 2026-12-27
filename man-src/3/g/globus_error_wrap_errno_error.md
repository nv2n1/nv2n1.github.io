---

title: "globus_error_wrap_errno_error(3)"
name: "globus_error_wrap_errno_error"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_error_wrap_errno_error/"
description: "globus_errno_error_utility – Error Handling Helpers"
---

<p>globus_errno_error_utility – Error Handling Helpers</p>
<p> <br/> - Error Handling Helpers.</p>
 <h2>SYNOPSIS</h2>
<h3>Error Match</h3><p>globus_bool_t globus_error_errno_match (globus_object_t *error, globus_module_descriptor_t *module, int system_errno) int globus_error_errno_search (globus_object_t *error) Search for an errno value in an error chain.</p><h3>Wrap Errno Error</h3><pre><code>globus_object_t * globus_error_wrap_errno_error (globus_module_descriptor_t *base_source, int system_errno, int type, const char *source_file, const char *source_func, int source_line, const char *short_desc_format,...)</code></pre><h2>Detailed Description</h2>
<p>Error Handling Helpers.</p>
<p>Helper functions for dealing with Globus Errno Error objects.</p>

<p>This section defines utility functions for dealing with Globus Errno Error objects.</p> <h2>Function Documentation</h2> <h3><b>globus_bool_t</b> globus_error_errno_match (globus_object_t * error, globus_module_descriptor_t * module, int system_errno)</h3>
<p>Check whether the error originated from a specific module and matches a specific errno.</p>

<p>This function checks whether the error or any of it's causative errors originated from a specific module and contains a specific errno. If the module descriptor is left unspecified this function will check for any error of the specified errno and vice versa.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to perform the check
<br/>
<i>module</i> The module descriptor to check for
<br/>
<i>system_errno</i> The errno to check for</p>
<p><b>Returns</b></p>
<p>GLOBUS_TRUE - the error matched the module and errno GLOBUS_FALSE - the error failed to match the module and errno</p> <h3>int globus_error_errno_search (globus_object_t * error)</h3>
<p>Search for an errno value in an error chain. This function searches the error object and its causal errors for an error of type GLOBUS_ERROR_TYPE_ERRNO and returns the errno of that error. If the error and none of its causes are derived from that type, it returns 0.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to perform the check</p>
<p><b>Returns</b></p>
<p>This function returns 0 if no errorno is found, otherwise the error.</p> <h3>globus_object_t * globus_error_wrap_errno_error (globus_module_descriptor_t * base_source, int system_errno, int type, const char * source_file, const char * source_func, int source_line, const char * short_desc_format, ...)</h3>
<p>Allocate and initialize an error of type GLOBUS_ERROR_TYPE_GLOBUS which contains a causal error of type GLOBUS_ERROR_TYPE_ERRNO.</p>

<p><b>Parameters</b></p>
<p><i>base_source</i> Pointer to the originating module.
<br/>
<i>system_errno</i> The errno to use when generating the causal error.
<br/>
<i>type</i> The error type. We may reserve part of this namespace for common errors. Errors not in this space are assumed to be local to the originating module.
<br/>
<i>source_file</i> Name of file. Use <b>FILE</b>
<br/>
<i>source_func</i> Name of function. Use _globus_func_name and declare your func with GlobusFuncName(&lt;name&gt;)
<br/>
<i>source_line</i> Line number. Use <b>LINE</b>
<br/>
<i>short_desc_format</i> Short format string giving a succinct description of the error. To be passed on to the user.
<br/>
<i>...</i> Arguments for the format string.</p>
<p><b>Returns</b></p>
<p>The resulting error object. It is the user's responsibility to eventually free this object using globus_object_free(). A <b>globus_result_t</b> may be obtained by calling globus_error_put() on this object.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
