---
title: "tickit_term_goto(3)"
name: "tickit_term_goto"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_goto/"
description: "tickit_term_goto, tickit_term_move – move the terminal output cursor"
---

<p>tickit_term_goto, tickit_term_move – move the terminal output cursor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_term_goto(TickitTerm *tt, int line, int col);
void tickit_term_move(TickitTerm *tt, int downward, int rightward);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_goto</b>() moves the terminal output cursor to the absolute position specified. On some terminals, either <i>line</i> or <i>col</i> may be specified as -1 to move within the line or column it is currently in. Not all terminals may support the partial move ability; so the return value of <b>tickit_term_goto</b>() should be checked after attempting a goto within the line or column to see if it actually worked. If not, the application will have to reset the position using a fully-specified goto.</p>
<p><b>tickit_term_move</b>() moves the terminal output cursor relative to its current position. Either <i>downward</i> or <i>rightward</i> may be specified as 0 to not move in that direction.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_goto</b>() returns a boolean value indicating whether it was able to support the requested movement. <b>tickit_term_move</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_print</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
