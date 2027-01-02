---
title: "editorconfig.h(3)"
name: "editorconfig-h"
section: "3"
letter: "e"
url: "/docs/linux/man/3-editorconfig-h/"
description: "editorconfig.h – Header file of EditorConfig."
---

<p>editorconfig.h – Header file of EditorConfig.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;editorconfig/editorconfig_handle.h&gt;</code></pre><h3>Macros</h3><pre><code>#define EDITORCONFIG_PARSE_NOT_FULL_PATH (-2)
#define EDITORCONFIG_PARSE_MEMORY_ERROR (-3)
#define EDITORCONFIG_PARSE_VERSION_TOO_NEW (-4)</code></pre><h3>Functions</h3><p>int editorconfig_parse (const char *full_filename, editorconfig_handle h) Parse editorconfig files corresponding to the file path given by full_filename, and related information is input and output in h. const char * editorconfig_get_error_msg (int err_num) Get the error message from the error number returned by editorconfig_parse(). void editorconfig_get_version (int *major, int *minor, int *patch) Get the version number of EditorConfig. const char * editorconfig_get_version_suffix (void) Get the version suffix.</p><h2>Detailed Description</h2>
<p>Header file of EditorConfig.</p>
<p>Related page: <b>EditorConfig File Format</b> editorconfig-format(5)</p>

<p><b>Author</b></p>
<p>EditorConfig Team</p> <h2>Macro Definition Documentation</h2> <h3>#define EDITORCONFIG_PARSE_MEMORY_ERROR (-3)</h3>
<p><b>editorconfig_parse()</b> return value: a memory error occurs.</p> <h3>#define EDITORCONFIG_PARSE_NOT_FULL_PATH (-2)</h3>
<p><b>editorconfig_parse()</b> return value: the full_filename parameter of <b>editorconfig_parse()</b> is not a full path name</p> <h3>#define EDITORCONFIG_PARSE_VERSION_TOO_NEW (-4)</h3>
<p><b>editorconfig_parse()</b> return value: the required version specified in <b>editorconfig_handle</b> is greater than the current version.</p> <h2>Function Documentation</h2> <h3>const char * editorconfig_get_error_msg (int err_num)</h3>
<p>Get the error message from the error number returned by <b>editorconfig_parse()</b>. An example is available at src/bin/main.c in EditorConfig C Core source code.</p>

<p><b>Parameters</b></p>
<p><i>err_num</i> The error number that is used to obtain the error message.</p>
<p><b>Returns</b></p>
<p>The error message corresponding to err_num.</p> <h3>void editorconfig_get_version (int * major, int * minor, int * patch)</h3>
<p>Get the version number of EditorConfig. An example is available at src/bin/main.c in EditorConfig C Core source code.</p>

<p><b>Parameters</b></p>
<p><i>major</i> If not null, the integer pointed by major will be filled with the major version of EditorConfig.
<br/>
<i>minor</i> If not null, the integer pointed by minor will be filled with the minor version of EditorConfig.
<br/>
<i>patch</i> If not null, the integer pointed by patch will be filled with the patch version of EditorConfig.</p>
<p><b>Returns</b></p>
<p>None.</p> <h3>const char * editorconfig_get_version_suffix (void )</h3>
<p>Get the version suffix.</p>
<p><b>Returns</b></p>
<p>The version suffix, such as &quot;-development&quot; for a development version, empty string for a stable version.</p> <h3>int editorconfig_parse (const char * full_filename, <b>editorconfig_handle</b> h)</h3>
<p>Parse editorconfig files corresponding to the file path given by full_filename, and related information is input and output in h. An example is available at src/bin/main.c in EditorConfig C Core source code.</p>

<p><b>Parameters</b></p>
<p><i>full_filename</i> The full path of a file that is edited by the editor for which the parsing result is.
<br/>
<i>h</i> The <b>editorconfig_handle</b> to be used and returned from this function (including the parsing result). The <b>editorconfig_handle</b> should be created by <b>editorconfig_handle_init()</b>.</p>
<p><b>Return values</b></p>
<p><i>0</i> Everything is OK.
<br/>
<i>Positive Integer</i> A parsing error occurs. The return value would be the line number of parsing error. err_file obtained from h by calling <b>editorconfig_handle_get_err_file()</b> will also be filled with the file path that caused the parsing error.
<br/>
<i>Negative Integer</i> Some error occured. See below for the reason of the error for each return value.
<br/>
<i>EDITORCONFIG_PARSE_NOT_FULL_PATH</i> The full_filename is not a full path name.
<br/>
<i>EDITORCONFIG_PARSE_MEMORY_ERROR</i> A memory error occurs.
<br/>
<i>EDITORCONFIG_PARSE_VERSION_TOO_NEW</i> The required version specified in <b>editorconfig_handle</b> is greater than the current version.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for EditorConfig from the source code.</p>
