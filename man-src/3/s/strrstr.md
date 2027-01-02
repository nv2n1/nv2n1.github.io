---
title: "strrstr(3)"
name: "strrstr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strrstr/"
description: "strrstr – locate last occurrence of substring"
---

<p>strrstr – locate last occurrence of substring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strrstr(const char *str, const char *pat);</code></pre><h2>DESCRIPTION</h2>
<p><i>strrstr</i> finds the last occurrence of the string <i>pat</i> in the string <i>str</i>. The terminating '\0' characters are not compared.</p> <h2>RETURN VALUE</h2>
<p><i>strrstr</i> returns a pointer to the first character of the substring, or <b>NULL</b> if the substring is not found.</p> <h2>EXAMPLE</h2>
<p>To print out everything on each line starting with the last occurrence of &quot;/* &quot; on each line, you might use the following code:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;publib.h&gt;
int main(void) {
	char *p, line[512];
	while (fgets(line, sizeof(line), stdin) != NULL) {
		p = strrstr(line, &quot;/* &quot;);
		if (p != NULL)
			printf(&quot;%s&quot;, p);
	}
	return 0;
}
</pre> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-string/">string</a>(3), <a href="/docs/linux/man/3-strstr/">strstr</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
