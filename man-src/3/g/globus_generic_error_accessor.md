---

title: "globus_generic_error_accessor(3)"
name: "globus_generic_error_accessor"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_generic_error_accessor/"
description: "globus_generic_error_accessor – Error Data Accessors and Modifiers"
---

<p>globus_generic_error_accessor – Error Data Accessors and Modifiers</p>
<p> <br/> - Error Data Accessors and Modifiers.</p>
 <h2>SYNOPSIS</h2>
<h3>Get Source</h3><pre><code>globus_module_descriptor_t * globus_error_get_source (globus_object_t *error)</code></pre><h3>Set Source</h3><pre><code>void globus_error_set_source (globus_object_t *error, globus_module_descriptor_t *source_module)</code></pre><h3>Get Cause</h3><pre><code>globus_object_t * globus_error_get_cause (globus_object_t *error)</code></pre><h3>Set Cause</h3><pre><code>void globus_error_set_cause (globus_object_t *error, globus_object_t *causal_error)</code></pre><h3>Get Type</h3><pre><code>int globus_error_get_type (globus_object_t *error)</code></pre><h3>Set Type</h3><pre><code>void globus_error_set_type (globus_object_t *error, const int type)</code></pre><h3>Get Short Description</h3><pre><code>char * globus_error_get_short_desc (globus_object_t *error)</code></pre><h3>Set Short Description</h3><pre><code>void globus_error_set_short_desc (globus_object_t *error, const char *short_desc_format,...)</code></pre><h3>Get Long Description</h3><pre><code>char * globus_error_get_long_desc (globus_object_t *error)</code></pre><h3>Set Long Description</h3><pre><code>void globus_error_set_long_desc (globus_object_t *error, const char *long_desc_format,...)</code></pre><h2>Detailed Description</h2>
<p>Error Data Accessors and Modifiers.</p>
<p>Get and set data in a Globus Generic Error object.</p>

<p>This section defines operations for accessing and modifying data in a Globus Generic Error object.</p> <h2>Function Documentation</h2> <h3>globus_object_t * globus_error_get_cause (globus_object_t * error)</h3>
<p>Retrieve the underlying error from a error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error from which to retrieve the causative error.</p>
<p><b>Returns</b></p>
<p>The underlying error object if it exists, NULL if it doesn't.</p> <h3>char * globus_error_get_long_desc (globus_object_t * error)</h3>
<p>Retrieve the long error description from a generic globus error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error from which to retrieve the description</p>
<p><b>Returns</b></p>
<p>The long error description of the object</p> <h3>char * globus_error_get_short_desc (globus_object_t * error)</h3>
<p>Retrieve the short error description from a generic globus error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error from which to retrieve the description</p>
<p><b>Returns</b></p>
<p>The short error description of the object</p> <h3>globus_module_descriptor_t * globus_error_get_source (globus_object_t * error)</h3>
<p>Retrieve the originating module descriptor from a error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error from which to retrieve the module descriptor</p>
<p><b>Returns</b></p>
<p>The originating module descriptor.</p> <h3>int globus_error_get_type (globus_object_t * error)</h3>
<p>Retrieve the error type from a generic globus error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error from which to retrieve the error type</p>
<p><b>Returns</b></p>
<p>The error type of the object</p> <h3>void globus_error_set_cause (globus_object_t * error, globus_object_t * causal_error)</h3>
<p>Set the causative error in a error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to set the causative error.
<br/>
<i>causal_error</i> The causative error.</p> <h3>void globus_error_set_long_desc (globus_object_t * error, const char * long_desc_format, ...)</h3>
<p>Set the long error description in a generic globus error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to set the description
<br/>
<i>long_desc_format</i> Longer format string giving a more detailed explanation of the error.</p> <h3>void globus_error_set_short_desc (globus_object_t * error, const char * short_desc_format, ...)</h3>
<p>Set the short error description in a generic globus error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to set the description
<br/>
<i>short_desc_format</i> Short format string giving a succinct description of the error. To be passed on to the user.
<br/>
<i>...</i> Arguments for the format string.</p> <h3>void globus_error_set_source (globus_object_t * error, globus_module_descriptor_t * source_module)</h3>
<p>Set the originating module descriptor in a error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to set the causative error
<br/>
<i>source_module</i> The originating module descriptor</p> <h3>void globus_error_set_type (globus_object_t * error, const int type)</h3>
<p>Set the error type in a generic globus error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to set the error type
<br/>
<i>type</i> The error type</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
