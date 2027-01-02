---
title: "econf_newIniFile(3)"
name: "econf_newinifile"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_newinifile/"
description: "econf_newIniFile – create a new econf_file object in IniFile format"
---

<p>econf_newIniFile – create a new econf_file object in IniFile format</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_newIniFile(econf_file **result);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_newIniFile</b>() function initializes a new <b>econf_file</b> object with default settings suitable for INI-style configuration files. It allocates the necessary memory and stores the pointer to the newly created object in the location pointed to by <i>result</i>.</p>

<p>This function is a wrapper around the generic <b>econf_newKeyFile</b>() function. It configures the new file object to use the standard INI delimiter = and supports standard comment characters (typically #).</p>

<p>The caller is responsible for freeing the allocated memory using <b>econf_freeFile</b>() when the object is no longer needed.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>econf_newIniFile</b>() returns <b>ECONF_SUCCESS</b>.</p>

<p>On failure, a non-zero error code of type <b>econf_err</b> is returned.</p>
 <h2>ERRORS</h2>
<p>The function may fail with the following error(s):</p>

<p><b>ECONF_NOMEM</b></p>
<p><br/> Insufficient memory was available to allocate the new <b>econf_file</b> object.</p>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_newKeyFile</b>(3), <b>econf_freeFile</b>(3), <b>econf_errString</b>(3).</p>
