---
title: "number(6)"
name: "number"
section: "6"
letter: "n"
url: "/docs/linux/man/6-number/"
description: "number – convert Arabic numerals to English"
---

<p><code>number</code> – convert Arabic numerals to English</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>number</code></td> <td>[<code>-l</code>] [<var>number ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>number</code> utility prints the English equivalent of the number to the standard output, with each 10^3 magnitude displayed on a separate line. If no argument is specified, <code>number</code> reads lines from the standard input.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-l</code></dt> 
<dd>Display the number on a single line.</dd>
</dl> <h2>BUGS</h2>
<p>Although <code>number</code> understand fractions, it doesn't understand exponents.</p>
