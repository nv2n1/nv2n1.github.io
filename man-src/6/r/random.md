---
title: "random(6)"
name: "random"
section: "6"
letter: "r"
url: "/docs/linux/man/6-random/"
description: "random – random lines from a file or random numbers"
---

<p><code>random</code> – random lines from a file or random numbers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>random</code></td> <td>[<code>-er</code>] [<var>denominator</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>random</code> reads lines from the standard input and copies them to the standard output with a probability of 1/denominator. The default value for <var>denominator</var> is 2.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-e</code></dt> 
<dd>If the <code>-e</code> option is specified, <code>random</code> does not read or write anything, and simply exits with a random exit value of 0 to <var>denominator</var>-1, inclusive.</dd> 
<dt><code>-r</code></dt> 
<dd>The <code>-r</code> option guarantees that the output is unbuffered.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/6-fortune/">fortune</a>(6)</p>
