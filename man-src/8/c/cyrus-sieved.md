---
title: "cyrus-sieved(8)"
name: "cyrus-sieved"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-sieved/"
description: "sieved – Cyrus IMAP documentation"
---

<p>sieved – Cyrus IMAP documentation</p>
<p>Tool to decompile a sieve script back from bytecode.</p> <h2>SYNOPSIS</h2>
<pre><code>sieved [OPTIONS] bytcodefile</code></pre><h2>DESCRIPTION</h2>
<p><b>sieved</b> decompiles the given <i>bytecodefile</i>, writing output to stdout.</p>
<p>By default, the output is a descriptive version of the bytecode. With the <b>-s</b> option, an equivalent sieve script is produced instead.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-s, --as-sieve</b></dt> 
<dd>Produce a sieve script rather than describing the bytecode. Note that if the bytecode contains deprecated features, the resulting script will not be compilable without changes.</dd>
</dl><h2>SEE ALSO</h2>
<p><i>masssievec(8)</i>, <i>sievec(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
