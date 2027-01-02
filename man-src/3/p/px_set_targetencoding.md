---
title: "PX_set_targetencoding(3)"
name: "px_set_targetencoding"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_set_targetencoding/"
description: "PX_set_targetencoding – Set encoding for output"
---

<p>PX_set_targetencoding – Set encoding for output</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_set_targetencoding(pxdoc_t *pxdoc, const char *encoding)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the target encoding for all alpha fields. It is used when data is retrieved from a record. The encoding must be a name as it is described by the man and info pages of <b>recode</b> or <b>iconv</b> whatever is used. A common value is `latin1' on Unix systems. If you do not set the encoding the function PX_get_data_alpha(3) will return field data in the original encoding otherwise it will recode the field data.</p>
<p>This function is a short cut form PX_set_parameter(pxdoc, &quot;targetencoding&quot;, encoding) and is deprecated.</p> <h2>RETURN VALUE</h2>
<p>Returns -2 if recoding is not supported and a value &lt; 0 in case of an error, otherwise 0.</p> <h2>SEE ALSO</h2>
<p><b>PX_get_data_alpha(3)</b>, <b>PX_set_inputencoding(3)</b>, <b>PX_set_parameter(3)</b>, <a href="/docs/linux/man/1-iconv/">iconv</a>(1), <a href="/docs/linux/man/1-recode/">recode</a>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
