---
title: "rgxg_utils_alternation(3)"
name: "rgxg_utils_alternation"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rgxg_utils_alternation/"
description: "rgxg_utils_alternation – create regex that matches any of the given patterns"
---

<p>rgxg_utils_alternation – create regex that matches any of the given patterns</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rgxg/utils.h&gt;
int rgxg_utils_alternation (const char **patterns, size_t size,
char *regex, rgxg_options_t options);</code></pre><h2>DESCRIPTION</h2>
<p><b>rgxg_utils_alternation</b>() generates the (extended) regular expression that matches any of the given <i>patterns</i>, an array of constant character strings. <i>size</i> specifies the number of entries of the array to use for the regular expression. Both <i>patterns</i> and its entries must be valid and not NULL for <i>size</i>&gt;0.</p>
<p>Note that callers of <b>rgxg_utils_alternation</b>() which pass a non-constant 'char **' value as <i>patterns</i> need to use an explicit cast (i.e. '(const char**)') to avoid an incompatible pointer type warning.</p>
<p>The generated regular expression is written to the character string <i>regex</i>, including the terminating null byte ('\0'), unless <b>RGXG_NONULLBYTE</b> is set. If <i>regex</i> is NULL the return value is the number of characters (excluding the terminating null byte) that would have been written in case <i>regex</i> has been initialized. Note that the functions assume an arbitrarily long <i>regex</i> string, callers must <b>ensure</b> that the given string is large enough to not overflow the actual space.</p>
<p><i>options</i> is either zero, or the bitwise-<b>or</b> of one or more of the following macros:</p>

<dl> 
<dt><b>RGXG_NOOUTERPARENS</b></dt> 
<dd>Omit the outer parenthesis, if any, of the regular expression.  </dd> 
<dt><b>RGXG_NONULLBYTE</b></dt> 
<dd>Do not add the terminating null byte ('\0') to the <i>regex</i> string.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>rgxg_utils_alternation</b>() returns the number of characters (excluding the terminating null byte) written to <i>regex</i>.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since rgxg 0.1.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b>rgxg_utils_escape_string</b>(3).</p>
 <h2>AUTHOR</h2>
<p>Hannes von Haugwitz &lt;hannes@vonhaugwitz.com&gt;</p>
