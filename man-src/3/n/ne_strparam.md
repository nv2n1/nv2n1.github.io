---
title: "ne_strparam(3)"
name: "ne_strparam"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_strparam/"
description: "ne_strparam – HTTP extended parameter value encoding"
---

<p>ne_strparam – HTTP extended parameter value encoding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_string.h&gt;
char *ne_strparam(const char *charset, const char *lang, const char *value);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_strparam</b> function can be used to encode an extended parameter value for an HTTP header, as defined in RFC 5987. The function takes as arguments the <i>value</i> to encode, using a given MIME <i>charset</i> character set, and <i>lang</i> language tag. The extended parameter encoding is used in HTTP protocol specifications to allow easily embedding special characters (such as quote marks, separators or non-ASCII) in header values.</p>
<p>In accordance with RFC 5987, the <i>charset</i> argument must be either <b>&quot;UTF-8&quot;</b> or <b>&quot;IS0-8859-1&quot;</b>, but the <i>lang</i> argument may be NULL.</p> <h2>RETURN VALUE</h2>
<p>The return value is either:</p>
<p>NULL</p>
<p>if the value parameter is a &quot;regular parameter&quot; and does not need extended encoding</p>
<p>non-NULL</p>
<p>the encoding of the input value as an extended parameter as a NUL-terminated, malloc-allocated string</p> <h2>HISTORY</h2>
<p><b>ne_strparam</b> is available in neon 0.32.0 and later.</p> <h2>SEE ALSO</h2>
<p><b>https://www.rfc-editor.org/rfc/rfc5987.html</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
