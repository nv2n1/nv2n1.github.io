---

title: "globus_error_errno_get_errno(3)"
name: "globus_error_errno_get_errno"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_error_errno_get_errno/"
description: "globus_errno_error_accessor – Error Data Accessors and Modifiers"
---

<p>globus_errno_error_accessor – Error Data Accessors and Modifiers</p>
<p> <br/> - Error Data Accessors and Modifiers.</p>
 <h2>SYNOPSIS</h2>
<h3>Get Errno</h3><pre><code>int globus_error_errno_get_errno (globus_object_t *error)</code></pre><h3>Set Errno</h3><pre><code>void globus_error_errno_set_errno (globus_object_t *error, const int system_errno)</code></pre><h2>Detailed Description</h2>
<p>Error Data Accessors and Modifiers.</p>
<p>Get and set data in a Globus Errno Error object.</p>

<p>This section defines operations for accessing and modifying data in a Globus Errno Error object.</p> <h2>Function Documentation</h2> <h3>int globus_error_errno_get_errno (globus_object_t * error)</h3>
<p>Retrieve the system errno from a errno error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error from which to retrieve the errno</p>
<p><b>Returns</b></p>
<p>The errno stored in the object</p> <h3>void globus_error_errno_set_errno (globus_object_t * error, const int system_errno)</h3>
<p>Set the errno in a errno error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to set the errno
<br/>
<i>system_errno</i> The system errno</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
