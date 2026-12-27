---
title: "audit_encode_value(3)"
name: "audit_encode_value"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_encode_value/"
description: "audit_encode_value – encode input string to ASCII code string"
---

<p>audit_encode_value – encode input string to ASCII code string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
char *audit_encode_value(char *final, const char *buf, unsigned int size);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_encode_value</b>() encodes a string given by <i>buf</i> to a ASCII code string. <i>final</i> is the hexadecimal string encoded to ASCII code. <i>size</i> is the length of the string given by <i>buf</i>.</p>
<p>e.g.: &quot;foo bar&quot; is encoded as &quot;666F6F20626172&quot;. &quot;\1\2\3\4&quot; is encoded as &quot;01020304&quot;.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a encoded string same as <i>final</i> or, NULL on error.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_encode_nv_string/">audit_encode_nv_string</a></b>(3), <b>audit_value_needs_encoding</b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
