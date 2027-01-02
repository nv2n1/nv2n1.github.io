---
title: "strtrim(3)"
name: "strtrim"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtrim/"
description: "strtrim – remove leading and trailing whitespace"
---

<p>strtrim – remove leading and trailing whitespace</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strtrim(char *s);</code></pre><h2>DESCRIPTION</h2>
<p><i>strtrim</i> removes all whitespace characters from the beginning and the end of a string. As whitespace is counted everything for which <i><a href="/docs/linux/man/3-isspace/">isspace</a></i>(3) returns true.</p> <h2>RETURN VALUE</h2>
<p><i>strtrim</i> returns its argument.</p> <h2>EXAMPLE</h2>
<p>To remove whitespace from the beginning and end of all lines, you might do the following:</p>

<pre>#include &lt;publib.h&gt;
int main(void) {
	char line[512];
	while (fgets(line, sizeof(line), stdio) != NULL) {
		strtrim(line);
		printf(&quot;%s&quot;, line);
	}
	return 0;
}
</pre> <h2>SEE ALSO</h2>
<p>publib(3), strrtrim(3), strltrim(3), <a href="/docs/linux/man/3-isspace/">isspace</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
