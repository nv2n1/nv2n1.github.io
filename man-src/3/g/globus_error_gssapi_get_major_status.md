---

title: "globus_error_gssapi_get_major_status(3)"
name: "globus_error_gssapi_get_major_status"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_error_gssapi_get_major_status/"
description: "globus_gssapi_error_accessor – Error Data Accessors and Modifiers"
---

<p>globus_gssapi_error_accessor – Error Data Accessors and Modifiers</p>
<p> <br/> - Error Data Accessors and Modifiers.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>OM_uint32 globus_error_gssapi_get_major_status (globus_object_t *error) Get Major Status. void globus_error_gssapi_set_major_status (globus_object_t *error, const OM_uint32 major_status) Set Major Status. OM_uint32 globus_error_gssapi_get_minor_status (globus_object_t *error) Get Minor Status.</p><h2>Detailed Description</h2>
<p>Error Data Accessors and Modifiers.</p>
<p>Get and set data in a Globus GSSAPI Error object.</p>

<p>This section defines operations for accessing and modifying data in a Globus GSSAPI Error object.</p> <h2>Function Documentation</h2> <h3>OM_uint32 globus_error_gssapi_get_major_status (globus_object_t * error)</h3>
<p>Get Major Status. Retrieve the major status from a GSSAPI error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error from which to retrieve the major status</p>
<p><b>Returns</b></p>
<p>The major status stored in the object</p> <h3>OM_uint32 globus_error_gssapi_get_minor_status (globus_object_t * error)</h3>
<p>Get Minor Status. Retrieve the minor status from a gssapi error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error from which to retrieve the minor status</p>
<p><b>Returns</b></p>
<p>The minor status stored in the object</p> <h3>void globus_error_gssapi_set_major_status (globus_object_t * error, const OM_uint32 major_status)</h3>
<p>Set Major Status. Set the major status in a GSSAPI error object.</p>

<p><b>Parameters</b></p>
<p><i>error</i> The error object for which to set the major status
<br/>
<i>major_status</i> The major status</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gssapi_error from the source code.</p>
