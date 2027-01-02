---
title: "tickit_term_teardown(3)"
name: "tickit_term_teardown"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_teardown/"
description: "tickit_term_pause, tickit_term_resume – pause and resume a terminal instance"
---

<p>tickit_term_pause, tickit_term_resume – pause and resume a terminal instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_pause(TickitTerm *tt);
void tickit_term_resume(TickitTerm *tt);
void tickit_term_teardown(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_pause</b>() suspends the operation of the terminal by resetting any modes or other persistent state on it as if shutting down. Any modes set within the object instance are remembered however.</p>
<p><b>tickit_term_resume</b>() returns the terminal back to the state it was operating in before <b>tickit_term_pause</b>() was called, allowing the program to continue as normal.</p>
<p>It is intended these functions be used to create a program-wide suspend feature, where the terminal can be handed back over to the invoking shell while the process backgrounds itself. Typically this is done by the process sending itself a <b>SIGSTOP</b> signal via <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3). After calling <b>tickit_term_pause</b>(), no other terminal-related functions should be called, nor other IO operations attempted, until after a subsequent <b>tickit_term_resume</b>(3).</p>
<p><b>tickit_term_teardown</b>() is similar to <b>tickit_term_stop</b>() except that it is intended to be used for final shutdown before the application itself terminates. This ensures that the terminal is restored to its original state, ahead of the application outputting any final exit message for the user to read. After this function has returned, no other functions on the terminal instance may be called.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_setctl_int</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
