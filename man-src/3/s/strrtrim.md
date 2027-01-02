---
title: "strrtrim(3)"
name: "strrtrim"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strrtrim/"
description: "strrtrim – remove trailing whitespace"
---

<p>strrtrim – remove trailing whitespace</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strrtrim(char *s);</code></pre><h2>DESCRIPTION</h2>
<p><i>strrtrim</i> removes all trailing whitespace characters from the end of a string. As whitespace is counted everything for which <i><a href="/docs/linux/man/3-isspace/">isspace</a></i>(3) returns true.</p> <h2>RETURN VALUE</h2>
<p><i>strltrim</i> returns its argument.</p> <h2>EXAMPLE</h2>
<p>To remove whitespace from the end of all lines, you might do the following:</p>

<pre>#include &lt;publib.h&gt;
int main(void) {
	char line[512];
	while (fgets(line, sizeof(line), stdio) != NULL) {
		strrtrim(line);
		printf(&quot;%s&quot;, line);
	}
	return 0;
}
</pre> <h2>SEE ALSO</h2>
<p>publib(3), strtrim(3), strltrim(3), <a href="/docs/linux/man/3-isspace/">isspace</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
