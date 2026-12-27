---

title: "globus_error_match_openssl_error(3)"
name: "globus_error_match_openssl_error"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_error_match_openssl_error/"
description: "globus_openssl_error_utility – Error Object Helper Functions"
---

<p>globus_openssl_error_utility – Error Object Helper Functions</p>
<p> <br/> - Error Object Helper Functions.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>globus_bool_t globus_error_match_openssl_error (globus_object_t *error, unsigned long library, unsigned long function, unsigned long reason)
globus_object_t * globus_error_wrap_openssl_error (globus_module_descriptor_t *base_source, int error_type, const char *source_file, const char *source_func, int source_line, const char *format,...)</code></pre><h2>Detailed Description</h2>
<p>Error Object Helper Functions.</p>
<p>The functions in the <b>Error Object Helper Functions </b> section deal with Globus error objects constructed with OpenSSL error data. These functions manipulate the generic globus_object_t representation of an OpenSSL error.</p> <h2>Function Documentation</h2> <h3>globus_bool_t globus_error_match_openssl_error (globus_object_t * error, unsigned long library, unsigned long function, unsigned long reason)</h3>
<p>Check whether the error originated from a specific library, from a specific function and is of a specific type.</p>

<p>This function checks whether the error or any of it's causative errors originated from a specific library, specific function and is of a specific type.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to perform the check
<br/>
<i>library</i> The library to check for
<br/>
<i>function</i> The function to check for
<br/>
<i>reason</i> The type to check for</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_TRUE</i> Error matched
<br/>
<i>GLOBUS_FALSE</i> Error failed to match</p> <h3>globus_object_t * globus_error_wrap_openssl_error (globus_module_descriptor_t * base_source, int error_type, const char * source_file, const char * source_func, int source_line, const char * format, ...)</h3>
<p>Wrap the OpenSSL error and create a wrapped globus error object from the error.</p>

<p>This function gets all the OpenSSL errors from the error list, and chains them using the globus error string object. The resulting globus error object is a wrapper to the OpenSSL error at the end of the chain.</p>

<p><b>Parameters</b></p>
<p><i>base_source</i> The module that the error was generated from
<br/>
<i>error_type</i> The type of error encapsulating the OpenSSL error
<br/>
<i>source_file</i> Name of file. Use <b>FILE</b>
<br/>
<i>source_func</i> Name of function. Use _globus_func_name and declare your func with GlobusFuncName(&lt;name&gt;)
<br/>
<i>source_line</i> Line number. Use <b>LINE</b>
<br/>
<i>format</i> format string for the description of the error entry point where the OpenSSL error occurred, should be followed by parameters to fill the format string (like in printf).</p>
<p><b>Returns</b></p>
<p>The globus error object. A globus_result_t object can be created using the globus_error_put function</p>
<p><b>See also</b></p>
<p>globus_error_put()</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_openssl_error from the source code.</p>
