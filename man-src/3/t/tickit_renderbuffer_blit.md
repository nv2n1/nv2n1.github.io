---
title: "tickit_renderbuffer_blit(3)"
name: "tickit_renderbuffer_blit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_blit/"
description: "tickit_renderbuffer_blit – copies buffer contents to another buffer"
---

<p>tickit_renderbuffer_blit – copies buffer contents to another buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_blit(TickitRenderBuffer *dst, const TickitRenderBuffer *src);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_blit</b>() copies the stored state in the <i>src</i> buffer to the <i>dst</i> buffer. The <i>src</i> buffer is not reset afterwards, or otherwise modified in any way. Translation, clipping masks and current pen settings on the <i>dst</i> buffer are respected.</p>
<p>This function is intended for storing long-term screen state that rarely changes in an of-screen buffer stored by the application, allowing fast efficient rendering when required. Applications using this should be aware that memory allocated internally by the <i>TickitRenderBuffer</i> instance is only release by <b>tickit_renderbuffer_reset</b>(3).</p> <h2>RETURN VALUE</h2>
<p>This function returns nothing.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_flush_to_term</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
