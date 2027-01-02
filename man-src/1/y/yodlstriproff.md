---
title: "yodlstriproff(1)"
name: "yodlstriproff"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yodlstriproff/"
description: "yodlstriproff – strip ASCII control characters"
---

<p>yodlstriproff – strip ASCII control characters</p> <h2>SYNOPSIS</h2>
<pre><code>command | yodlstriproff &gt; outputfile</code></pre><h2>DESCRIPTION</h2>
<p>The <b>yodlstriproff</b> program is a very simple tool to strip ASCII control characters from a stream, so that only `bare’ ASCII is left. The stripped control sequences are ^H (backspace) followed by any character; this mechanism is used to underline or boldface text on terminals that support it.</p>
<p><b>yodlstriproff</b> is commonly used with the Yodl converters <b>yodl2msless</b> and <b>yodl2manless</b>.</p> <h2>SEE ALSO</h2>
<p><b>yodl</b>(1), <b>yodlbuiltins</b>(7), <b>yodlconverters</b>(1), <b>yodlletter</b>(7), <b>yodlmacros</b>(7), <b>yodlmanpage</b>(7), <b>yodlpost</b>(1), <b>yodltables</b>(7), <b>yodlverbinsert</b>(1).</p> <h2>BUGS</h2>
<p>-</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (f.b.brokken@rug.nl),</p>
