---
title: "gd_strtok(3)"
name: "gd_strtok"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_strtok/"
description: "gd_strtok – tokenise a string using the GetData parser"
---

<p>gd_strtok – tokenise a string using the GetData parser</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
char *gd_strtok(DIRFILE *dirfile, const char *string);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_strtok</b>() function parses a string into a series of tokens according to the rules of the Dirfile metadata syntax (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)). The first time <b>gd_strtok</b>() is called, the string to be parsed should be passed in <i>string</i>. The first token will be returned. In subsequent calls to parse the same string, <i>string</i> should be NULL (as with <b><a href="/docs/linux/man/3-strtok/">strtok</a></b>(3)). Each time <b>gd_strtok</b>() is called like this, the next token is returned.</p>
<p>Operation of the Dirfile tokeniser varies between Dirfile Standards Versions. The Standards Version used is the current Version of the loaded DIRFILE <i>dirfile</i>. Use <b>gd_dirfile_standards</b>(3) to retrieve or change this value. Changing the Standards Version of <i>dirfile</i> while parsing a string will affect the parsing of subsequent tokens, but does not affect tokens already returned. A copy of the string is cached in the <i>dirfile</i> object. Calling <b>gd_strtok</b>() with different <i>dirfile</i>s will parse different strings.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_strtok</b>() returns a copy of the first token, if <i>string</i> is non-NULL, or else a subsequent token from the previously specified string, if <i>string</i> is NULL. Every non-NULL pointer returned by <b>gd_strtok</b>() points to a new buffer allocated on the heap. By default, <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3) is used the allocate the buffers, but an alternate memory manager may be used by calling <b>gd_alloc_funcs</b>(3) before calling this function. The caller is responsible for deallocating all these buffers.</p>
<p>If no more tokens are available, or if an error occurred, NULL is returned. If an error has occurred, it will also set the dirfile error a non-zero error value. Possible error values are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>A memory allocation error occurred.</dd> 
<dt><b>GD_E_ARGUMENT</b></dt> 
<dd>There was no string to parse (i.e. <i>string</i> was NULL, but no previous call specified a string to parse).</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_FORMAT</b></dt> 
<dd>A syntax error was found in the string.</dd>
</dl>
<p>The dirfile error may be retrieved by calling <b>gd_error</b>(3). A descriptive error string for the last error encountered can be obtained from a call to <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_strtok</b>() function appeared in GetData-0.8.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_dirfile_standards</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
