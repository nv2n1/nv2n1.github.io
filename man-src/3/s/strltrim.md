---
title: "strltrim(3)"
name: "strltrim"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strltrim/"
description: "strltrim – remove leading whitespace from string"
---

<p>strltrim – remove leading whitespace from string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strltrim(char *s);</code></pre><h2>DESCRIPTION</h2>
<p><i>strltrim</i> removes all leading whitespace characters from the beginning of a string, by moving everything starting from the first non-whitespace character to the beginning of the string. As whitespace is counted everything for which <i><a href="/docs/linux/man/3-isspace/">isspace</a></i>(3) returns true.</p> <h2>RETURN VALUE</h2>
<p><i>strltrim</i> returns its argument.</p> <h2>EXAMPLE</h2>
<p>To remove all indentation from all lines in a program, you might do the following:</p>

<pre>#include &lt;publib.h&gt;
int main(void) {
	char line[512];
	while (fgets(line, sizeof(line), stdio) != NULL) {
		strltrim(line);
		printf(&quot;%s&quot;, line);
	}
	return 0;
}
</pre> <h2>SEE ALSO</h2>
<p>publib(3), strrtrim(3), strtrim(3), <a href="/docs/linux/man/3-isspace/">isspace</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
