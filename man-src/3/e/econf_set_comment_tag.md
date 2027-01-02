---
title: "econf_set_comment_tag(3)"
name: "econf_set_comment_tag"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_set_comment_tag/"
description: "econf_set_comment_tag – set the comment tag character for a configuration file object"
---

<p>econf_set_comment_tag – set the comment tag character for a configuration file object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
void econf_set_comment_tag(econf_file *key_file, const char comment_tag);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_set_comment_tag</b>() function sets the character or sequence of characters that should be treated as the beginning of a comment in the configuration file represented by the <i>key_file</i> object.</p>

<p>The <i>key_file</i> argument is a pointer to the configuration file object to modify.</p>

<p>The <i>comment_tag</i> will be taken while writing comments to file.</p>
 <h2>RETURN VALUE</h2>
<p>none</p>
 <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_newKeyFile</b>(3), <b>econf_comment_tag</b>(3), <b>econf_set_delimiter_tag</b>(3).</p>
