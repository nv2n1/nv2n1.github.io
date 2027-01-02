---
title: "tickit_term_vprintf(3)"
name: "tickit_term_vprintf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_vprintf/"
description: "tickit_term_print – send text to the terminal"
---

<p>tickit_term_print – send text to the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_print(TickitTerm *tt, const char *str);
void tickit_term_printn(TickitTerm *tt, const char *str, size_t len);
void tickit_term_printf(TickitTerm *tt, const char *fmt, ...);
void tickit_term_vprintf(TickitTerm *tt, const char *fmt, va_list args);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_print</b>() sends a string of text to the terminal to be printed at the current cursor location. The string must be free from any control characters. <b>tickit_term_printn</b>() sends a string at most <i>len</i> characters to be printed.</p>
<p><b>tickit_term_printf</b>() sends a string of text built by formatting the given arguments in the same way that <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) does. <b>tickit_term_vprintf</b>() is similar, taking its arguments instead in a <b>va_list</b> as <b><a href="/docs/linux/man/3-vprintf/">vprintf</a></b>(3) does.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_print</b>(), <b>tickit_term_printf</b>() and <b>tickit_term_vprintf</b>() return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_goto</b>(3), <b>tickit_term_setpen</b>(3), <b>tickit_term_chpen</b>(3), <b>tickit_term_erasech</b>(3) <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
