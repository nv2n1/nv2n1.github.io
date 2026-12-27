---

title: "globus_error_construct_string(3)"
name: "globus_error_construct_string"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_error_construct_string/"
description: "globus_error_string.h – Error Object Containing a String."
---

<p>globus_error_string.h – Error Object Containing a String.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_common_include.h'
#include 'globus_error.h'</code></pre><h3>Functions</h3><pre><code>globus_object_t * globus_error_construct_string (globus_module_descriptor_t *base_source, globus_object_t *base_cause, const char *fmt,...)</code></pre><h2>Detailed Description</h2>
<p>Error Object Containing a String.</p>

 <h2>Function Documentation</h2> <h3>globus_object_t * globus_error_construct_string (globus_module_descriptor_t * base_source, globus_object_t * base_cause, const char * fmt, ...) [extern]</h3>
<p>Allocate and initialize an error of type GLOBUS_ERROR_TYPE_STRING</p>

<p><b>Parameters</b></p>
<p><i>base_source</i>
<br/>
<i>base_cause</i>
<br/>
<i>fmt</i>
<br/>
<i>...</i></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
