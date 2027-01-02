---
title: "econf_set_delimiter_tag(3)"
name: "econf_set_delimiter_tag"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_set_delimiter_tag/"
description: "econf_set_delimiter_tag – set the key-value delimiter character used during file parsing"
---

<p>econf_set_delimiter_tag – set the key-value delimiter character used during file parsing</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
void econf_set_delimiter_tag(const char delimiter);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_set_delimiter_tag</b>() function sets the character or string used to separate a configuration <i>key</i> from its corresponding <i>value</i> when reading/writing configuration files.</p>

<p>The <i>delimiter</i> argument specifies the new delimiter tag. I</p>
 <h2>RETURN VALUE</h2>
<p>none</p>
 <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_get_delimiter_tag</b>(3), <b>econf_set_comment_tag</b>(3).</p>
