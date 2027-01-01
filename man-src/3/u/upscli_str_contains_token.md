---
title: "upscli_str_contains_token(3)"
name: "upscli_str_contains_token"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_str_contains_token/"
description: "upscli_str_contains_token – Verify that an unique token is present in the string"
---

<p>upscli_str_contains_token – Verify that an unique token is present in the string</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int     upscli_str_contains_token(const char *string, const char *token);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_str_contains_token</b>() function takes the pointer <i>tgt</i> to a caller-provided const char * buffer, comprised of unique tokens separated by single space characters (ASCII <i>0x20</i>), and the pointer <i>token</i> to a presumed-contiguous token value that should be found in the <i>tgt</i> buffer.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_str_contains_token</b>() function returns a numeric code:</p>

<p>•<i>non-zero</i> if the <i>token</i> value was found in <i>tgt</i> buffer (possibly surrounded by space characters, or being at start/end of the string);</p>

<p>•<i>0</i> if <i>token</i> was not found, or if either <i>token</i> or <i>tgt</i> string was NULL or empty.</p> <h2>SEE ALSO</h2>
<p><b>upscli_str_add_unique_token</b>(3)</p>
