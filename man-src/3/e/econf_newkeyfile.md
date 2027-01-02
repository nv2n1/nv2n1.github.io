---
title: "econf_newKeyFile(3)"
name: "econf_newkeyfile"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_newkeyfile/"
description: "econf_newKeyFile – create a new econf_file object"
---

<p>econf_newKeyFile – create a new econf_file object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_newKeyFile(econf_file **result, char delimiter, char comment);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_newKeyFile</b> function creates a new, empty <b>econf_file</b> object. It allocates the necessary memory and initializes the structure.</p>

<p>The <i>result</i> parameter is a pointer to a pointer where the newly created <b>econf_file</b> object will be stored upon success.</p>

<p>The <i>delimiter</i> parameter specifies the character used to separate keys from values in the configuration file (e.g., '=' or ' ').</p>

<p>The <i>comment</i> parameter specifies the character used to mark the beginning of a comment line (e.g., '#' or ';').</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>econf_newKeyFile</b> returns <b>ECONF_SUCCESS</b>.</p>

<p>On failure, a non-zero error code of type <b>econf_err</b> is returned, and <i>*result</i> may be set to NULL.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_NOMEM</b></p>
<p><br/> Insufficient memory to allocate the new <b>econf_file</b> object.</p>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_newIniFile</b>(3), <b>econf_freeFile</b>(3), <b>econf_errString</b>(3).</p>
