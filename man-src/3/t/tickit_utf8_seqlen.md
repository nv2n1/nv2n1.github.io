---
title: "tickit_utf8_seqlen(3)"
name: "tickit_utf8_seqlen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_utf8_seqlen/"
description: "tickit_utf8_seqlen – determine the length of a UTF-8 codepoint encoding"
---

<p>tickit_utf8_seqlen – determine the length of a UTF-8 codepoint encoding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
int tickit_utf8_seqlen(long codepoint);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_utf8_seqlen</b>() determines the number of bytes required in the <small>UTF-8</small> encoding of the given codepoint and returns it.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_utf8_seqlen</b>() returns a byte count.</p> <h2>SEE ALSO</h2>
<p><b>tickit_utf8_put</b>(3), <b>tickit</b>(7)</p>
