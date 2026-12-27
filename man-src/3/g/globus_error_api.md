---

title: "globus_error_api(3)"
name: "globus_error_api"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_error_api/"
description: "globus_error_api – Globus Error API"
---

<p>globus_error_api – Globus Error API</p>
<p> <br/> - Globus Error API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Globus Errno Error API Globus Errno Error API. Globus Generic Error API Globus Generic Error API.</p><h2>Detailed Description</h2>
<p>Globus Error API.</p>
<p>Intended use:</p>

<p>If a function needs to return an error it should do the following:</p>

<ul> <li>External errors, such as error returns from system calls and GSSAPI errors, should be wrapped using the appropriate error type.</li> <li>The wrapped external error should then be passed as the cause of a globus error.</li> <li>External error types are expected to provide a utility function to combine the above two steps.</li> <li>The globus error should then be returned from the function.</li>
</ul>
<p>Notes on how to generate globus errors:</p>

<ul> <li>Module specific error types should be greater or equal to 1024 (to leave some space for global error types).</li> <li>You may wish to generate a mapping from error types to format strings for use in short descriptions.</li> <li>You may also wish to generate a common prefix for all of the above fromat strings. The suggested prefix is &quot;Function: %s Line: %s &quot;.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
