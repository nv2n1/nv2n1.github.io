---

title: "globus_callout_handle_destroy(3)"
name: "globus_callout_handle_destroy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_callout_handle_destroy/"
description: "globus_callout_handle – Callout Handle Operations"
---

<p>globus_callout_handle – Callout Handle Operations</p>
<p> <br/> - Manage a Globus Callout Handle structure.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct globus_i_callout_handle_s * globus_callout_handle_t</code></pre><h3>Functions</h3><pre><code>globus_result_t globus_callout_handle_init (globus_callout_handle_t *handle)
globus_result_t globus_callout_handle_destroy (globus_callout_handle_t handle)</code></pre><h2>Detailed Description</h2>
<p>Manage a Globus Callout Handle structure.</p>
<p>This section defines operations for initializing and destroying Globus Callout Handle structure.</p> <h2>Typedef Documentation</h2> <h3>typedef struct globus_i_callout_handle_s* <b>globus_callout_handle_t</b></h3>
<p>Callout handle type definition</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_callout_handle_destroy (<b>globus_callout_handle_t</b> handle)</h3>
<p>Destroy a Globus Callout Handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle that is to be destroyed</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>globus_result_t globus_callout_handle_init (<b>globus_callout_handle_t</b> * handle)</h3>
<p>Initialize a Globus Callout Handle</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Pointer to the handle that is to be initialized</p>
<p><b>Returns</b></p>
<p>This function returns GLOBUS_SUCCESS or a globus_result_t referring to an error object of one of the following types</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_CALLOUT_ERROR_WITH_HASHTABLE</i> Hashtable initialization failed</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_callout from the source code.</p>
