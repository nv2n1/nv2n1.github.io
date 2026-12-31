---
title: "oath_base32_encode(3)"
name: "oath_base32_encode"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oath_base32_encode/"
description: "oath_base32_encode – API function"
---

<p>oath_base32_encode – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oath.h&gt;
int oath_base32_encode(const char * in, size_t inlen, char ** out, size_t * outlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * in</dt> 
<dd>input string with binary data of length <i>inlen</i></dd> 
<dt>size_t inlen</dt> 
<dd>length of input data <i>in</i></dd> 
<dt>char ** out</dt> 
<dd>pointer to newly allocated output string of length <i>outlen</i>, or NULL</dd> 
<dt>size_t * outlen</dt> 
<dd>pointer to output variable holding length of <i>out</i>, or NULL</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Encode binary data into a string with base32 data.</p>
<p>The <i>in</i> parameter should contain <i>inlen</i> bytes of data to encode. The function allocates a new string in *<i>out</i> to hold the encoded data, and sets *<i>outlen</i> to the length of the data. The output string *<i>out</i> is zero-terminated (ASCII NUL), but the NUL is not counted in *<i>outlen</i>.</p>
<p>If <i>out</i> is NULL, then *<i>outlen</i> will be set to what would have been the length of *<i>out</i> on successful encoding.</p>
<p>If the caller is not interested in knowing the length of the output data <i>out</i>, then <i>outlen</i> may be set to NULL.</p>
<p>It is permitted but useless to have both <i>out</i> and <i>outlen</i> NULL.</p> <h2>RETURNS</h2>
<p>On success <b>OATH_OK</b> (zero) is returned, <b>OATH_BASE32_OVERFLOW</b> is returned if the output would be too large to store, and <b>OATH_MALLOC_ERROR</b> is returned on memory allocation errors.</p> <h2>SINCE</h2>
<p>1.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. liboath home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
