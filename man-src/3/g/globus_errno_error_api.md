---

title: "globus_errno_error_api(3)"
name: "globus_errno_error_api"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_errno_error_api/"
description: "globus_errno_error_api – Globus Errno Error API"
---

<p>globus_errno_error_api – Globus Errno Error API</p>
<p> <br/> - Globus Errno Error API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Error Construction Error Construction. Error Data Accessors and Modifiers Error Data Accessors and Modifiers. Error Handling Helpers Error Handling Helpers.</p><h2>Detailed Description</h2>
<p>Globus Errno Error API.</p>
<p>These globus_error functions are motivated by the desire to provide a easier way of generating new error types, while at the same time preserving all features (e.g. memory management, chaining) of the current error handling framework. The functions in this API are auxiliary to the function in the Globus Generic Error API in the sense that they provide a wrapper for representing system errors in terms of a globus_error_t.</p>

<p>Any program that uses Globus Errno Error functions must include &quot;globus_common.h&quot;.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
