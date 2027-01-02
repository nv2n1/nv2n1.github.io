---
title: "tickit_term_setpen(3)"
name: "tickit_term_setpen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_setpen/"
description: "tickit_term_chpen, tickit_term_setpen – set rendering attributes of the terminal"
---

<p>tickit_term_chpen, tickit_term_setpen – set rendering attributes of the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_chpen(TickitTerm *tt, TickitPen *pen);
void tickit_term_setpen(TickitTerm *tt, TickitPen *pen);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_chpen</b>() changes the rendering attributes currently in effect in the terminal by setting those attributes specified in the given <b>TickitPen</b> instance. Attributes not present in <i>pen</i> remain unmodified by this operation.</p>
<p><b>tickit_term_setpen</b>() changes the rendering attributes currently in effect in the terminal by setting all of the attributes to those given in the <b>TickitPen</b> instance. Any attribute not present in <i>pen</i> is reset back to its default value.</p>
<p>If the foreground or background colour is set to an index higher than the terminal can support, it will be converted to the best choice that is available from the palette of 8 or 16 colors.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_chpen</b>() and <b>tickit_term_setpen</b>() return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_goto</b>(3), <b>tickit_term_print</b>(3), <b>tickit_term</b>(7), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
