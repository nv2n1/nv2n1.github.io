---
title: "tickit_renderbuffer_vtextf_at(3)"
name: "tickit_renderbuffer_vtextf_at"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_vtextf_at/"
description: "tickit_renderbuffer_text, tickit_renderbuffer_text_at – create text regions"
---

<p>tickit_renderbuffer_text, tickit_renderbuffer_text_at – create text regions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
int tickit_renderbuffer_text(TickitRenderBuffer *rb,
        const char *text);
int tickit_renderbuffer_textn(TickitRenderBuffer *rb,
        const char *text, size_t len);
int tickit_renderbuffer_textf(TickitRenderBuffer *rb,
        const char *fmt, ...);
int tickit_renderbuffer_vtextf(TickitRenderBuffer *rb,
        const char *fmt, va_list args);
int tickit_renderbuffer_text_at(TickitRenderBuffer *rb,
        int line, int col, const char *text);
int tickit_renderbuffer_textn_at(TickitRenderBuffer *rb,
        int line, int col, const char *text, size_t len);
int tickit_renderbuffer_textf_at(TickitRenderBuffer *rb,
        int line, int col, const char *fmt, ...);
int tickit_renderbuffer_vtextf_at(TickitRenderBuffer *rb,
        int line, int col, const char *fmt, va_list args);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_text</b>() creates a text region that starts at the current virtual cursor position, containing the given text string and set to the current pen. <b>tickit_renderbuffer_textn</b>() creates a text region of at most <i>len</i> bytes. It returns the number of columns that the text string occupies. <b>tickit_renderbuffer_textf</b>() and <b>tickit_renderbuffer_vtextf</b>() take a format string in the style of <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) to create formatted text from either a list of arguments or a <i>va_list</i>. These functions will update the virtual cursor position.</p>
<p><b>tickit_renderbuffer_text_at</b>(), <b>tickit_renderbuffer_textn_at</b>(), <b>tickit_renderbuffer_textf_at</b>() and <b>tickit_renderbuffer_vtextf_at</b>() create a text region at the given position, and otherwise operate analogously to their non-<b>_at</b> counterpart. These functions do not use or update the virtual cursor position.</p>
<p>Calls to any of these functions allocate storage owned by the <i>TickitRenderBuffer</i> instance itself to store the strings. This storage is released again by <b>tickit_renderbuffer_reset</b>(3), the implicit reset that happens at the end of <b>tickit_renderbuffer_flush_to_term</b>(3), or when every cell that was originally part of the region has been overwritten with other content.</p> <h2>RETURN VALUE</h2>
<p>These functions return an integer giving the number of columns the new region occupies.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_blit</b>(3), <b>tickit_renderbuffer_flush_to_term</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
