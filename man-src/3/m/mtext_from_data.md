---
title: "mtext_from_data(3)"
name: "mtext_from_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_from_data/"
description: "mtext_from_data –"
---

<p>mtext_from_data –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext_from_data (const void * data, int nitems, enum MTextFormat format)</code></pre><h2>DESCRIPTION</h2>
<p>Allocate a new M-text with specified data. The <b>mtext_from_data()</b> function allocates a new M-text whose character sequence is specified by array <b>data</b> of <b>nitems</b> elements. <b>format</b> specifies the format of <b>data</b>.</p>
<p>When <b>format</b> is either <b>MTEXT_FORMAT_US_ASCII</b> or <b>MTEXT_FORMAT_UTF_8</b>, the contents of <b>data</b> must be of the type unsigned char, and <b>nitems</b> counts by byte.</p>
<p>When <b>format</b> is either <b>MTEXT_FORMAT_UTF_16LE</b> or <b>MTEXT_FORMAT_UTF_16BE</b>, the contents of <b>data</b> must be of the type unsigned short, and <b>nitems</b> counts by unsigned short.</p>
<p>When <b>format</b> is either <b>MTEXT_FORMAT_UTF_32LE</b> or <b>MTEXT_FORMAT_UTF_32BE</b>, the contents of <b>data</b> must be of the type unsigned, and <b>nitems</b> counts by unsigned.</p>
<p>The character sequence of the M-text is not modifiable. <br/> The contents of <b>data</b> must not be modified while the M-text is alive.</p>
<p>The allocated M-text will not be freed unless the user explicitly does so with the <b>m17n_object_unref()</b> function. Even in that case, <b>data</b> is not freed.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_from_data()</b> returns a pointer to the allocated M-text. Otherwise it returns NULL and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_MTEXT</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
