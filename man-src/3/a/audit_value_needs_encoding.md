---
title: "audit_value_needs_encoding(3)"
name: "audit_value_needs_encoding"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_value_needs_encoding/"
description: "audit_value_needs_encoding – check a string to see if it needs encoding"
---

<p>audit_value_needs_encoding – check a string to see if it needs encoding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_value_needs_encoding(const char *str, unsigned int size);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_value_needs_encoding</b>() checks a string to see if it needs encoding. Specifically, this function checks if the string contains a space, a double-quote, or a control character. <i>str</i> is the string to check if encoding is needed. <i>size</i> is the length of str.</p>
 <h2>RETURN VALUE</h2>
<p>The return value if encoding is needed is 1. If not needed is 0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_encode_nv_string/">audit_encode_nv_string</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
