---
title: "cyrus-sievec(8)"
name: "cyrus-sievec"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-sievec/"
description: "sievec – Cyrus IMAP documentation"
---

<p>sievec – Cyrus IMAP documentation</p>
<p>Script to compile a sieve script to bytecode.</p> <h2>SYNOPSIS</h2>
<pre><code>sievec [ -C altconfig ] filename outputfile</code></pre><h2>DESCRIPTION</h2>
<p><b>sievec</b> compiles the given script at <i>filename</i> into bytecode, writing the file to the <i>outputfile</i> location.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C altconfig</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><h2>SEE ALSO</h2>
<p><i>masssievec(8)</i>, <i>sieved(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
