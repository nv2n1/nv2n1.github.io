---
title: "econf_comment_tag(3)"
name: "econf_comment_tag"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_comment_tag/"
description: "econf_comment_tag – retrieve the comment tag character of a configuration file"
---

<p>econf_comment_tag – retrieve the comment tag character of a configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
char econf_comment_tag(const econf_file *key_file);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_comment_tag</b>() function retrieves the comment character currently defined for the configuration file object pointed to by <i>key_file</i>.</p>

<p>In a typical INI-like configuration file, the comment character (e.g., “#” or “;”) denotes the start of a comment, where the rest of the line should be ignored during parsing.</p>

<p>The <i>key_file</i> parameter must be a pointer to a valid <b>econf_file</b> structure, usually obtained from functions like <b>econf_readConfig</b>(3) or <b>econf_newKeyFile</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>econf_comment_tag</b>() returns the comment character used for the configuration file object.</p>
 <h2>ERRORS</h2>
<p>This function does not return an explicit error code. Callers must ensure that <i>key_file</i> is valid before calling this function.</p>
 <h2>SEE ALSO</h2>
<p><b>econf_set_comment_tag</b>(3), <b>econf_delimiter_tag</b>(3), <b>econf_readConfig</b>(3), <b>libeconf</b>(3)</p>
