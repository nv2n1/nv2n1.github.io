---
title: "strdel(3)"
name: "strdel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strdel/"
description: "strdel – delete characters from beginning of string"
---

<p>strdel – delete characters from beginning of string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strdel(char *s, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><i>strdel</i> removes the first <i>n</i> characters of <i>s</i>. If <i>n</i> is greater than the length of the string, all characters in the string (not counting '\0') are removed but no more.</p> <h2>RETURN VALUE</h2>
<p><i>strdel</i> returns its first argument.</p> <h2>EXAMPLE</h2>
<p>To change all occurrences of &quot;Pascal&quot; in the input to &quot;Yuck!&quot;, you might do the following:</p>

<pre>#include &lt;string.h&gt;
#include &lt;stdio.h&gt;
#include &lt;publib.h&gt;
int main(void) {
	char line[512];
	while (fgets(line, sizeof(line), stdio) != NULL) {
		while ((p = strstr(line, &quot;Pascal&quot;)) != NULL) {
			strdel(p, 6);
			strins(p, &quot;Yuck!&quot;);
		}
		printf(&quot;%s&quot;, line);
	}
	return 0;
}
</pre> <h2>SEE ALSO</h2>
<p>publib(3), strins(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
