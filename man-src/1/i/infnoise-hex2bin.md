---
title: "infnoise-hex2bin(1)"
name: "infnoise-hex2bin"
section: "1"
letter: "i"
url: "/docs/linux/man/1-infnoise-hex2bin/"
description: "hex2bin – convert hexadecimal to the encoded values"
---

<p>hex2bin – convert hexadecimal to the encoded values</p> <h2>SYNOPSIS</h2>
<pre><code>hex2bin</code></pre><h2>DESCRIPTION</h2>
<p><b>hex2bin</b> reads from its standard input, ignoring any byte which isn’t a valid hexadecimal digit, and combines any two successive hexadecimal digits into the corresponding byte, which it outputs to its standard output. Only complete bytes are output, so an odd number of hexadecimal digits as input will drop the last digit.</p> <h2>OPTIONS</h2>
<p>This program has no options.</p> <h2>SEE ALSO</h2>
<p><b>infnoise</b>(8).</p>
