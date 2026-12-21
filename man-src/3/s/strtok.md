---
title: "strtok(3)"
name: "strtok"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtok/"
description: "strtok – string tokenize"
---

<p>strtok – string tokenize</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strtok(char *_Nullable restrict str, const char *restrict delim);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strtok</b>() function breaks a string into a sequence of zero or more nonempty tokens. On the first call to <b>strtok</b>(), the string to be parsed should be specified in <i>str</i>. In each subsequent call that should parse the same string, <i>str</i> must be NULL.</p>
<p>The <i>delim</i> argument specifies a set of bytes that delimit the tokens in the parsed string. The caller may specify different strings in <i>delim</i> in successive calls that parse the same string.</p>
<p>Each call to <b>strtok</b>() returns a pointer to a null-terminated string containing the next token. This string does not include the delimiting byte. If no more tokens are found, <b>strtok</b>() returns NULL.</p>
<p>A sequence of calls to <b>strtok</b>() that operate on the same string maintains a pointer that determines the point from which to start searching for the next token. The first call to <b>strtok</b>() sets this pointer to point to the first byte of the string. The start of the next token is determined by scanning forward for the next nondelimiter byte in <i>str</i>. If such a byte is found, it is taken as the start of the next token. If no such byte is found, then there are no more tokens, and <b>strtok</b>() returns NULL. (A string that is empty or that contains only delimiters will thus cause <b>strtok</b>() to return NULL on the first call.)</p>
<p>The end of each token is found by scanning forward until either the next delimiter byte is found or until the terminating null byte ('\0') is encountered. If a delimiter byte is found, it is overwritten with a null byte to terminate the current token, and <b>strtok</b>() saves a pointer to the following byte; that pointer will be used as the starting point when searching for the next token. In this case, <b>strtok</b>() returns a pointer to the start of the found token.</p>
<p>From the above description, it follows that a sequence of two or more contiguous delimiter bytes in the parsed string is considered to be a single delimiter, and that delimiter bytes at the start or end of the string are ignored. Put another way: the tokens returned by <b>strtok</b>() are always nonempty strings. Thus, for example, given the string &quot;<i>aaa;;bbb,</i>&quot;, successive calls to <b>strtok</b>() that specify the delimiter string &quot;<i>;,</i>&quot; would return the strings &quot;<i>aaa</i>&quot; and &quot;<i>bbb</i>&quot;, and then a null pointer.</p> <h2>RETURN VALUE</h2>
<p><b>strtok</b>() returns a pointer to the next token, or NULL if there are no more tokens.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strtok ()</td> <td>Thread safety</td> <td>MT-Unsafe race:strtok</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>CAVEATS</h2>
<p>Be cautious when using this function. If you do use it, note that:</p>
<dl> 
<dt>•</dt> 
<dd>The identity of the delimiting byte is lost.</dd> 
<dt>•</dt> 
<dd>The <b>strtok</b>() function uses a static buffer while parsing, so it's not thread safe. Use <b><a href="/docs/linux/man/3-strtok_r/">strtok_r</a></b>(3) if this matters to you.</dd>
</dl> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-getaddrinfo_a/">getaddrinfo_a</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strsep/">strsep</a></b>(3), <b><a href="/docs/linux/man/3-strtok_r/">strtok_r</a></b>(3), <b><a href="/docs/linux/man/3-wcstok/">wcstok</a></b>(3)</p>
