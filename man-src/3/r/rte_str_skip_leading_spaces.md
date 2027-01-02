---
title: "rte_str_skip_leading_spaces(3)"
name: "rte_str_skip_leading_spaces"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_str_skip_leading_spaces/"
description: "rte_string_fns.h"
---

<p>rte_string_fns.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ctype.h&gt;
#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Functions</h3><pre><code>int rte_strsplit (char *string, int stringlen, char **tokens, int maxtokens, char delim)
ssize_t rte_strscpy (char *dst, const char *src, size_t dsize)
static __rte_experimental const char * rte_str_skip_leading_spaces (const char *src)
__rte_experimental size_t rte_basename (const char *path, char *buf, size_t buflen)</code></pre><h2>Detailed Description</h2>
<p>String-related functions as replacement for libc equivalents</p>
<p>Definition in file <b>rte_string_fns.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_strsplit (char * string, int stringlen, char ** tokens, int maxtokens, char delim)</h3>
<p>Takes string &quot;string&quot; parameter and splits it at character &quot;delim&quot; up to maxtokens-1 times - to give &quot;maxtokens&quot; resulting tokens. Like strtok or strsep functions, this modifies its input string, by replacing instances of &quot;delim&quot; with '\0'. All resultant tokens are returned in the &quot;tokens&quot; array which must have enough entries to hold &quot;maxtokens&quot;.</p>

<p><b>Parameters</b></p>
<p><i>string</i> The input string to be split into tokens
<br/>
<i>stringlen</i> The max length of the input buffer
<br/>
<i>tokens</i> The array to hold the pointers to the tokens in the string
<br/>
<i>maxtokens</i> The number of elements in the tokens array. At most, maxtokens-1 splits of the string will be done.
<br/>
<i>delim</i> The character on which the split of the data will be done</p>
<p><b>Returns</b></p>
<p>The number of tokens in the tokens array.</p> <h3>ssize_t rte_strscpy (char * dst, const char * src, size_t dsize)</h3>
<p>Copy string src to buffer dst of size dsize. At most dsize-1 chars will be copied. Always NUL-terminates, unless (dsize == 0).</p>

<p><b>Parameters</b></p>
<p><i>dst</i> The destination string.
<br/>
<i>src</i> The input string to be copied.
<br/>
<i>dsize</i> Length in bytes of the destination buffer.</p>
<p><b>Returns</b></p>
<p>The number of bytes copied (terminating NUL-byte excluded) on success. -E2BIG if the destination buffer is too small. rte_errno is set.</p> <h3>__rte_experimental const char * rte_str_skip_leading_spaces (const char * src) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Search for the first non whitespace character.</p>

<p><b>Parameters</b></p>
<p><i>src</i> The input string to be analysed.</p>
<p><b>Returns</b></p>
<p>The address of the first non whitespace character.</p>
<p>Definition at line <b>142</b> of file <b>rte_string_fns.h</b>.</p> <h3>__rte_experimental size_t rte_basename (const char * path, char * buf, size_t buflen)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Provides the final component of a path, similar to POSIX basename function.</p>

<p>This API provides the similar behaviour on all platforms, Linux, BSD, Windows, hiding the implementation differences.</p>
<ul> <li>It does not modify the input path.</li> <li>The output buffer is passed as an argument, and the result is copied into it.</li> <li>Expected output is the last component of the path, or the path itself if it does not contain a directory separator.</li> <li>If the final component is too long to fit in the output buffer, it will be truncated.</li> <li>For empty or NULL input paths, output buffer will contain the string &quot;.&quot;.</li> <li>Supports up to PATH_MAX (BSD/Linux) or _MAX_PATH (Windows) characters in the input path.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>path</i> The input path string. Not modified by this function.
<br/>
<i>buf</i> The buffer to hold the resultant basename. Must be large enough to hold the result, otherwise basename will be truncated.
<br/>
<i>buflen</i> The size of the buffer in bytes.</p>
<p><b>Returns</b></p>
<p>The number of bytes that were written to buf (excluding the terminating '\0'). If the return value is &gt;= buflen, truncation occurred. Return (size_t)-1 on error (Windows only)</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
