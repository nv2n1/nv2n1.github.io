---
title: "tickit_renderbuffer_char_at(3)"
name: "tickit_renderbuffer_char_at"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_char_at/"
description: "tickit_renderbuffer_char, tickit_renderbuffer_char_at – create character regions"
---

<p>tickit_renderbuffer_char, tickit_renderbuffer_char_at – create character regions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
int tickit_renderbuffer_char(TickitRenderBuffer *rb,
        long codepoint);
int tickit_renderbuffer_char_at(TickitRenderBuffer *rb,
        int line, int col, long codepoint);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_char</b>() creates a text region at the current virtual cursor position to contain the given Unicode character codepoint.</p>
<p><b>tickit_renderbuffer_char_at</b>() creates a text region at the given position to contain the given Unicode character codepoint. This function does not use or update the virtual cursor position.</p> <h2>RETURN VALUE</h2>
<p>This function returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_blit</b>(3), <b>tickit_renderbuffer_flush_to_term</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
