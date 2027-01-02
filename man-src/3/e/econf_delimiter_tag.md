---
title: "econf_delimiter_tag(3)"
name: "econf_delimiter_tag"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_delimiter_tag/"
description: "econf_delimiter_tag – get the key-value delimiter character from a configuration file structure"
---

<p>econf_delimiter_tag – get the key-value delimiter character from a configuration file structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
char econf_delimiter_tag(econf_file *key_file);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_delimiter_tag</b>() function retrieves the character used as the delimiter between keys and values in the configuration file represented by the structure pointed to by <i>key_file</i>.</p>

<p>For standard INI-style files, this delimiter is typically the equals sign (=). The delimiter can be set manually during file creation or parsing (e.g., via <b>econf_set_delimiter_tag</b>()). This function allows retrieving the currently configured delimiter.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>econf_delimiter_tag</b>() returns the delimiter character (<b>char</b>).</p>
 <h2>ERRORS</h2>
<p>This function does not return an <b>econf_err</b> code directly.</p>
 <h2>SEE ALSO</h2>
<p><b>econf_comment_tag</b>(3), <b>econf_set_delimiter_tag</b>(3), <b>econf_readConfig</b>(3), <b>econf_errString</b>(3)</p>
