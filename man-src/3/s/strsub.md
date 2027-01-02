---
title: "strsub(3)"
name: "strsub"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strsub/"
description: "strsub – substitute first occurrence of pattern with another string"
---

<p>strsub – substitute first occurrence of pattern with another string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strsub(char *str, const char *pat, const char *sub);</code></pre><h2>DESCRIPTION</h2>
<p><i>strsub</i> finds the first occurrence of the pattern <i>pat</i> in the string <i>str</i> (using a method similar to <i><a href="/docs/linux/man/3-strstr/">strstr</a></i>(3), i.e., no regular expressions), and replaces it with <i>sub</i>. If <i>pat</i> does not occur in <i>str</i>, no substitution is made.</p>
<p>Of course, if <i>sub</i> is an empty string, the pattern is deleted from the string.</p> <h2>RETURN VALUE</h2>
<p><i>strsub</i> returns a pointer to the first character after the substitution, or NULL if no substitution was made.</p> <h2>EXAMPLE</h2>
<p>To substitute up to two occurrences of &quot;foo&quot; with &quot;bar&quot; in a line, one might do the following.</p>

<pre>p = strsub(line, &quot;foo&quot;, &quot;bar&quot;);
if (p != NULL)
	strsub(line, &quot;foo&quot;, &quot;bar&quot;);
</pre> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-strstr/">strstr</a>(3), strgsub(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
