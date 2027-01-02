---
title: "strmaxcpy(3)"
name: "strmaxcpy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strmaxcpy/"
description: "strmaxcpy – copy at most a given number of characters of string"
---

<p>strmaxcpy – copy at most a given number of characters of string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strmaxcpy(char *tgt, const char *src, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><i>strmaxcpy</i> copies up to <i>n-1</i> characters from the beginning of <i>src</i> to <i>tgt</i>, then adds a '\0'. <i>n</i> must be at least 1. The target string must be large enough to hold the result.</p>
<p>Note that unlike <i><a href="/docs/linux/man/3-strncpy/">strncpy</a></i>(3), this function always terminates the result with '\0'. It also doesn't fill the result with extra '\0' characters.</p> <h2>RETURN VALUE</h2>
<p><i>strmaxcpy</i> returns its first argument.</p> <h2>EXAMPLE</h2>
<p>To print out the first 69 characters of a string, you might do the following (although familiarity with printf's format string might be more useful in this case).</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;publib.h&gt;
void print42(const char *string) {
	char copy[43];	/* 42 + '\0' */
	puts(strmaxcpy(copy, string, sizeof(copy)));
}
</pre> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-strncpy/">strncpy</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
