---
title: "tickit_term_erasech(3)"
name: "tickit_term_erasech"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_erasech/"
description: "tickit_term_erasech – erase characters from the terminal"
---

<p>tickit_term_erasech – erase characters from the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_erasech(TickitTerm *tt, int count, TickitMaybeBool moveend);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_erasech</b>() erases <i>count</i> character cells forward from the current cursor location, using the current pen background colour.</p>
<p>Some terminals cannot erase using the background colour, so this operation may be implemented by printing spaces on such terminals. This will move the cursor to the end of the erased region. Other terminals that do erase with background colour can be erased without moving the cursor. The <i>moveend</i> parameter controls the behaviour of the cursor location when this function returns. If set to <b>TICKIT_YES</b>, the cursor will be moved to the end of the erased region if required. If set to <b>TICKIT_NO</b>, the cursor will be moved back to its original location if required. If set to <b>TICKIT_MAYBE</b>, this function will take whichever behaviour is more optimal on the given terminal.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_erasech</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_goto</b>(3), <b>tickit_term_print</b>(3), <b>tickit_term_setpen</b>(3), <b>tickit_term_chpen</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
