---
title: "tickit_term_get_utf8(3)"
name: "tickit_term_get_utf8"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_get_utf8/"
description: "tickit_term_set_utf8, tickit_term_get_utf8 – control UTF-8 mode"
---

<p>tickit_term_set_utf8, tickit_term_get_utf8 – control <small>UTF-8</small> mode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_set_utf8(TickitTerm *tt, bool utf8);
TickitMaybeBool tickit_term_get_utf8(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_set_utf8</b>() controls whether terminal input is processed according to <small>UTF-8</small> rules, or legacy 8-bit single byte rules. If this function is not called explicitly, it will be detected automatically by inspecting locale variables.</p>
<p><b>tickit_term_get_utf8</b>() returns the current value for <small>UTF-8</small> support as <b>TICKIT_YES</b> or <b>TICKIT_NO</b>, or <b>TICKIT_MAYBE</b> if the value is not yet known and has not been explicitly set.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_set_utf8</b>() returns no value. <b>tickit_term_get_utf8</b>() returns a <i>TickitMaybeBool</i> tri-state boolean value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
