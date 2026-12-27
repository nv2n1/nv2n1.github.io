---

title: "globus_generic_error_utility(3)"
name: "globus_generic_error_utility"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_generic_error_utility/"
description: "globus_generic_error_utility – Error Handling Helpers"
---

<p>globus_generic_error_utility – Error Handling Helpers</p>
<p> <br/> - Error Handling Helpers.</p>
 <h2>SYNOPSIS</h2>
<h3>Error Match</h3><pre><code>globus_bool_t globus_error_match (globus_object_t *error, globus_module_descriptor_t *module, int type)</code></pre><h3>Print Error Chain</h3><pre><code>char * globus_error_print_chain (globus_object_t *error)</code></pre><h3>Print User Friendly Error Message</h3><pre><code>char * globus_error_print_friendly (globus_object_t *error)</code></pre><h2>Detailed Description</h2>
<p>Error Handling Helpers.</p>
<p>Helper functions for dealing with Globus Generic Error objects.</p>

<p>This section defines utility functions for dealing with Globus Generic Error objects.</p> <h2>Function Documentation</h2> <h3><b>globus_bool_t</b> globus_error_match (globus_object_t * error, globus_module_descriptor_t * module, int type)</h3>
<p>Check whether the error originated from a specific module and is of a specific type.</p>

<p>This function checks whether the error or any of it's causative errors originated from a specific module and is of a specific type. If the module descriptor is left unspecified this function will check for any error of the specified type and vice versa.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to perform the check
<br/>
<i>module</i> The module descriptor to check for
<br/>
<i>type</i> The type to check for</p>
<p><b>Returns</b></p>
<p>GLOBUS_TRUE - the error matched the module and type GLOBUS_FALSE - the error failed to match the module and type</p> <h3>char * globus_error_print_chain (globus_object_t * error)</h3>
<p>Return a string containing all printable errors found in a error object and it's causative error chain.</p>

<p>If the GLOBUS_ERROR_VERBOSE env is set, file, line and function info will also be printed (where available). Otherwise, only the module name will be printed.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error to print</p>
<p><b>Returns</b></p>
<p>A string containing all printable errors. This string needs to be freed by the user of this function.</p> <h3>char * globus_error_print_friendly (globus_object_t * error)</h3>
<p>Return a string containing error messages from the top 1 and bottom 3 objects, and, if found, show a friendly error message. The error chain will be searched from top to bottom until a friendly handler is found and a friendly message is created.</p>

<p>If the GLOBUS_ERROR_VERBOSE env is set, then the result from <b>globus_error_print_chain()</b> will be used.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error to print</p>
<p><b>Returns</b></p>
<p>A string containing a friendly error message. This string needs to be freed by the user of this function.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
