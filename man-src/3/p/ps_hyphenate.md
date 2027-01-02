---
title: "PS_hyphenate(3)"
name: "ps_hyphenate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_hyphenate/"
description: "PS_hyphenate – Hyphenates a word"
---

<p>PS_hyphenate – Hyphenates a word</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_hyphenate(PSDoc *psdoc, const char *text, char **hyphens)</code></pre><h2>DESCRIPTION</h2>
<p>Hyphenates the passed word. <b>text</b> should not contain any non alpha characters. Possible positions for breaks are returned in <b>hyphens</b>.</p>
<p>This function requires the locale category LC_CTYPE to be set propperly. PS_boot() usually does it by using the enviroment variables.</p>

<p>PS_hyphenate() evaluates the value 'hyphenminchars' and the parameter `hyphendict'. hyphendict must be set before calling this function.</p> <h2>RETURN VALUE</h2>
<p>Returns -1 in case of an error, and otherwise 0.</p> <h2>SEE ALSO</h2>
<p>PS_boot(3), PS_show_boxed(3), <a href="/docs/linux/man/1-locale/">locale</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann &lt;uwe@steinmann.cx&gt;.</p>
