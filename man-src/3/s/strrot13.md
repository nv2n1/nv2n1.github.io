---
title: "strrot13(3)"
name: "strrot13"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strrot13/"
description: "strrot13 – encrypt or decrypt string using rot13"
---

<p>strrot13 – encrypt or decrypt string using rot13</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strrot13(char *str);</code></pre><h2>DESCRIPTION</h2>
<p><i>strrot13</i> converts the argument string using rot13, i.e., it replaces each letter a with n, n with a, b with o, o with b, and so on. Converting twice results in the original string. Non-letter characters are not converted.</p>
<p>The rot13 encryption method is used commonly on USENET to hide offensive text, or spoilers in discussions about movies or books, or in other similar occasions.</p> <h2>RETURN VALUE</h2>
<p><i>strrot13</i> returns its argument.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-crypt/">crypt</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
