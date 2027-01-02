---
title: "PS_get_buffer(3)"
name: "ps_get_buffer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_get_buffer/"
description: "PS_get_buffer – Returns internal memory buffer"
---

<p>PS_get_buffer – Returns internal memory buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
const char *PS_get_buffer(PSDoc *psdoc, long *size)</code></pre><h2>DESCRIPTION</h2>
<p>Returns the current internal memory buffer when the document is created in memory. The internal buffer will be set to a length of 0 when calling this function. You should output or save the return buffer pointer before calling any other pslib functions. The parameter <b>size</b> can be used to retrieve the number of bytes in the buffer.</p>  <h2>SEE ALSO</h2>
<p>PS_open_file(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
