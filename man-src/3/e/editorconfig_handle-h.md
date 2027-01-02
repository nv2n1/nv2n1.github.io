---
title: "editorconfig_handle.h(3)"
name: "editorconfig_handle-h"
section: "3"
letter: "e"
url: "/docs/linux/man/3-editorconfig_handle-h/"
description: "editorconfig_handle.h – Header file of EditorConfig handle."
---

<p>editorconfig_handle.h – Header file of EditorConfig handle.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef void * editorconfig_handle
The editorconfig handle object type.</code></pre><h3>Functions</h3><p>editorconfig_handle editorconfig_handle_init (void) Create and initialize a default editorconfig_handle object. int editorconfig_handle_destroy (editorconfig_handle h) Destroy an editorconfig_handle object. const char * editorconfig_handle_get_err_file (editorconfig_handle h) Get the err_file field of an editorconfig_handle object. void editorconfig_handle_get_version (const editorconfig_handle h, int *major, int *minor, int *patch) Get the version fields of an editorconfig_handle object. void editorconfig_handle_set_version (const editorconfig_handle h, int major, int minor, int patch) Set the version fields of an editorconfig_handle object. void editorconfig_handle_set_conf_file_name (editorconfig_handle h, const char *conf_file_name) Set the conf_file_name field of an editorconfig_handle object. const char * editorconfig_handle_get_conf_file_name (const editorconfig_handle h) Get the conf_file_name field of an editorconfig_handle object. void editorconfig_handle_get_name_value (const editorconfig_handle h, int n, const char **name, const char **value) Get the nth name and value fields of an editorconfig_handle object. int editorconfig_handle_get_name_value_count (const editorconfig_handle h) Get the count of name and value fields of an editorconfig_handle object.</p><h2>Detailed Description</h2>
<p>Header file of EditorConfig handle.</p>

<p><b>Author</b></p>
<p>EditorConfig Team</p> <h2>Function Documentation</h2> <h3>int editorconfig_handle_destroy (<b>editorconfig_handle</b> h)</h3>
<p>Destroy an <b>editorconfig_handle</b> object.</p>
<p><b>Parameters</b></p>
<p><i>h</i> The <b>editorconfig_handle</b> object needs to be destroyed.</p>
<p><b>Return values</b></p>
<p><i>zero</i> The <b>editorconfig_handle</b> object is destroyed successfully.
<br/>
<i>non-zero</i> Failed to destroy the <b>editorconfig_handle</b> object.</p> <h3>const char * editorconfig_handle_get_conf_file_name (const <b>editorconfig_handle</b> h)</h3>
<p>Get the conf_file_name field of an <b>editorconfig_handle</b> object.</p>
<p><b>Parameters</b></p>
<p><i>h</i> The <b>editorconfig_handle</b> object whose conf_file_name field needs to be obtained.</p>
<p><b>Returns</b></p>
<p>The value of the conf_file_name field of the <b>editorconfig_handle</b> object.</p> <h3>const char * editorconfig_handle_get_err_file (<b>editorconfig_handle</b> h)</h3>
<p>Get the err_file field of an <b>editorconfig_handle</b> object.</p>
<p><b>Parameters</b></p>
<p><i>h</i> The <b>editorconfig_handle</b> object whose err_file needs to be obtained.</p>
<p><b>Return values</b></p>
<p><i>NULL</i> No error file exists.
<br/>
<i>non-NULL</i> The pointer to the path of the file caused the parsing error is returned.</p> <h3>void editorconfig_handle_get_name_value (const <b>editorconfig_handle</b> h, int n, const char ** name, const char ** value)</h3>
<p>Get the nth name and value fields of an <b>editorconfig_handle</b> object.</p>
<p><b>Parameters</b></p>
<p><i>h</i> The <b>editorconfig_handle</b> object whose name and value fields need to be obtained.
<br/>
<i>n</i> The zero-based index of the name and value fields to be obtained.
<br/>
<i>name</i> If not null, *name will be set to point to the obtained name.
<br/>
<i>value</i> If not null, *value will be set to point to the obtained value.</p>
<p><b>Returns</b></p>
<p>None.</p> <h3>int editorconfig_handle_get_name_value_count (const <b>editorconfig_handle</b> h)</h3>
<p>Get the count of name and value fields of an <b>editorconfig_handle</b> object.</p>
<p><b>Parameters</b></p>
<p><i>h</i> The <b>editorconfig_handle</b> object whose count of name and value fields need to be obtained.</p>
<p><b>Returns</b></p>
<p>the count of name and value fields of the <b>editorconfig_handle</b> object.</p> <h3>void editorconfig_handle_get_version (const <b>editorconfig_handle</b> h, int * major, int * minor, int * patch)</h3>
<p>Get the version fields of an <b>editorconfig_handle</b> object.</p>
<p><b>Parameters</b></p>
<p><i>h</i> The <b>editorconfig_handle</b> object whose version field need to be obtained.
<br/>
<i>major</i> If not null, the integer pointed by major will be filled with the major version field of the <b>editorconfig_handle</b> object.
<br/>
<i>minor</i> If not null, the integer pointed by minor will be filled with the minor version field of the <b>editorconfig_handle</b> object.
<br/>
<i>patch</i> If not null, the integer pointed by patch will be filled with the patch version field of the <b>editorconfig_handle</b> object.</p>
<p><b>Returns</b></p>
<p>None.</p> <h3><b>editorconfig_handle</b> editorconfig_handle_init (void )</h3>
<p>Create and initialize a default <b>editorconfig_handle</b> object.</p>
<p><b>Return values</b></p>
<p><i>NULL</i> Failed to create the <b>editorconfig_handle</b> object.
<br/>
<i>non-NULL</i> The created <b>editorconfig_handle</b> object is returned.</p> <h3>void editorconfig_handle_set_conf_file_name (<b>editorconfig_handle</b> h, const char * conf_file_name)</h3>
<p>Set the conf_file_name field of an <b>editorconfig_handle</b> object.</p>
<p><b>Parameters</b></p>
<p><i>h</i> The <b>editorconfig_handle</b> object whose conf_file_name field needs to be set.
<br/>
<i>conf_file_name</i> The new value of the conf_file_name field of the <b>editorconfig_handle</b> object.</p>
<p><b>Returns</b></p>
<p>None.</p> <h3>void editorconfig_handle_set_version (const <b>editorconfig_handle</b> h, int major, int minor, int patch)</h3>
<p>Set the version fields of an <b>editorconfig_handle</b> object.</p>
<p><b>Parameters</b></p>
<p><i>h</i> The <b>editorconfig_handle</b> object whose version fields need to be set.
<br/>
<i>major</i> If not less than 0, the major version field will be set to major. If this parameter is less than 0, the major version field of the <b>editorconfig_handle</b> object will remain unchanged.
<br/>
<i>minor</i> If not less than 0, the minor version field will be set to minor. If this parameter is less than 0, the minor version field of the <b>editorconfig_handle</b> object will remain unchanged.
<br/>
<i>patch</i> If not less than 0, the patch version field will be set to patch. If this parameter is less than 0, the patch version field of the <b>editorconfig_handle</b> object will remain unchanged.</p>
<p><b>Returns</b></p>
<p>None.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for EditorConfig from the source code.</p>
