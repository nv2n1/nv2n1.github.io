---
title: "cracklib-check(8)"
name: "cracklib-check"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cracklib-check/"
description: "cracklib-check – Check passwords using libcrack2"
---

<p>cracklib-check – Check passwords using libcrack2</p> <h2>SYNOPSIS</h2>
<pre><code>cracklib-check</code></pre><h2>DESCRIPTION</h2>
<p><b>cracklib-check</b> takes a list of passwords from stdin and checks them via libcrack2's <b><a href="/docs/linux/man/3-fascistcheck/">FascistCheck</a></b>(3) sub routine.</p>
 <h2>RESULT</h2>
<p><b>cracklib-check</b> prints each checked password and the corresponding result of <b><a href="/docs/linux/man/3-fascistcheck/">FascistCheck</a></b>(3) to stdout. The password and the result are separated by a colon.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fascistcheck/">FascistCheck</a></b>(3)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Jan Dittberner &lt;jandd@debian.org&gt; for the Debian GNU/Linux System (but may be used by others).</p>
