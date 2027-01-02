---
title: "strcstr(3)"
name: "strcstr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strcstr/"
description: "strcstr – convert memory block to printable C string notation"
---

<p>strcstr – convert memory block to printable C string notation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void strcstr(char *str, size_t max, const void *block, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><i>strcstr</i> converts the contents of an arbitrary memory block (which need not be a zero terminated string) into a printable notation using normal C string literal syntax. This can be used for example to store potentially binary data in a file, or in debugging outputs.</p>
<p>All characters for which there is a simple shorthand escape sequence (', &quot;, ?, \, \a, \b, \f, \n, \r, \t, \v) are stored using that notation. \0 is stored as \0. All other non-printable characters are stored using a hexadecimal escape sequence. All other printable characters are stored as is.</p>
<p>The <i><a href="/docs/linux/man/3-isprint/">isprint</a></i>(3) macro is used to determine whether a character is printable (i.e., whether it is printed as is, or using special notation). Therefore, the output depends on the locale.</p> <h2>RETURN VALUE</h2>
<p><i>strcstr</i> returns nothing.</p> <h2>EXAMPLE</h2>
<p>The following code dumps input to the standard output in a guaranteed (modulo locale bugs) printable format. It might be used for debugging.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;publib.h&gt;
int main(void) {
	char line[512];
	char cstr[512*(CHAR_BIT/4+1+2)+1];  /* +2 for \x, +1 for \0,
						the rest to be able to
						store the hex code for
						512 chars.  */
	while (fgets(line, sizeof(line), stdin) != NULL) {
		strcstr(cstr, sizeof(cstr), line, strlen(line));
		printf(&quot;%s0, cstr);
	}
	return 0;
}
</pre> <h2>SEE ALSO</h2>
<p>publib(3), strins(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
