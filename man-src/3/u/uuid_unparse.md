---
title: "uuid_unparse(3)"
name: "uuid_unparse"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uuid_unparse/"
description: "uuid_unparse – convert a UUID from binary representation to a string"
---

<p>uuid_unparse – convert a UUID from binary representation to a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;uuid.h&gt;
void uuid_unparse(const uuid_t uu, char
    *out);
  
  void uuid_unparse_upper(const uuid_t uu, char
    *out);
  
  void uuid_unparse_lower(const uuid_t uu, char
    *out);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>uuid_unparse</b>() function converts the supplied UUID <i>uu</i> from the binary representation into a 36-byte string (plus trailing '\0') of the form 1b4e28ba-2fa1-11d2-883f-0016d3cca427 and stores this value in the character string pointed to by <i>out</i>. The case of the hex digits returned by <b>uuid_unparse</b>() may be upper or lower case, and is dependent on the system-dependent local default.</p>
<p>If the case of the hex digits is important then the functions <b>uuid_unparse_upper</b>() and <b>uuid_unparse_lower</b>() may be used.</p> <h2>CONFORMING TO</h2>
<p>This library unparses UUIDs compatible with OSF DCE 1.1.</p> <h2>AUTHORS</h2>
<p>Theodore Y. Ts’o</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-uuid/">uuid</a></b>(3), <b><a href="/docs/linux/man/3-uuid_clear/">uuid_clear</a></b>(3), <b><a href="/docs/linux/man/3-uuid_compare/">uuid_compare</a></b>(3), <b><a href="/docs/linux/man/3-uuid_copy/">uuid_copy</a></b>(3), <b><a href="/docs/linux/man/3-uuid_generate/">uuid_generate</a></b>(3), <b><a href="/docs/linux/man/3-uuid_time/">uuid_time</a></b>(3), <b><a href="/docs/linux/man/3-uuid_is_null/">uuid_is_null</a></b>(3), <b><a href="/docs/linux/man/3-uuid_parse/">uuid_parse</a></b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>libuuid</b> library is part of the util-linux package since version 2.15.1. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
