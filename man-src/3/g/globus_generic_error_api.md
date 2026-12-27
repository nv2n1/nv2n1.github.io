---

title: "globus_generic_error_api(3)"
name: "globus_generic_error_api"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_generic_error_api/"
description: "globus_generic_error_api – Globus Generic Error API"
---

<p>globus_generic_error_api – Globus Generic Error API</p>
<p> <br/> - Globus Generic Error API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Error Construction Error Construction. Error Data Accessors and Modifiers Error Data Accessors and Modifiers. Error Handling Helpers Error Handling Helpers.</p><h2>Detailed Description</h2>
<p>Globus Generic Error API.</p>

<p>These globus_error functions are motivated by the desire to provide a easier way of generating new error types, while at the same time preserving all features (e.g. memory management, chaining) of the current error handling framework. It does this by defining a generic error type for globus which in turn contains a integer in it's instance data which is used for carrying the actual error type information.</p>

<p>Any program that uses Globus Generic Error functions must include &quot;globus_common.h&quot;.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
