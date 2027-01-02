---
title: "unireverse(1)"
name: "unireverse"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unireverse/"
description: "unireverse – reverse each line of UTF-8 input character-by-character"
---

<p><code>unireverse</code> – reverse each line of UTF-8 input character-by-character</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>unireverse</code></td> <td>[<code>-hv</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>unireverse</code> reads its input line-by-line and reverses it character-by-character on the assumption that the input is UTF-8 Unicode. Since ASCII is a subset of UTF-8, it also reverses ASCII strings correctly.</p>
<p>The options are as follows:</p>

<dl> 
<dt><code>-h</code></dt> 
<dd>Print usage information and exit.</dd> 
<dt><code>-v</code></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Unicode Standard, version 5.0</p> <h2>AUTHORS</h2>
<p>Bill Poser &lt;<a href="mailto:billposer@alum.mit.edu">billposer@alum.mit.edu</a>&gt;</p>
