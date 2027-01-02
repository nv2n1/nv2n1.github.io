---
title: "entrigraph(1)"
name: "entrigraph"
section: "1"
letter: "e"
url: "/docs/linux/man/1-entrigraph/"
description: "entrigraph – convert C source code to use trigraphs"
---

<p>entrigraph – convert C source code to use trigraphs</p> <h2>SYNOPSIS</h2>
<pre><code>entrigraph [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program converts a C program to use trigraphs. A trigraph is a three character sequence that encodes a single character. A trigraph begins with two question marks. The third character is `/' (the trigraph means `\'), '(' (`['), ')' (`]'), '&lt;' (`{'), '&gt;' (`}'), '!' (`|'), ''' (`^'), '-' (`~'), '=' (`/'), or '/' (`\').</p> <h2>SEE ALSO</h2>
<p>untrigraph(1)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius, liw@iki.fi.</p>
