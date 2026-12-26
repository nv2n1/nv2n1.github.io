---
title: "uuid_parse(3)"
name: "uuid_parse"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uuid_parse/"
description: "uuid_parse – convert an input UUID string into binary representation"
---

<p>uuid_parse – convert an input UUID string into binary representation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;uuid.h&gt;
int uuid_parse(const char *in, uuid_t
    uu);
  
  int uuid_parse_range(const char *in_start, const char
    *in_end, uuid_t uu);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>uuid_parse</b>() function converts the UUID string given by <i>in</i> into the binary representation. The input UUID is a string of the form 1b4e28ba-2fa1-11d2-883f-b9a761bde3fb (in <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) format &quot;%08x-%04x-%04x-%04x-%012x&quot;, 36 bytes plus the trailing '\0').</p>
<p>The <b>uuid_parse_range</b>(3) function works like <b>uuid_parse</b>() but parses only range in string specified by <i>in_start</i> and <i>in_end</i> pointers.</p> <h2>RETURN VALUE</h2>
<p>Upon successfully parsing the input string, 0 is returned, and the UUID is stored in the location pointed to by <i>uu</i>, otherwise -1 is returned.</p> <h2>CONFORMING TO</h2>
<p>This library parses UUIDs compatible with OSF DCE 1.1, and hash based UUIDs V3 and V5 compatible with <i>RFC-4122</i> &lt;https://tools.ietf.org/html/rfc4122&gt;.</p> <h2>AUTHORS</h2>
<p>Theodore Y. Ts’o</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-uuid/">uuid</a></b>(3), <b><a href="/docs/linux/man/3-uuid_clear/">uuid_clear</a></b>(3), <b><a href="/docs/linux/man/3-uuid_compare/">uuid_compare</a></b>(3), <b><a href="/docs/linux/man/3-uuid_copy/">uuid_copy</a></b>(3), <b><a href="/docs/linux/man/3-uuid_generate/">uuid_generate</a></b>(3), <b><a href="/docs/linux/man/3-uuid_is_null/">uuid_is_null</a></b>(3), <b><a href="/docs/linux/man/3-uuid_time/">uuid_time</a></b>(3), <b><a href="/docs/linux/man/3-uuid_unparse/">uuid_unparse</a></b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>libuuid</b> library is part of the util-linux package since version 2.15.1. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
