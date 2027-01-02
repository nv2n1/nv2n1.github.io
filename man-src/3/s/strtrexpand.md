---
title: "strtrexpand(3)"
name: "strtrexpand"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtrexpand/"
description: "strtrexpand – expand tr-like notation in string"
---

<p>strtrexpand – expand tr-like notation in string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void strtrexpand(char *tgt, const char *src);</code></pre><h2>DESCRIPTION</h2>
<p><i>strtrexpand</i> will convert shorthand notation similar to that used by <i><a href="/docs/linux/man/1-tr/">tr</a></i>(1) into the equivalent longhand notation. The supported short forms are:</p>
<dl> 
<dt><i>a</i>-<i>b</i></dt> 
<dd>All characters from <i>a</i> to <i>b</i>, inclusive, in the order given by their character codes.</dd> 
<dt><i>\a</i></dt> 
<dd>The character <i>a</i>.</dd> 
<dt><i>\o \oo \ooo</i></dt> 
<dd>Character with octal code <i>o</i>, <i>oo</i>, or <i>ooo</i>, respectively.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><i>strtrexpand</i> returns nothing.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/1-tr/">tr</a>(1)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
