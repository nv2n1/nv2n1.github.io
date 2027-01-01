---
title: "upscli_str_add_unique_token(3)"
name: "upscli_str_add_unique_token"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_str_add_unique_token/"
description: "upscli_str_add_unique_token – Add a unique token into a string buffer, with optional callbacks as needed by implementation"
---

<p>upscli_str_add_unique_token – Add a unique token into a string buffer, with optional callbacks as needed by implementation</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int     upscli_str_add_unique_token(char *tgt, size_t tgtsize, const char *token,
                                int (*callback_always)(char *, size_t, const char *),
                                int (*callback_unique)(char *, size_t, const char *) );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_str_add_unique_token</b>() function takes the pointer <i>tgt</i> to a caller-provided char * buffer of size <i>tgtsize</i>, and the pointer <i>token</i> to a contiguous token that should be added to the end of <i>tgt</i> buffer, if it is not there yet.</p>
<p>The <i>token</i> contents are stripped of surrounding space characters, and the method recurses to independently process each space-separated token inside (if there are any spaces left).</p>
<p>The resulting <i>tgt</i> buffer would eventually collect a string comprised of unique <i>token</i> values in order of first mention, separated by single space characters (ASCII <i>0x20</i>).</p>
<p>Optionally calls <i>callback_always</i> (if not NULL) after checking the input for spaces (and maybe recursing) and before checking if the token is already there, and/or <i>callback_unique</i> (if not NULL) after checking for uniqueness and just before going to add a newly seen token.</p>

<p>•If such callback returns <i>0</i>, abort the addition of <i>token</i> and return <i>-3</i>.</p>
<p>It is up to the caller to dynamically or statically allocate the <i>tgt</i> buffer and <b>free</b>() it if needed. As far as this method is concerned, the buffer may be recycled (in data processing loops) by setting the initial character to '\0', making it an empty string again.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_str_add_unique_token</b>() function returns a numeric code:</p>

<p>•<i>0</i> if the <i>token</i> value was already there in <i>tgt</i> buffer;</p>

<p>•<i>1</i> if <i>token</i> was added successfully;</p>

<p>•<i>-1</i> if we needed to add the <i>token</i>, but it did not fit under the <i>tgtsize</i> limit;</p>

<p>•<i>-2</i> if either <i>token</i> or <i>tgt</i> string was NULL, or if <i>token</i> was empty;</p>

<p>•<i>-3</i> if the <i>token</i> was rejected by the optional callback method returning <i>0</i>.</p> <h2>SEE ALSO</h2>
<p><b>upscli_str_contains_token</b>(3)</p>
