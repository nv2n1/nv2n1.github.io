---

title: "globus_error_multiple_remove_chain(3)"
name: "globus_error_multiple_remove_chain"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_error_multiple_remove_chain/"
description: "globus_error_generic.h – Globus Error API."
---

<p>globus_error_generic.h – Globus Error API.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_object.h'
#include 'globus_module.h'
#include &lt;stdarg.h&gt;</code></pre><h3>Macros</h3><pre><code>#define GLOBUS_ERROR_TYPE_GLOBUS</code></pre><h3>Typedefs</h3><pre><code>typedef char *(* globus_error_print_friendly_t) (globus_object_t *error, const globus_object_type_t *type)</code></pre><h3>Functions</h3><pre><code>globus_module_descriptor_t * globus_error_get_source (globus_object_t *error)
void globus_error_set_source (globus_object_t *error, globus_module_descriptor_t *source_module)
globus_object_t * globus_error_get_cause (globus_object_t *error)
void globus_error_set_cause (globus_object_t *error, globus_object_t *causal_error)
int globus_error_get_type (globus_object_t *error)
void globus_error_set_type (globus_object_t *error, const int type)
char * globus_error_get_short_desc (globus_object_t *error)
void globus_error_set_short_desc (globus_object_t *error, const char *short_desc_format,...)
char * globus_error_get_long_desc (globus_object_t *error)
void globus_error_set_long_desc (globus_object_t *error, const char *long_desc_format,...)
globus_bool_t globus_error_match (globus_object_t *error, globus_module_descriptor_t *module, int type)
char * globus_error_print_chain (globus_object_t *error)
char * globus_error_print_friendly (globus_object_t *error)
globus_object_t * globus_error_construct_multiple (globus_module_descriptor_t *base_source, int type, const char *fmt,...)
void globus_error_mutliple_add_chain (globus_object_t *multiple_error, globus_object_t *chain, const char *fmt,...)
globus_object_t * globus_error_multiple_remove_chain (globus_object_t *multiple_error)</code></pre><h2>Detailed Description</h2>
<p>Globus Error API.</p>

 <h2>Typedef Documentation</h2> <h3>typedef char *(* globus_error_print_friendly_t) (globus_object_t *error, const globus_object_type_t *type)</h3>
<p>If registered with a module's descriptor, this handler will be called on behalf of <b>globus_error_print_friendly()</b></p>

<p><b>Parameters</b></p>
<p><i>error</i> The error chain that originated from this module. The top error object in the chain will be one created by this module and have a type of 'type'; The remaining objects are the same as the cause chain used at creation time. The user can use globus_error_get_type(error) to get the error code (for GLOBUS_ERROR_TYPE_GLOBUS objects)
<br/>
<i>type</i> The error object type for the top object in the error chain (e.g. GLOBUS_ERROR_TYPE_GLOBUS, GLOBUS_ERROR_TYPE_ERRNO)</p>
<p><b>Returns</b></p>
<p>The function should return a newly allocated string with a friendly error message explaining the error in more detail. This string should be considered the only message a user will see. If the module has nothing nice to say, it should return NULL so the next module in the error chain can be tried.</p>
<p>If you think a friendly error from causes beneath you should be included, you may use globus_error_print_friendly(globus_error_get_cause(error)) within this handler to append to your message.</p> <h2>Function Documentation</h2> <h3>globus_object_t * globus_error_construct_multiple (globus_module_descriptor_t * base_source, int type, const char * fmt, ...)</h3>
<p>Multiple error type stuff Construct a container object for multiple error chains. Useful when an application tries many things (and each fails) before finally giving up;</p>

<p>Use globus_error_mutliple_add_chain() to add error objects/chains to this object.</p>

<p><b>Parameters</b></p>
<p><i>base_source</i> Pointer to the originating module.
<br/>
<i>type</i> The error type. We may reserve part of this namespace for common errors. Errors not in this space are assumed to be local to the originating module. <b>globus_error_match()</b> will match against this type, but not of the contained chains.
<br/>
<i>fmt</i> a printf style format string describing the multiple errors</p>
<p><b>Returns</b></p>
<p>The resulting error object. It is the user's responsibility to eventually free this object using globus_object_free(). A <b>globus_result_t</b> may be obtained by calling globus_error_put() on this object.</p> <h3>globus_object_t * globus_error_multiple_remove_chain (globus_object_t * multiple_error)</h3>
<p>Remove an error chain from a multiple error object.</p>

<p><b>Parameters</b></p>
<p><i>multiple_error</i> The error from which to remove a chain. Must have been created with globus_error_construct_multiple()</p>
<p><b>Returns</b></p>
<p>The removed error chain, or NULL if none found.</p> <h3>void globus_error_mutliple_add_chain (globus_object_t * multiple_error, globus_object_t * chain, const char * fmt, ...)</h3>
<p>Add an error chain to a multiple error object.</p>

<p><b>Parameters</b></p>
<p><i>multiple_error</i> The error to add the chain to. Must have been created with globus_error_construct_multiple()
<br/>
<i>chain</i> The chain to add to this error. This error object assumes control over 'chain''s memory after this call.
<br/>
<i>fmt</i> a printf style format string describing this chain</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
