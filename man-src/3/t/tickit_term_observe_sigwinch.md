---
title: "tickit_term_observe_sigwinch(3)"
name: "tickit_term_observe_sigwinch"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_observe_sigwinch/"
description: "tickit_term_observe_sigwinch – react to the SIGWINCH signal"
---

<p>tickit_term_observe_sigwinch – react to the SIGWINCH signal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_observe_sigwinch(TickitTerm *tt, bool observe);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_observe_sigwinch</b>() controls a setting on the <i>TickitTerm</i> instance that allows it to be informed when the process receives a <b>SIGWINCH</b> signal, meaning that the controlling terminal may have changed size.</p>
<p>When this flag is enabled on at least one terminal instance, a handler for the <b>SIGWINCH</b> signal is automatically installed by <i>libtickit</i> itself. On receipt of the signal the handler will mark a flag on any <i>TickitTerm</i> instance that is observing it to indicate that the window may have changed size. The next time these instances invoke any of several input-related functions (listed below), this flag will cause the function to first perform the actions of <b>tickit_term_refresh_size</b>(3). This deferred handling ensures that the <b>TICKIT_EV_RESIZE</b> event is only invoked at a time when the application is expecting input events, and not asynchronously during the signal handler itself.</p>
<p>Note that use of this ability requires giving control of the process-wide <b>SIGWINCH</b> signal to the <i>libtickit</i> library. If this is not suitable, the process should arrange to invoke <b>tickit_term_refresh_size</b>() at an appropriate time by some other mechanism.</p> <h2>EVENT-DEFERRAL FUNCTIONS</h2>
<ul> <li><b>tickit_term_input_push_bytes</b>(3)</li> <li><b>tickit_term_input_readable</b>(3)</li> <li>The <b>tickit_term_input_check_timeout_msec</b>(3) family</li> <li>The <b>tickit_term_input_wait_msec</b>(3) family</li>
</ul> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_refresh_size</b>(3), <b>tickit_term_bind_event</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
